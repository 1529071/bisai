# -*- coding: utf-8 -*-
import unittest

import numpy as np

from bisai.detect import detect_color


class TestDetect(unittest.TestCase):
    def test_detect_red_box(self):
        img = np.zeros((120, 160, 3), np.uint8)
        img[30:80, 40:110] = (0, 0, 255)  # BGR 纯红
        boxes = detect_color(img, min_area=100)
        self.assertGreaterEqual(len(boxes), 1)
        x, y, w, h, area = boxes[0]
        self.assertLessEqual(abs(x - 40), 6)
        self.assertLessEqual(abs(y - 30), 6)
        self.assertGreater(area, 1000)

    def test_empty_on_gray(self):
        img = np.full((60, 60, 3), 128, np.uint8)
        self.assertEqual(detect_color(img), [])

    def test_rejects_none(self):
        with self.assertRaises(ValueError):
            detect_color(None)


if __name__ == "__main__":
    unittest.main()
