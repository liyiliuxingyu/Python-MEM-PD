# 程序文件 Pex4_21.py
import numpy as np
from scipy import stats

w = np.loadtxt("Pdata4_6_2.txt")[:, 1::2].ravel()
mu = w.mean()
s = w.std(ddof=1)
print("均值和标准差分别为：", (mu, s))

# 用同一样本估计了均值和标准差，常规 KS 检验的 P 值未经估参校正。
normal_cdf = stats.norm(loc=mu, scale=s).cdf
statVal, pVal = stats.ks_1samp(w, normal_cdf, method="exact")
print("KS 统计量和名义 P 值分别为：", (statVal, pVal))
