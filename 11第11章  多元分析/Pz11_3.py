#程序文件Pz11_3
from pathlib import Path

from matplotlib import rc_file
import numpy as np; import matplotlib.pyplot as plt
from sklearn.cluster import KMeans; from sklearn import metrics

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
X=np.load("Pzdata11_1.npy")
K = 10
TSSE = []
for k in range(1, K + 1):
    model = KMeans(n_clusters=k).fit(X)
    # 按每个样本的标签找到它的中心，显式计算所有簇的离差平方和。
    residuals = X - model.cluster_centers_[model.labels_]
    TSSE.append(np.sum(residuals**2))
plt.style.use('ggplot'); plt.plot(range(1,K+1), TSSE, 'b*-')
plt.xlabel('簇的个数');
plt.ylabel('簇内离差平方和之和'); plt.show()




