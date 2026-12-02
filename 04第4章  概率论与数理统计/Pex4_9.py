# 程序文件 Pex4_9.py
import matplotlib.pyplot as plt
import numpy as np

# 数据的两行分别是女子和男子的观测值，boxplot 按列分组。
scores = np.loadtxt("Pdata4_9.txt").T
plt.rc("font", size=16, family="sans-serif")
plt.rcParams["font.sans-serif"] = [
    "SimHei", "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", "DejaVu Sans"
]
plt.boxplot(scores, tick_labels=["女子", "男子"])
plt.savefig("figure4_9.png", dpi=500)
plt.show()
