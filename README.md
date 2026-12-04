# bisai

智慧社区 · 赛题十四 —— **环境自测用最小工程**（非比赛正式代码）。

这个仓库当前的用途：给"环境依赖与预装"这套 Python 环境提供一个**能真跑起来**的最小工程，
用来验证 numpy / opencv / PyYAML / pillow 在本机可用。等正式比赛程序写好后再替换。

## 目录

```
config/            四个 yaml（航点 / 任务 / 标签 / 模型映射）
map/mymap.pgm      合成地图（400x300，0.05 m/px）
bisai/             可跑代码
  configs.py       配置加载与校验
  imageio.py       中文路径安全的 imread/imwrite
  detect.py        HSV 颜色检测（模拟目标检测前置）
  nav.py           航点距离 / 路径长度 / 最近点
  make_map.py      生成合成 PGM 地图
  mark_waypoints.py  CLI：--check 校验、--render 出预览图
tests/             unittest
```

## 跑法

```bat
E:\bicai\venv\Scripts\python.exe -m bisai.make_map
E:\bicai\venv\Scripts\python.exe -m bisai.mark_waypoints --check
E:\bicai\venv\Scripts\python.exe -m bisai.mark_waypoints --render preview.png
E:\bicai\venv\Scripts\python.exe -m unittest discover -s tests -p "test_*.py" -v
```
