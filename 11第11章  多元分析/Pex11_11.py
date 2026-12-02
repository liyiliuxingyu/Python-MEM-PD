#程序文件Pex11_11.py
import numpy as np
from sklearn import preprocessing as pp
import scipy.cluster.hierarchy as sch
from scipy.spatial import distance
import matplotlib.pyplot as plt
a=np.loadtxt("Pdata11_11.txt")
b=pp.minmax_scale(a.T)   #数据规格化
d = distance.pdist(b)  #求对象之间的两两距离向量
dd = distance.squareform(d)  #转换为矩阵格式
z=sch.linkage(d); print(z) #进行聚类并显示
s = [str(i) for i in range(1, len(b) + 1)]
plt.rc('font',size=16)
sch.dendrogram(z,labels=s); plt.show()  #画聚类图
