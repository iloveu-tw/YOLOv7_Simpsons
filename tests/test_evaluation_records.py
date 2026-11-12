"""固定CPU假框驗收統計及存檔，不執行YOLO模型、GPU或optimizer。"""
from pathlib import Path
import sys,tempfile,json,unittest
from unittest.mock import patch
import numpy as np
import torch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'vendor/yolov7'))
from utils import general
from utils.metrics import ConfusionMatrix
import test as validation

class EvaluationRecordsTests(unittest.TestCase):
    def test_misclassification_row_pred_column_true(self):
        m=ConfusionMatrix(5)
        m.process_batch(torch.tensor([[0.,0.,10.,10.,.9,1.]]),torch.tensor([[0.,0.,0.,10.,10.]]))
        self.assertEqual(m.matrix[1,0],1);self.assertEqual(m.matrix.sum(),1)

    def test_unmatched_prediction_and_truth(self):
        m=ConfusionMatrix(5)
        m.process_batch(torch.tensor([[20.,20.,30.,30.,.9,1.]]),torch.tensor([[0.,0.,0.,10.,10.]]))
        self.assertEqual(m.matrix[5,0],1);self.assertEqual(m.matrix[1,5],1);self.assertEqual(m.matrix.sum(),2)

    def test_empty_truth_counts_false_positive(self):
        m=ConfusionMatrix(5);m.process_batch(torch.tensor([[0.,0.,10.,10.,.9,1.]]),torch.empty(0,5))
        self.assertEqual(m.matrix[1,5],1)

    def test_empty_predictions_count_false_negative(self):
        m=ConfusionMatrix(5);m.process_batch(torch.empty(0,6),torch.tensor([[2.,0.,0.,10.,10.]]))
        self.assertEqual(m.matrix[5,2],1)

    def test_duplicate_predictions_only_one_match(self):
        m=ConfusionMatrix(5)
        m.process_batch(torch.tensor([[0.,0.,10.,10.,.9,0.],[0.,0.,10.,10.,.8,0.]]),torch.tensor([[0.,0.,0.,10.,10.]]))
        self.assertEqual(m.matrix[0,0],1);self.assertEqual(m.matrix[0,5],1)

    def test_below_confidence_is_not_false_positive(self):
        m=ConfusionMatrix(5);m.process_batch(torch.tensor([[0.,0.,10.,10.,.1,0.]]),torch.empty(0,5))
        self.assertEqual(m.matrix.sum(),0)

    def test_validation_counts_missed_and_negative_images_and_exports(self):
        class Fake(torch.nn.Module):
            def __init__(self):
                super().__init__();self.weight=torch.nn.Parameter(torch.zeros(1));self.names=['a','b','c','d','e'];self.i=0
            def forward(self,img,augment=False):
                p=torch.empty(1,0,10) if self.i==0 else torch.tensor([[[32.,32.,20.,20.,.9,0.,.9,0.,0.,0.]]])
                self.i+=1
                return p,[]
        batches=[]
        for has_label in [True,False]:
            target=torch.tensor([[0.,0.,.5,.5,.5,.5]]) if has_label else torch.empty(0,6)
            batches.append((torch.zeros(1,3,64,64,dtype=torch.uint8),target,['synthetic.jpg'],[((64,64),((1.,1.),(0.,0.)))]))
        captured=[]
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            p=Path(folder)/'metrics.json'
            with patch.object(ConfusionMatrix,'plot',lambda self,**kw:captured.append(self.matrix.copy())),patch.object(validation,'Thread'):
                validation.test({'nc':5,'names':Fake().names,'val':folder},model=Fake(),dataloader=batches,
                                plots=False,save_dir=Path(folder),metrics_file=p,model_role='fake_cpu_test')
            obj=json.loads(p.read_text());self.assertEqual(obj['classes'][0]['ground_truth_instances'],1)
            self.assertEqual(obj['classes'][0]['recall'],0);self.assertIsNone(obj['classes'][1]['ap50'])
            self.assertEqual(obj['matrix_counts'][5][0],1);self.assertEqual(obj['matrix_counts'][1][5],1)
            self.assertEqual(obj['matrix_orientation'],'rows_predicted_columns_true')
            self.assertEqual(captured,[])

if __name__=='__main__':unittest.main()
