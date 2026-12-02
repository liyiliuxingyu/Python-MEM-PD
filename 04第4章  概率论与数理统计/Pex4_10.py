#程序文件Pex4_10.py
import numpy as np
import matplotlib.pyplot as plt
a=np.loadtxt("Pdata4_6_2.txt")
hw = a.reshape(-1, 2)  # 相邻两列为一组身高、体重
plt.rc('font',size=16)
plt.rc('font',family='SimHei')
plt.boxplot(hw,tick_labels=['身高','体重'])
plt.savefig("figure4_10.png",dpi=500); plt.show()
