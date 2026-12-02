#程序文件Pex12_1.py
import numpy as np
from sklearn.linear_model import LinearRegression
a=np.loadtxt("Pdata12_1.txt")   #加载表中x1,x2,y的13行3列数据
x, target = a[:, :2], a[:, 2]
md = LinearRegression().fit(x, target)    #构建并拟合模型
y=md.predict(x)       #求预测值
b0=md.intercept_; b12=md.coef_   #输出回归系数
R2=md.score(x, target)      #计算R^2
print(f"b0={b0:.4f}\nb12={b12[0]:.4f}{b12[1]:10.4f}")
print(f"拟合优度R^2={R2:.4f}")
