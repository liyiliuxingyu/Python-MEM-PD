"""为 Pillow 教材示例选用系统字体。"""
from pathlib import Path

from PIL import ImageFont


def example_font(size, *, latin_only=False):
    candidates = [("simsun.ttc", 0), ("NotoSerifCJKsc-Regular.otf", 0),
                  ("NotoSerifCJK-Regular.ttc", 2)]  # 字体集合中索引 2 对应简体中文
    if latin_only:
        candidates.append((Path(__file__).with_name("simsunb.ttf"), 0))

    for filename, index in candidates:
        try:
            return ImageFont.truetype(filename, size, index=index)
        except OSError:
            continue
    raise OSError("请安装宋体或思源宋体的 Noto Serif CJK SC 字体。")
