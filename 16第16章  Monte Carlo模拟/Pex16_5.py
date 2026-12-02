#程序文件Pex16_5.py
from numpy.random import rand
import numpy as np
N = 1_000_000
x, y = rand(2, N)
inside = x**2 + y**2 < 1
print(4 * inside.mean())


