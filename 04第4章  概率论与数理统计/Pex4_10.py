# 程序文件 Pex4_10.py
from pathlib import Path

from matplotlib import rc_file
import matplotlib.pyplot as plt
import numpy as np

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)

# 原表依次交替记录身高、体重，每对数值对应一个人。
hw = np.loadtxt("Pdata4_6_2.txt").reshape(-1, 2)
plt.rc("font", size=16)
plt.boxplot(hw, tick_labels=["身高", "体重"])
plt.savefig("figure4_10.png", dpi=500)
plt.show()
