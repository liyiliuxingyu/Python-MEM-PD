#程序文件Pex13_5_1.py
from pathlib import Path

from matplotlib import rc_file
import matplotlib.pyplot as plt

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
plt.rc('font',size=16)
def fun(delta,*s):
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
    plt.plot(range(1, len(weights) + 1), weights, s[0])  #传入的s是tuple类型

fun(0.975,"s-"); fun(0.97,"*-")
plt.legend(("正常代谢","增加运动"))
plt.xlabel("$k$/周"); plt.ylabel("$w$/kg") 
plt.show()
