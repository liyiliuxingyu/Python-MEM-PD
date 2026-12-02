#程序文件Pz11_1
from pathlib import Path

from matplotlib import rc_file
import numpy as np  
import matplotlib.pyplot as plt; from sklearn.cluster import KMeans

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
mean=np.array([[-2, -2],[2, 2], [6,6]])
cov=np.array([[[0.3, 0], [0, 0.3]],[[0.4, 0], [0, 0.4]],[[0.5, 0], [0, 0.5]]])
X = np.vstack([np.random.multivariate_normal(center, covariance, 1000)
               for center, covariance in zip(mean, cov, strict=True)])
plt.rc('font',size=16)
plt.rc('axes',unicode_minus=False); plt.subplot(121)
plt.scatter(*X.T, marker='.')  #画模拟数据散点图
np.save("Pzdata11_1.npy",X)  #保存数据供下面使用
K = 10
# inertia_ 是每个样本到其簇中心的距离平方和，即簇内离差平方和之和。
TSSE = [KMeans(n_clusters=k).fit(X).inertia_ for k in range(1, K + 1)]
plt.subplot(122); plt.style.use('ggplot')
plt.plot(range(1,K+1), TSSE, 'b*-')
plt.xlabel('簇的个数'); plt.ylabel('簇内离差平方和之和'); plt.show()




