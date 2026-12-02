# 程序文件 Pex4_10.py
import matplotlib.pyplot as plt
import numpy as np

# 原表依次交替记录身高、体重，每对数值对应一个人。
hw = np.loadtxt("Pdata4_6_2.txt").reshape(-1, 2)
plt.rc("font", size=16, family="sans-serif")
plt.rcParams["font.sans-serif"] = [
    "SimHei", "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", "DejaVu Sans"
]
plt.boxplot(hw, tick_labels=["身高", "体重"])
plt.savefig("figure4_10.png", dpi=500)
plt.show()
