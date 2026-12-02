#程序文件Pex13_6.py
from pathlib import Path

from matplotlib import rc_file
import numpy as np
from matplotlib.pyplot import rc, plot, show, legend

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
rc('font',size=16)
a=np.loadtxt("Pdata13_6.txt"); 
years = np.arange(len(a))
plot(years, a, '*'); show()
b=np.c_[a[:-1],-a[:-1]**2]
c=np.diff(a); x=np.linalg.pinv(b).dot(c)
r=x[0]; N=x[0]/x[1]
print("r,s,N的拟合值分别为：",r,'\t',x[1],'\t',N)
Tx = np.zeros(len(a))
Tx[0] = 9.6
for i in range(1, len(Tx)):
    previous = Tx[i - 1]
    Tx[i] = previous + r * previous * (1 - previous / N)
plot(years, a, '*')
plot(years, Tx, 'o-')
legend(("原始数据点","拟合值"), loc='best'); show()
delta=np.abs((Tx-a)/a);
print("所有已知点的预测值的相对误差",delta)
print("最大相对误差:",delta.max())

