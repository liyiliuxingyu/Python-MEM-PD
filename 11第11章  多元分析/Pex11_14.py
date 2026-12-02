#程序文件Pex11_14.py
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
a=pd.read_csv("iris.csv")
b = a.drop(columns="Species")
md = KMeans(3)
labels = md.fit_predict(b)
b['cluster']=labels  #数据框b添加一个列变量cluster
c=b.cluster.value_counts()  #各类频数统计
plt.rc('font',family='SimHei'); plt.rc('font',size=16)
styles = ["^r", ".k", "*b"]
plt.subplot(121)
for cluster, style in enumerate(styles):
    points = b.loc[labels == cluster]
    plt.plot(points["Petal_Length"], points["Petal_Width"], style,
             markersize=3, label=str(cluster))
plt.legend()
plt.xlabel("(a)KMeans聚类结果")

plt.subplot(122)
species_labels = [("setosa", "setosa"), ("versicolor", "versicolour"), ("virginica", "virginica")]
for (species, label), style in zip(species_labels, styles, strict=True):
    points = a.loc[a["Species"] == species]
    plt.plot(points["Petal_Length"], points["Petal_Width"], style,
             markersize=3, label=label)
plt.legend(loc='lower right')
plt.xlabel("(b)原数据的类别")
plt.show()
