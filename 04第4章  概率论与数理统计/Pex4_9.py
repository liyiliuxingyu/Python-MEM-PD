# 程序文件 Pex4_9.py
from pathlib import Path

from matplotlib import rc_file
import matplotlib.pyplot as plt
import numpy as np

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)

# 数据的两行分别是女子和男子的观测值，boxplot 按列分组。
scores = np.loadtxt("Pdata4_9.txt").T
plt.rc("font", size=16)
plt.boxplot(scores, tick_labels=["女子", "男子"])
plt.savefig("figure4_9.png", dpi=500)
plt.show()
