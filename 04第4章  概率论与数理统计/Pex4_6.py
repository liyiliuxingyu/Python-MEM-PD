#程序文件Pex4_6.py
from numpy import mean, median, ptp, var, std, cov, corrcoef
import pandas as pd
df = pd.read_excel("Pdata4_6_1.xlsx",header=None)
# 相邻两列依次是一组身高、体重。
hw = df.to_numpy().reshape(-1, 2)
h = hw[:, 0]
print([mean(h),median(h),ptp(h),var(h),std(h)])  #计算均值,中位数,极差,方差,标准差
print("协方差为：{}\n相关系数为：{}".format(cov(hw.T)[0,1],corrcoef(hw.T)[0,1]))
