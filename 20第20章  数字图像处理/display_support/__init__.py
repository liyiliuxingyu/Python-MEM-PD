"""第 20 章的桌面显示、无窗口运行和 Unicode 图像路径。"""
import argparse
import os
from pathlib import Path
import sys


def headless():
    if os.environ.get("PYTHON_MEM_PD_HEADLESS") == "1":
        return True
    return sys.platform.startswith("linux") and not (
        os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")
    )


def show_image(image):
    if headless():
        image.load()
    else:
        image.show()


def pyplot():
    import matplotlib

    if headless():
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def show_plot(plt):
    if headless():
        plt.gcf().canvas.draw()
    else:
        plt.show()


def opencv_gui():
    import cv2

    parser = argparse.ArgumentParser()
    parser.add_argument("--headless", action="store_true", help="处理并保存图像，不打开窗口")
    options = parser.parse_args()
    return not (options.headless or headless()) and bool(cv2.currentUIFramework())


def read_image(path):
    import cv2
    import numpy as np

    # 用 Python 打开 Unicode 路径，再交给 OpenCV 解码。
    data = np.frombuffer(Path(path).read_bytes(), dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
    if image is None:
        raise ValueError(f"无法解码图像：{path}")
    return image


def write_image(path, image):
    import cv2

    path = Path(path)
    ok, encoded = cv2.imencode(path.suffix, image)
    if not ok:
        raise OSError(f"无法编码图像：{path}")
    path.write_bytes(encoded.tobytes())
