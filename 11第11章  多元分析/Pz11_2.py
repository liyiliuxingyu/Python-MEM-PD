#程序文件Pz11_2.py
from pathlib import Path

from matplotlib import rc_file
import numpy as np; import matplotlib.pyplot as plt
from sklearn.cluster import KMeans; from sklearn import metrics

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
X=np.load("Pzdata11_1.npy")
S=[]; K=10
for k in range(2,K+1):
    labels = KMeans(k).fit_predict(X)
    S.append(metrics.silhouette_score(X,labels,metric='euclidean'))  #计算轮廓系数
plt.rc('font',size=16)
plt.plot(range(2,K+1), S, 'b*-')
plt.xlabel('簇的个数'); plt.ylabel('轮廓系数'); plt.show()




