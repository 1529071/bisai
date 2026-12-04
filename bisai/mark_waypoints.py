# -*- coding: utf-8 -*-
"""标点工具 CLI。

  python -m bisai.mark_waypoints --check
  python -m bisai.mark_waypoints --render preview.png
"""
import os
import sys
import argparse

import numpy as np
from PIL import Image, ImageDraw

from . import configs
from . import imageio

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CFG = os.path.join(ROOT, "config")
MAP = os.path.join(ROOT, "map", "mymap.pgm")
RES = 0.05  # m/px


def load_all():
    wp = configs.load_waypoints(os.path.join(CFG, "waypoints.yaml"))
    tasks = configs.load_tasks(os.path.join(CFG, "tasks.yaml"), wp)
    labels = configs.load_labels(os.path.join(CFG, "labels.yaml"))
    models = configs.load_models(os.path.join(CFG, "models.yaml"))
    return wp, tasks, labels, models


def check():
    problems = []
    try:
        wp, tasks, labels, models = load_all()
    except Exception as e:
        print("[FAIL] 配置加载失败: %r" % e)
        return 1

    print("waypoints : %d (%s)" % (len(wp), ", ".join(sorted(wp))))
    print("tasks     : %d (%s)" % (len(tasks), ", ".join(sorted(tasks))))
    print("labels    : %d" % len(labels))
    print("models    : %d (input_size=%d)" % (len(models["models"]), models["input_size"]))

    if not os.path.exists(MAP):
        problems.append("地图不存在: %s（先跑 python -m bisai.make_map）" % MAP)
    else:
        img = imageio.imread(MAP, 0)
        if img is None:
            problems.append("地图读取失败")
        else:
            print("map       : %dx%d free_ratio=%.3f" % (img.shape[1], img.shape[0], float((img > 128).mean())))

    from .nav import route_length
    for name, seq in tasks.items():
        print("  route %s: %d 点, 长度 %.3f m" % (name, len(seq), route_length(wp, seq)))

    if models["input_size"] not in (320, 416, 512, 640, 1280):
        problems.append("input_size 异常: %d" % models["input_size"])
    if len(models["models"]) != 6:
        problems.append("模型数量应为 6，实际 %d" % len(models["models"]))

    if problems:
        for p in problems:
            print("[FAIL]", p)
        return 1
    print("[OK] check passed")
    return 0


def render(out_path):
    wp, tasks, labels, models = load_all()
    img = imageio.imread(MAP, 0)
    if img is None:
        raise SystemExit("地图读取失败，请先 python -m bisai.make_map")
    h, w = img.shape
    rgb = np.stack([img] * 3, axis=-1).astype(np.uint8)
    pil = Image.fromarray(rgb)
    draw = ImageDraw.Draw(pil)

    def to_px(p):
        return (int(w / 2 + p["x"] / RES), int(h / 2 - p["y"] / RES))

    # 路线 A（黄线，ASCII 文本避免字体缺字）
    seq = tasks.get("A", [])
    pts = [to_px(wp[k]) for k in seq]
    if len(pts) >= 2:
        draw.line(pts, fill=(255, 200, 0), width=2)
    for name, p in wp.items():
        x, y = to_px(p)
        draw.ellipse([x - 4, y - 4, x + 4, y + 4], outline=(255, 0, 0), width=2)
        draw.text((x + 6, y - 6), name, fill=(0, 0, 255))
    pil.save(out_path)
    print("rendered:", os.path.abspath(out_path), pil.size)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="waypoint tool")
    ap.add_argument("--check", action="store_true", help="校验配置与地图")
    ap.add_argument("--render", metavar="PNG", help="输出预览图")
    args = ap.parse_args(argv)
    if args.render:
        return render(args.render)
    if args.check:
        return check()
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
