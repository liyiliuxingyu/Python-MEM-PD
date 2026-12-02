#程序文件Pex4_4.py
from scipy.stats import binom
n, p=20, 0.8
# 顺序为均值、方差、偏度、峰度。
moments = binom.stats(n, p, moments="mvsk")
print("所求的数字特征为：", moments)
