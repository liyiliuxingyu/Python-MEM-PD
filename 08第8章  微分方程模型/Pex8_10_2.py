#程序文件Pex8_10_2.py
import numpy as np
t0, x0 = np.loadtxt("Pdata8_10_2.txt")  # 年代和对应的人口
b=np.diff(x0)/10/x0[:-1]  #构造线性方程组的常数项列
a=np.column_stack((np.ones(len(x0) - 1), -x0[:-1])) #构造线性方程组系数矩阵
r, coefficient = np.linalg.pinv(a) @ b
xm = r / coefficient
print("人口增长率r和人口最大值xm的拟合值分别为", np.round([r,xm],4))
xhat=xm/(1+(xm/3.9-1)*np.exp(-r*(2010-1790)))  #求预测值
print("2010年的预测值为：",round(xhat,4))

