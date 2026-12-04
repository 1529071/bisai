# -*- coding: utf-8 -*-
"""HSV 颜色检测：模拟"先粗筛目标再交给模型"的前置步骤。"""
import numpy as np
import cv2

RED_LOWER = (0, 120, 70)
RED_UPPER = (10, 255, 255)


def detect_color(bgr, lower=RED_LOWER, upper=RED_UPPER, min_area=100, kernel=5):
    """返回按面积降序的 [(x, y, w, h, area)]。"""
    if bgr is None:
        raise ValueError("bgr 不能为 None")
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array(lower, dtype=np.uint8), np.array(upper, dtype=np.uint8))
    if kernel and kernel > 1:
        k = np.ones((kernel, kernel), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, k)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []
    for c in contours:
        area = cv2.contourArea(c)
        if area >= min_area:
            x, y, w, h = cv2.boundingRect(c)
            boxes.append((int(x), int(y), int(w), int(h), int(area)))
    boxes.sort(key=lambda b: -b[4])
    return boxes
