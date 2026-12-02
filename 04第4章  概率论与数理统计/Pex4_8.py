#程序文件Pex4_8.py
from pathlib import Path

from matplotlib import rc_file
import numpy as np
import matplotlib.pyplot as plt

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
a=np.loadtxt("Pdata4_6_2.txt")
h, w = a.reshape(-1, 2).T  # 每一对数据是身高和体重
plt.rc('font',size=16)
plt.subplot(121); plt.xlabel("身高"); plt.hist(h,10) #只画直方图不返回频数表
plt.subplot(122); ps=plt.hist(w,6)  #画图并返回频数表ps
plt.xlabel("体重"); print("体重的频数表为：", ps)
plt.savefig("figure4_8.png", dpi=500); plt.show()
