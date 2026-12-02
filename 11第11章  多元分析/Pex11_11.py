# 程序文件 Pex11_11.py
import matplotlib.pyplot as plt
import numpy as np
from scipy.cluster import hierarchy
from scipy.spatial import distance
from sklearn.preprocessing import minmax_scale

# 原表每列是一个对象，转置后按特征进行极差标准化。
a = np.loadtxt("Pdata11_11.txt")
b = minmax_scale(a.T)
d = distance.pdist(b)
dd = distance.squareform(d)  # 将距离向量还原为对称矩阵
z = hierarchy.linkage(d, method="single")
print(z)

plt.rc("font", size=16)
hierarchy.dendrogram(z, labels=[str(i) for i in range(1, len(b) + 1)])
plt.show()
