#程序文件Pex4_7.py
import pandas as pd
df = pd.read_excel("Pdata4_6_1.xlsx",header=None)
pairs = df.to_numpy().reshape(-1, 2)  # 相邻两列为一组身高、体重
df2 = pd.DataFrame(pairs, columns=["身高", "体重"])
print("求得的描述统计量如下：\n",df2.describe())
print("偏度为：\n",df2.skew())
print("峰度为：\n",df2.kurt())
print("分位数为：\n",df2.quantile(0.9))
