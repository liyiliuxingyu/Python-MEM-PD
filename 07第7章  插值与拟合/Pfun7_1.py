#程序文件名Pfun7_1.py
from math import prod


def w(x, y, i, x0):
    """计算第 i 个拉格朗日基函数在 x0 处的值。"""
    return prod(
        (x0 - node) / (x[i] - node)
        for j, node in enumerate(x) if j != i
    )


def Lag_intp(x, y, x0):
    if len(x) != len(y):
        raise ValueError("插值节点与函数值的数量必须相同")
    return sum(value * w(x, y, i, x0) for i, value in enumerate(y))
