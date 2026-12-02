#程序文件Pex13_5_3.py
from pathlib import Path

from matplotlib import rc_file
import matplotlib.pyplot as plt

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)

def fun(delta, *styles):
    weight = 100
    weights = []
    for week in range(1, 11):
        weight = delta * weight + 2.5 - 0.125 * week
        weights.append(weight)
    print(weights)

    weeks = 0  # 第二阶段从第一阶段的末值继续
    while weight >= 75:
        weeks += 1
        weight = delta * weight + 1.25
        weights.append(weight)
    print(f"k={weeks}时,w({weeks})={weight:.4f}")
    plt.plot(range(1, len(weights) + 1), weights, styles[0])

def fun2(datas,labels):
    for data, style in datas:
        fun(data, style)
    plt.legend(labels, fontsize=16)
    plt.show()

fun2([(0.975,"s-"),(0.97,"*-")],("正常代谢","增加运动"))
