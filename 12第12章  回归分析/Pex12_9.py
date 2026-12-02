#程序文件 Pex12_9.py
import numpy as np
import statsmodels.api as sm
a=np.loadtxt("Pdata12_9.txt")
x, y = a[:, :-1], a[:, -1]  # 最后一列是因变量
md = sm.Logit(y, x).fit(method="bfgs")  # 使用 BFGS 拟合
print(md.params,'\n----------\n'); print(md.summary2())
print(md.predict([[-49.2,-17.2,0.3],[40.6,26.4,1.8]]))  #求预测值
