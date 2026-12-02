#程序文件Pan11_1.py
from pathlib import Path

from matplotlib import rc_file
import numpy as np; import pandas as pd
from sklearn import decomposition as dc
from scipy.stats import zscore
import matplotlib.pyplot as plt

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
c=pd.read_excel("Pan11_1_1.xlsx",usecols=np.arange(1,7))
c = c.to_numpy(dtype=float)
d=zscore(c)          #数据标准化
r=np.corrcoef(d.T)   #求相关系数矩阵
pd.DataFrame(r).to_excel('Pan11_1_2.xlsx')
val = np.linalg.eigvalsh(r)[::-1]  # 实对称相关矩阵的特征值，按降序计算权重
cs=np.cumsum(val)  #求特征值的累加和
print("特征值为：",val,"\n累加和为：",cs)
fa = dc.FactorAnalysis(n_components = 2)  #构建模型
dd = fa.fit_transform(d)  # 拟合模型并计算因子得分
print("载荷矩阵为：\n",fa.components_)
print("特殊方差为：\n",fa.noise_variance_)
w=val[:2]/sum(val[:2])  #计算两个因子的权重
df=dd @ w        #计算每个评价对象的因子总分
tf=np.sum(c,axis=1)     #计算每个评价对象的实分总分
#构造pandas数据框,第1列到第5列数据分别为因子1得分，因子2得分，因子总分、实分总分和序号
pdf=pd.DataFrame(np.c_[dd,df,tf,np.arange(1, len(c) + 1)],columns=['f1','f2','yf','tf','xh'])
spdf1=pdf.sort_values(by='yf',ascending = False)  #y因子总分从高到低排序
spdf2=pdf.sort_values(by='tf',ascending=False)  #实分总分从高到低排序
print("排序结果为：\n",spdf1,'\n',spdf2)
plt.rc('axes',unicode_minus=False)
plt.plot(dd[:,0],dd[:,1],'.')
for student, (x, y) in enumerate(dd, start=1):
    plt.text(x, y + 0.03, f"A{student}")
plt.xlabel("基础课因子得分"); plt.ylabel("开闭卷因子得分"); plt.show()
