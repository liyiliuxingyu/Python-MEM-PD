#程序文件Pex3_17.py
from itertools import pairwise

import matplotlib.pyplot as plt
import numpy as np

d = 200.0
speed = 1.0
times = np.linspace(0, 400.0, 201)
dt = times[1] - times[0]
corners = [(-d, d), (d, d), (d, -d), (-d, -d)]
positions = np.empty((len(times), len(corners), 2))
positions[0] = corners

# 每一步的四个追逐方向都由上一步的位置计算。
for previous, current in pairwise(positions):
    directions = np.roll(previous, -1, axis=0) - previous
    lengths = np.linalg.norm(directions, axis=1, keepdims=True)
    current[:] = previous + speed * dt * directions / lengths

for path in positions.transpose(1, 0, 2):
    plt.plot(path[:, 0], path[:, 1])
plt.savefig("figure3_17.png", dpi=500)
plt.show()
