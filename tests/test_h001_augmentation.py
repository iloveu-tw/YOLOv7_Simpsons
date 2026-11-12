"""H001合成圖片走原增強分支；只做CPU資料載入，不建立模型。"""
from copy import deepcopy
from pathlib import Path
import random
import sys
import tempfile
import unittest
from unittest.mock import patch
import numpy as np
import torch
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'));sys.path.insert(0,str(ROOT/'vendor/yolov7'))
from h001_augmentation_probe import synthetic_datasets,controlled_sample,check_probe_report


def probe_fixture():
    return {'status':'PASS','device':'mps','precision':'FP32','input_mosaic':.5,'forward_passes':6,
            'optimizer_updates':0,'formal_images':0,'source_sha256':{'CPU_TEST_ONLY':'not_a_GPU_measurement'},
            'cases':[{'source_kind':kind,'requested_branch':branch,'observed_branch':branch,
                      'input_shape':[1,3,640,640],'input_device':'mps','target_device':'mps',
                      'input_dtype':'torch.float32','target_dtype':'torch.float32','predictions_finite':True,
                      'input_and_targets_finite':True,'target_count':1 if kind=='positive' else 0}
                     for kind in ['positive','empty'] for branch in ['mosaic4','mosaic9','single']]}


class H001AugmentationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(dir='/private/tmp');self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve()/'synthetic'
        self.hyp=yaml.safe_load((ROOT/'configs/hyp.H001.yaml').read_text())

    def test_actual_positive_and_empty_branches_keep_source_labels_and_rng(self):
        datasets=synthetic_datasets(self.root,self.hyp,64)
        for kind,dataset in datasets.items():
            original=[x.copy() for x in dataset.labels]
            for branch,draw,variant in [('mosaic4',.25,.2),('mosaic9',.25,.9),('single',.75,.2)]:
                py=random.getstate();np_state=np.random.get_state()
                image,targets,observed=controlled_sample(dataset,draw,variant)
                self.assertEqual(observed,branch);self.assertEqual(list(image.shape),[3,64,64])
                self.assertEqual(random.getstate(),py)
                self.assertTrue(np.array_equal(np.random.get_state()[1],np_state[1]))
                self.assertEqual(np.random.get_state()[2:],np_state[2:])
                if kind=='empty':self.assertEqual(len(targets),0)
                else:self.assertGreater(len(targets),0)
            self.assertTrue(all(np.array_equal(a,b) for a,b in zip(original,dataset.labels)))
        self.assertEqual(len(list(self.root.rglob('*.png'))),18)
        self.assertEqual(len(list(self.root.rglob('*.txt'))),18)

    def test_probability_boundaries_use_strict_less_than(self):
        dataset=synthetic_datasets(self.root,self.hyp,64)['positive']
        for draw,variant,expected in [(.499999,.799999,'mosaic4'),(.499999,.8,'mosaic9'),(.5,.2,'single')]:
            with self.subTest(draw=draw,variant=variant):self.assertEqual(controlled_sample(dataset,draw,variant)[2],expected)

    def test_generated_sources_never_overwrite_or_follow_symlink(self):
        self.root.mkdir()
        with self.assertRaises(AssertionError):synthetic_datasets(self.root,self.hyp,64)
        self.root.rmdir();target=self.root.parent/'target';target.mkdir();self.root.symlink_to(target)
        with self.assertRaises(AssertionError):synthetic_datasets(self.root,self.hyp,64)
        self.assertEqual(list(target.iterdir()),[])

    def test_invalid_targets_are_rejected_before_model(self):
        class Stub:
            hyp={'mosaic':.5};img_size=64
            def __getitem__(self,index):return torch.zeros(3,64,64,dtype=torch.uint8),self.targets,'fake',(64,64)
        sample=Stub()
        for target in [[0,5,.5,.5,.2,.2],[0,1,float('nan'),.5,.2,.2],[0,1,1.1,.5,.2,.2],[0,1,.5,.5,-.2,.2]]:
            sample.targets=torch.tensor([target])
            with self.subTest(target=target),self.assertRaises(AssertionError):controlled_sample(sample,.75)

    def test_gpu_report_requires_all_six_real_scope_claims(self):
        good=probe_fixture();check_probe_report(good)
        for key,value in [('input_mosaic',1.),('device','cpu'),('precision','FP16'),('forward_passes',0),('optimizer_updates',1),('formal_images',1)]:
            bad=deepcopy(good);bad[key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):check_probe_report(bad)
        for change in [lambda r:r['cases'].pop(),lambda r:r['cases'][0].update(observed_branch='single'),
                       lambda r:r['cases'][0].update(predictions_finite=False),
                       lambda r:r['cases'][0].update(input_shape=[1,3,64,64]),
                       lambda r:r['cases'][-1].update(target_count=1)]:
            bad=deepcopy(good);change(bad)
            with self.assertRaises(AssertionError):check_probe_report(bad)
        with self.assertRaises(AssertionError):check_probe_report(None)


if __name__=='__main__':unittest.main()
