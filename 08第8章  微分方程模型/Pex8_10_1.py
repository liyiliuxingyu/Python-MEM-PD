#程序文件Pex8_10_1.py
import sys
from itertools import batched

import numpy as np
from scipy.optimize import curve_fit

def read_observations(lines):
    """逐年读取观测，年份与人口在每组内一一对应。"""
    if sys.version_info >= (3, 13):
        pairs = batched(lines, 2, strict=True)
    else:
        pairs = batched(lines, 2)  # 3.12 中末组缺行时，下面的二元解包会报错。
    for year_line, population_line in pairs:
        years = map(int, year_line.split())
        population = map(float, population_line.split())
        yield from zip(years, population, strict=True)


def logistic(t, r, xm):
    return xm / (1 + (xm / 3.9 - 1) * np.exp(-r * (t - 1790)))


with open("Pdata8_10_1.txt", encoding="ascii") as data:
    years, population = zip(*read_observations(data))
np.savetxt("Pdata8_10_2.txt", (years, population))

bounds = ((0, 200), (0.1, 1000))
params, _ = curve_fit(logistic, years[1:], population[1:], bounds=bounds)
print(params)
print("2010年的预测值为：", logistic(2010, *params))

