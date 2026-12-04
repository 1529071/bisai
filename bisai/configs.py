# -*- coding: utf-8 -*-
"""配置加载与校验（航点 / 任务 / 标签 / 模型映射）。"""
import os
import yaml

WAYPOINT_KEYS = {"x", "y", "yaw"}
META_KEYS = {"note", "meta", "comment"}


def load_yaml(path):
    with open(path, "r", encoding="utf-8") as fp:
        return yaml.safe_load(fp)


def load_waypoints(path):
    """返回 {name: {'x','y','yaw'}}；必须有 p00 原点。"""
    raw = load_yaml(path)
    if not isinstance(raw, dict):
        raise ValueError("waypoints.yaml 顶层必须是映射")
    points = {}
    for name, val in raw.items():
        if name in META_KEYS or not isinstance(val, dict):
            continue
        missing = WAYPOINT_KEYS - set(val)
        if missing:
            raise ValueError("%s 缺少字段 %s" % (name, sorted(missing)))
        points[name] = {"x": float(val["x"]), "y": float(val["y"]), "yaw": float(val["yaw"])}
    if "p00" not in points:
        raise ValueError("航点表必须包含原点 p00")
    if points["p00"]["x"] != 0.0 or points["p00"]["y"] != 0.0:
        raise ValueError("p00 必须是 (0, 0) 建图原点")
    return points


def load_tasks(path, waypoints=None):
    raw = load_yaml(path)
    if not isinstance(raw, dict):
        raise ValueError("tasks.yaml 顶层必须是映射")
    tasks = {}
    for route, seq in raw.items():
        if not isinstance(seq, list) or not seq:
            raise ValueError("路线 %s 必须是非空列表" % route)
        if waypoints is not None:
            unknown = [p for p in seq if p not in waypoints]
            if unknown:
                raise ValueError("路线 %s 引用了不存在的航点 %s" % (route, unknown))
        tasks[route] = list(seq)
    return tasks


def load_labels(path):
    raw = load_yaml(path)
    classes = raw.get("classes") if isinstance(raw, dict) else None
    if not isinstance(classes, dict) or not classes:
        raise ValueError("labels.yaml 需要非空 classes 映射")
    return dict(classes)


def load_models(path):
    raw = load_yaml(path)
    models = raw.get("models") if isinstance(raw, dict) else None
    if not isinstance(models, dict) or not models:
        raise ValueError("models.yaml 需要非空 models 映射")
    for name, m in models.items():
        if "file" not in m:
            raise ValueError("模型 %s 缺少 file 字段" % name)
        if not str(m["file"]).endswith(".pt"):
            raise ValueError("模型 %s 的 file 必须是 .pt" % name)
    return {"input_size": int(raw.get("input_size", 640)), "models": dict(models)}
