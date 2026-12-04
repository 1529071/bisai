# -*- coding: utf-8 -*-
import os
import unittest

from bisai import configs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.path.join(ROOT, "config")


class TestConfigs(unittest.TestCase):
    def setUp(self):
        self.wp = configs.load_waypoints(os.path.join(CFG, "waypoints.yaml"))

    def test_waypoints(self):
        self.assertEqual(len(self.wp), 8)
        self.assertEqual(self.wp["p00"], {"x": 0.0, "y": 0.0, "yaw": 0.0})
        for name, p in self.wp.items():
            self.assertIn("x", p)
            self.assertIn("y", p)
            self.assertIn("yaw", p)

    def test_tasks_reference_valid(self):
        tasks = configs.load_tasks(os.path.join(CFG, "tasks.yaml"), self.wp)
        self.assertEqual(sorted(tasks), ["A", "B"])
        for seq in tasks.values():
            self.assertGreaterEqual(len(seq), 2)

    def test_bad_task_point_raises(self):
        import tempfile, yaml
        d = tempfile.mkdtemp()
        p = os.path.join(d, "bad.yaml")
        with open(p, "w", encoding="utf-8") as fp:
            yaml.safe_dump({"A": ["p00", "p99"]}, fp)
        with self.assertRaises(ValueError):
            configs.load_tasks(p, self.wp)

    def test_labels(self):
        labels = configs.load_labels(os.path.join(CFG, "labels.yaml"))
        self.assertEqual(len(labels), 6)
        self.assertIn("car", labels)

    def test_models(self):
        m = configs.load_models(os.path.join(CFG, "models.yaml"))
        self.assertEqual(len(m["models"]), 6)
        self.assertEqual(m["input_size"], 640)
        for name, info in m["models"].items():
            self.assertTrue(info["file"].endswith(".pt"))


if __name__ == "__main__":
    unittest.main()
