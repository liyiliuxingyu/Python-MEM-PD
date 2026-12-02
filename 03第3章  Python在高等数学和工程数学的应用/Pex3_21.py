#程序文件Pex3_21.py
from math import isfinite

try:
    from math import signbit  # Python 3.15 起提供
except ImportError:
    from math import copysign

    def signbit(x):
        return copysign(1.0, x) < 0

import numpy as np
from scipy.optimize import fsolve

def binary_search(f, eps, a, b):
    """用二分法找到函数值绝对值不超过 eps 的点。"""
    if not (isfinite(a) and isfinite(b) and a <= b and isfinite(eps) and eps >= 0):
        raise ValueError("区间端点须有限且有序，误差限须有限且非负")

    def value(x):
        y = f(x)
        if not isfinite(y):
            raise ValueError("函数值须为有限实数")
        return y

    fa, fb = value(a), value(b)
    if fa != 0 and fb != 0 and signbit(fa) == signbit(fb):
        raise ValueError("区间两端的函数值须异号，或至少一端为零")
    if min(abs(fa), abs(fb)) <= eps:
        return a if abs(fa) <= abs(fb) else b

    while True:
        # 根据端点的符号选择中点公式，避免大数相加或相减时溢出。
        c = (a + b) / 2 if a <= 0 <= b else a + (b - a) / 2
        if c == a or c == b:
            raise ArithmeticError("浮点精度不足以达到给定误差限")
        fc = value(c)
        if abs(fc) <= eps:
            return c
        if signbit(fa) == signbit(fc):
            a, fa = c, fc
        else:
            b = c

def newton_iter(f, eps, x0, dx=1E-8):  #牛顿迭代法函数
    def df(x):  # 用中心差分近似导数
        return (f(x + dx) - f(x - dx)) / (2 * dx)
    x1=x0-f(x0)/df(x0)
    while np.abs(x1-x0)>=eps:
        x1, x0=x1-f(x1)/df(x1), x1
    return x1

f=lambda x: x**3+1.1*x**2+0.9*x-1.4
print("二分法求得的根为：", binary_search(f,1E-6,0,1))
print("牛顿迭代法求得的根为：",newton_iter(f,1E-6,0))
print("直接调用SciPy求得的根为：",fsolve(f,0))
