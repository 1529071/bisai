# -*- coding: utf-8 -*-
import os
import unittest

from bisai import make_map, imageio


class TestMap(unittest.TestCase):
    def test_build_shape_and_free_ratio(self):
        img = make_map.build()
        self.assertEqual(img.shape, (300, 400))
        free = float((img > 128).mean())
        self.assertGreater(free, 0.5)
        self.assertLess(free, 0.99)

    def test_map_file_readable_after_generate(self):
        make_map.main()
        img = imageio.imread(make_map.MAP_PATH, 0)
        self.assertIsNotNone(img)
        self.assertEqual(img.shape, (300, 400))


if __name__ == "__main__":
    unittest.main()
