"""为 Pillow 例题选择简体中文字体和字形集合。"""
from itertools import count
import os
from pathlib import Path
import sys

from PIL import ImageFont


def _mac_sc_font(size):
    # 苹果字体集合包含多个地区字面，不同系统上的索引可能不同。
    for filename, family in (("Songti.ttc", "Songti SC"), ("PingFang.ttc", "PingFang SC")):
        first_match = None
        for index in count():
            try:
                font = ImageFont.truetype(filename, size, index=index)
            except OSError:
                break
            name, style = font.getname()
            if name == family:
                if style.casefold() in {"regular", "normal", "常规体"}:
                    return font
                if first_match is None:
                    first_match = font
        if first_match is not None:
            return first_match
    return None


def example_font(size, *, latin_only=False):
    """显式指定的文件优先；TTC 的字面可用 PYTHON_MEM_PD_FONT_INDEX 指定。"""
    custom = os.getenv("PYTHON_MEM_PD_FONT")
    if custom:
        path = Path(custom).expanduser()
        if not path.is_file():
            raise FileNotFoundError(path)
        index = int(os.getenv("PYTHON_MEM_PD_FONT_INDEX", "0"))
        return ImageFont.truetype(path, size, index=index)

    candidates = []
    if sys.platform == "win32":
        candidates.extend([("simsun.ttc", 0), ("msyh.ttc", 0)])
    elif sys.platform == "darwin":
        font = _mac_sc_font(size)
        if font is not None:
            return font

    candidates.extend([
        ("NotoSerifCJKsc-Regular.otf", 0), ("NotoSerifCJK-Regular.ttc", 2),
        ("NotoSansCJKsc-Regular.otf", 0), ("NotoSansCJK-Regular.ttc", 2),
        ("SourceHanSerifSC-Regular.otf", 0), ("wqy-zenhei.ttc", 0),
    ])
    if latin_only:
        candidates.append((Path(__file__).with_name("simsunb.ttf"), 0))

    for filename, index in candidates:
        try:
            return ImageFont.truetype(filename, size, index=index)
        except OSError:
            continue
    raise OSError("未找到简体中文字体，请安装 Noto CJK SC，或设置 PYTHON_MEM_PD_FONT。")
