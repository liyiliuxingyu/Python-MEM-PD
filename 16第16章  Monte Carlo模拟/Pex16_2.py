#程序文件Pex16_2.py
from itertools import pairwise

from numpy.random import rand
import numpy as np
n=10000; a=rand(n);
p=np.array([0.2,0.05,0.01,0.06,0.08,0.1,0.3,0.05,0.03,0.12])
boundaries = np.cumsum(p)
c = [np.sum(a <= boundaries[0])]
for lower, upper in pairwise(boundaries):
    c.append(np.sum((lower < a) & (a <= upper)))
print(c)
