#程序文件Pex12_10.py
import numpy as np
from sklearn.linear_model import LogisticRegression
a=np.loadtxt("Pdata12_9.txt")
x, y = a[:, :-1], a[:, -1]  # 最后一列是因变量
md = LogisticRegression(solver="lbfgs").fit(x, y)
print(md.intercept_,md.coef_)
print(md.predict(x))   #检验预测模型
print(md.predict([[-49.2,-17.2,0.3],[40.6,26.4,1.8]]))  #求预测值
