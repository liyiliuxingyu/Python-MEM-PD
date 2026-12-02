#程序文件Pex8_10_1.py
from itertools import batched

import numpy as np
from scipy.optimize import curve_fit
# 每两行是一组年代和人口，行尾可能有多余的制表符。
a = []
b = []
with open("Pdata8_10_1.txt") as data:
    for year_line, population_line in batched(data, 2):
        a.extend(map(int, year_line.split()))
        b.extend(map(float, population_line.split()))
c=np.vstack((a,b))  #构造两行的数组
np.savetxt("Pdata8_10_2.txt", c)  #把数据保存起来供下面使用
x=lambda t, r, xm: xm/(1+(xm/3.9-1)*np.exp(-r*(t-1790)))
bd=((0, 200), (0.1,1000))  #约束两个参数的下界和上界
popt, pcov=curve_fit(x, a[1:], b[1:], bounds=bd)
print(popt); print("2010年的预测值为：", x(2010, *popt))

