#程序文件Pex2_16.py
from math import sin
from time import perf_counter

import numpy as np

x = [i * 0.01 for i in range(1_000_000)]
y = np.array(x)
start = perf_counter()
x = [sin(value) for value in x]
print("math.sin:", perf_counter() - start)

start = perf_counter()
y = np.sin(y)
print("numpy.sin:", perf_counter() - start)
