#程序文件Pex4_21.py
import numpy as np
import scipy.stats as ss
a=np.loadtxt("Pdata4_6_2.txt")
w = a[:, 1::2].ravel()
mu=w.mean(); s=w.std(ddof=1)  #计算样本均值和标准差
print("均值和标准差分别为：", (mu, s))
# 以拟合的正态分布计算 KS 统计量；这里的 P 值没有校正用同一样本估参的影响。
normal_cdf = ss.norm(loc=mu, scale=s).cdf
statVal, pVal = ss.ks_1samp(w, normal_cdf)
print("统计量和P值分别为：", [statVal, pVal])
