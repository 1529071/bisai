# -*- coding: utf-8 -*-
"""生成一张合成 PGM 地图（灰度：254=自由, 0=障碍）。"""
import os
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
MAP_PATH = os.path.join(HERE, "..", "map", "mymap.pgm")
W, H = 400, 300


def build():
    img = np.full((H, W), 254, dtype=np.uint8)
    # 四周墙体
    img[0:6, :] = 0
    img[-6:, :] = 0
    img[:, 0:6] = 0
    img[:, -6:] = 0
    # 几块障碍物（楼栋）
    img[60:110, 80:150] = 0
    img[170:220, 240:330] = 0
    img[120:160, 180:210] = 0
    return img


def main():
    os.makedirs(os.path.dirname(os.path.abspath(MAP_PATH)), exist_ok=True)
    img = build()
    ok = cv2.imwrite(MAP_PATH, img)
    if not ok:
        raise SystemExit("写地图失败: " + MAP_PATH)
    print("map written:", os.path.abspath(MAP_PATH), img.shape, "free_ratio=%.3f" % float((img > 128).mean()))


if __name__ == "__main__":
    main()
