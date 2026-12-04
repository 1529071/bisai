# -*- coding: utf-8 -*-
"""中文路径安全的图像读写（绕开 cv2.imread 对非 ASCII 路径返回 None 的坑）。"""
import os
import numpy as np
import cv2


def imread(path, flags=cv2.IMREAD_COLOR):
    p = os.fspath(path)
    if not os.path.exists(p):
        return None
    data = np.fromfile(p, dtype=np.uint8)
    if data.size == 0:
        return None
    return cv2.imdecode(data, flags)


def imwrite(path, img):
    p = os.fspath(path)
    ext = os.path.splitext(p)[1]
    if not ext:
        ext = ".png"
        p = p + ext
    ok, buf = cv2.imencode(ext, img)
    if not ok:
        return False
    buf.tofile(p)
    return True
