# -*- coding: utf-8 -*-
"""航点几何：距离、路径长度、最近点。"""
import math


def dist(a, b):
    return math.hypot(b["x"] - a["x"], b["y"] - a["y"])


def route_length(points, keys):
    if len(keys) < 2:
        return 0.0
    total = 0.0
    for i in range(len(keys) - 1):
        total += dist(points[keys[i]], points[keys[i + 1]])
    return total


def nearest(points, x, y):
    best_name = None
    best_d = float("inf")
    for name, p in points.items():
        d = math.hypot(p["x"] - x, p["y"] - y)
        if d < best_d:
            best_name, best_d = name, d
    return best_name, best_d
