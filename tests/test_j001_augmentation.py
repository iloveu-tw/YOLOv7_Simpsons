"""只用合成圖片驗證原增強實作與框過濾；CPU載入張量，不建立模型。"""
from pathlib import Path
import random
import sys
import tempfile
import unittest
from unittest.mock import patch
import numpy as np
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'));sys.path.insert(0,str(ROOT/'vendor/yolov7'))
from j001_scale_probe import synthetic_datasets,controlled_sample
import utils.datasets as data


class J001AugmentationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(dir='/private/tmp');self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve()/'synthetic'
        self.hyp=yaml.safe_load((ROOT/'configs/hyp.J001.yaml').read_text())

    def test_actual_four_paths_keep_labels_rng_and_record_scale(self):
        datasets=synthetic_datasets(self.root,self.hyp)
        for kind,dataset in datasets.items():
            original=[x.copy() for x in dataset.labels]
            for branch in ['mosaic4','mosaic9']:
                py=random.getstate();state=np.random.get_state()
                image,targets,row=controlled_sample(dataset,branch)
                self.assertEqual(random.getstate(),py)
                current=np.random.get_state();self.assertTrue(np.array_equal(current[1],state[1]));self.assertEqual(current[2:],state[2:])
                self.assertEqual(row['perspective_scale'],.25);self.assertEqual(row['observed_branch'],branch)
                self.assertGreaterEqual(row['sampled_gain'],.75);self.assertLessEqual(row['sampled_gain'],1.35)
                if kind=='positive':self.assertGreater(len(targets),0)
                else:self.assertEqual(len(targets),0)
            self.assertTrue(all(np.array_equal(a,b) for a,b in zip(original,dataset.labels)))
        self.assertEqual(len(list(self.root.rglob('*.png'))),18)
        self.assertEqual(len(list(self.root.rglob('*.txt'))),18)

    def test_original_perspective_endpoints_transform_box_correctly(self):
        image=np.zeros((100,100,3),np.uint8)
        for gain in [.75,1.35]:
            draws=[]
            def uniform(a,b):
                if (a,b)==(.75,1.35):draws.append((a,b));return gain
                return (a+b)/2
            with patch.object(data.random,'uniform',side_effect=uniform):
                _,boxes=data.random_perspective(image,np.array([[2.,40.,40.,60.,60.]]),degrees=0,translate=0,scale=.25,shear=0,perspective=0)
            self.assertEqual(draws,[(.75,1.35)])
            np.testing.assert_allclose(boxes,[[2,50-10*gain,50-10*gain,50+10*gain,50+10*gain]])

    def test_original_filter_discards_tiny_or_fully_cropped_boxes(self):
        image=np.zeros((100,100,3),np.uint8)
        original=np.array([[0.,40.,40.,60.,60.],[1.,49.,49.,49.5,49.5],[2.,0.,0.,5.,5.]])
        with patch.object(data.random,'uniform',side_effect=lambda a,b:1.35 if (a,b)==(.75,1.35) else (a+b)/2):
            _,boxes=data.random_perspective(image,original.copy(),degrees=0,translate=0,scale=.25,shear=0,perspective=0)
        self.assertEqual(boxes[:,0].tolist(),[0.])
        self.assertTrue(((boxes[:,1:]>=0)&(boxes[:,1:]<=100)).all())

    def test_original_perspective_handles_empty_targets(self):
        image=np.zeros((100,100,3),np.uint8)
        with patch.object(data.random,'uniform',side_effect=lambda a,b:(a+b)/2):
            result,boxes=data.random_perspective(image,np.empty((0,5)),degrees=0,translate=0,scale=.25,shear=0,perspective=0)
        self.assertEqual(result.shape,(100,100,3));self.assertEqual(boxes.shape,(0,5))

    def test_synthetic_source_cannot_overwrite_or_follow_symlink(self):
        self.root.mkdir()
        with self.assertRaises(AssertionError):synthetic_datasets(self.root,self.hyp)
        self.root.rmdir();target=self.root.parent/'target';target.mkdir();self.root.symlink_to(target)
        with self.assertRaises(AssertionError):synthetic_datasets(self.root,self.hyp)
        self.assertEqual(list(target.iterdir()),[])

    def test_wrong_scale_or_mosaic_rejected_before_generation(self):
        for field in ['scale','mosaic']:
            hyp=dict(self.hyp,**{field:.5})
            with self.subTest(field=field),self.assertRaises(AssertionError):synthetic_datasets(self.root,hyp)
            self.assertFalse(self.root.exists())


if __name__=='__main__':unittest.main()
