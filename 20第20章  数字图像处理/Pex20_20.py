# 程序文件 Pex20_20.py
from display_support import show_image
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

# 按编号读入，转为浮点数，避免无符号像素相减时溢出。
pieces = []
for path in sorted(Path("附件1").glob("*.bmp")):
    with Image.open(path) as image:
        pieces.append(np.array(image, dtype=float))

if not pieces:
    raise FileNotFoundError("附件1 中没有 BMP 切片")

order = deque([0])
remaining = list(range(1, len(pieces)))
while remaining:
    left_edge = pieces[order[0]][:, 0]
    right_edge = pieces[order[-1]][:, -1]
    left_cost, left_index = min(
        (np.abs(left_edge - pieces[i][:, -1]).sum(), i) for i in remaining
    )
    right_cost, right_index = min(
        (np.abs(right_edge - pieces[i][:, 0]).sum(), i) for i in remaining
    )

    # 纯白边界位于页外。两边均未到页外时，选择接缝差异更小的一侧。
    if np.all(left_edge == 255):
        attach_left = False
    elif np.all(right_edge == 255):
        attach_left = True
    else:
        attach_left = left_cost < right_cost

    if attach_left:
        order.appendleft(left_index)
        remaining.remove(left_index)
    else:
        order.append(right_index)
        remaining.remove(right_index)

print(np.array(order))
assembled = np.hstack([pieces[i] for i in order])
show_image(Image.fromarray(assembled))
