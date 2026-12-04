# -*- coding: utf-8 -*-
import math
import unittest

from bisai.nav import dist, route_length, nearest


class TestNav(unittest.TestCase):
    def setUp(self):
        self.p = {
            "p00": {"x": 0.0, "y": 0.0, "yaw": 0.0},
            "p01": {"x": 3.0, "y": 4.0, "yaw": 0.0},
        }

    def test_dist(self):
        self.assertAlmostEqual(dist(self.p["p00"], self.p["p01"]), 5.0)

    def test_route_length(self):
        p = {"a": {"x": 0, "y": 0}, "b": {"x": 1, "y": 0}, "c": {"x": 1, "y": 1}}
        self.assertAlmostEqual(route_length(p, ["a", "b", "c"]), 2.0)
        self.assertEqual(route_length(p, ["a"]), 0.0)

    def test_nearest(self):
        name, d = nearest(self.p, 2.9, 4.1)
        self.assertEqual(name, "p01")
        self.assertLess(d, 0.2)


if __name__ == "__main__":
    unittest.main()
