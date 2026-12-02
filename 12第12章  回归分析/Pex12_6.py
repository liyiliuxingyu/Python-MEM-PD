 #程序文件Pex12_6.py
import numpy as np; import matplotlib.pyplot as plt
import statsmodels.api as sm
from sklearn.linear_model import Lasso
from scipy.stats import zscore
#plt.rc('text', usetex=True)  #没装LaTeX宏包把该句注释
a=np.loadtxt("Pdata12_6.txt")  #加载表中的9行5列数据
x = a[:, :-1]  #提出自变量观测值矩阵
X = sm.add_constant(x)
md=sm.OLS(a[:, -1], X).fit()  #构建并拟合模型
print(md.summary())  #输出模型的所有结果

aa=zscore(a)  #数据标准化
x, y = aa[:, :-1], aa[:, -1]  # 最后一列是因变量
kk = np.logspace(-4, 0, 100)
coefficients = np.array([Lasso(alpha=k).fit(x, y).coef_ for k in kk])
styles = ['s-r','*-k','p-b','^-y']
for curve, style in zip(coefficients.T, styles, strict=True):
    plt.plot(kk, curve, style)
plt.legend(['$x_1$','$x_2$','$x_3$','$x_4$'],fontsize=15); plt.show()
md0=Lasso(0.05).fit(x,y)  #构建并拟合模型
cs0=md0.coef_  #提出标准化数据的回归系数b1,b2,b3,b4
print("标准化数据的所有回归系数为：",cs0)
mu=a.mean(axis=0); s=a.std(axis=0,ddof=1) #计算所有指标的均值和标准差
params=[mu[-1]-s[-1]*sum(cs0*mu[:-1]/s[:-1]),s[-1]*cs0/s[:-1]] 
print("原数据的回归系数为：",params)
print("拟合优度：",md0.score(x,y))
