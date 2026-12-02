#程序文件Pex13_5.py
import matplotlib.pyplot as plt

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

fun(0.975,"s-")
fun(0.97,"*-")

plt.legend(("正常代谢","增加运动"),prop={'family': 'SimHei', 'size': 15})
plt.show()

