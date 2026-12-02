# -*- coding: utf-8 -*-
"""牛顿插值法。原例由 tete 于 2016 年编写。"""
from math import prod

from Pfun7_3 import diff_quo


def get_Wi(i=0, xi=()):
    """返回基函数 (x - xi[0]) ⋯ (x - xi[i-1])。"""
    def Wi(x):
        return prod(x - node for node in xi[:i])

    return Wi


def get_Newton_inter(xi, fi):
    """由节点和函数值构造牛顿插值多项式。"""
    if len(xi) != len(fi) or not len(xi):
        raise ValueError("需提供等长、非空的节点与函数值")
    terms = [
        (diff_quo(xi[:i + 1], fi[:i + 1]), get_Wi(i, xi))
        for i in range(len(xi))
    ]

    def Newton_inter(x):
        return sum(coefficient * basis(x) for coefficient, basis in terms)

    return Newton_inter


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    sr_x = range(-50, 51, 10)
    sr_fx = [x**2 for x in sr_x]
    interpolate = get_Newton_inter(sr_x, sr_fx)
    tmp_x = range(-50, 51)
    tmp_y = [interpolate(x) for x in tmp_x]

    plt.figure("I love china")
    plt.plot(sr_x, sr_fx, linestyle="", marker="o", color="b")
    plt.plot(tmp_x, tmp_y, linestyle="--", color="r")
    plt.show()
