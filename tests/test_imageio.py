# -*- coding: utf-8 -*-
import os
import tempfile
import unittest

import numpy as np

from bisai import imageio


class TestImageIO(unittest.TestCase):
    def test_roundtrip_ascii(self):
        d = tempfile.mkdtemp()
        img = np.zeros((20, 30, 3), np.uint8)
        img[:] = (10, 20, 30)
        p = os.path.join(d, "a.png")
        self.assertTrue(imageio.imwrite(p, img))
        back = imageio.imread(p)
        self.assertEqual(back.shape, (20, 30, 3))
        self.assertEqual(int(back[0, 0, 0]), 10)

    def test_roundtrip_chinese_path(self):
        d = tempfile.mkdtemp()
        img = np.full((16, 16, 3), 200, np.uint8)
        p = os.path.join(d, "中文目录图.png")
        os.makedirs(d, exist_ok=True)
        self.assertTrue(imageio.imwrite(p, img))
        back = imageio.imread(p)
        self.assertIsNotNone(back)
        self.assertEqual(int(back[5, 5, 1]), 200)

    def test_missing_returns_none(self):
        self.assertIsNone(imageio.imread(os.path.join(tempfile.mkdtemp(), "nope.png")))


if __name__ == "__main__":
    unittest.main()
