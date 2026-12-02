#程序文件Pex12_5.py
import numpy as np; import matplotlib.pyplot as plt
from sklearn.linear_model import Lasso, LassoCV
from scipy.stats import zscore
plt.rc('font',size=16)
plt.rc('text', usetex=True)  #没装LaTeX宏包把该句注释
a=np.loadtxt("Pdata12_3.txt")
aa=zscore(a)  #数据标准化
x, y = aa[:, :-1], aa[:, -1]  # 最后一列是因变量
kk = np.logspace(-4, 0, 100)
coefficients = np.array([Lasso(alpha=k).fit(x, y).coef_ for k in kk])
styles = ['s-r','*-k','p-b']
for curve, style in zip(coefficients.T, styles, strict=True):
    plt.plot(kk, curve, style)
plt.legend(['$x_1$','$x_2$','$x_3$'],fontsize=15); plt.show()
mdcv=LassoCV(alphas=kk).fit(x, y)
print("最优alpha=",mdcv.alpha_) 
#md0=Lasso(mdcv.alpha_).fit(x,y)  #构建并拟合模型
md0=Lasso(0.21).fit(x,y)  #构建并拟合模型
cs0=md0.coef_  #提出标准化数据的回归系数b1,b2,b3
print("标准化数据的所有回归系数为：",cs0)
mu=np.mean(a,axis=0); s=np.std(a,axis=0,ddof=1) #计算所有指标的均值和标准差
params=[mu[-1]-s[-1]*sum(cs0*mu[:-1]/s[:-1]),s[-1]*cs0/s[:-1]] 
print("原数据的回归系数为：",params)
print("拟合优度：",md0.score(x,y))
