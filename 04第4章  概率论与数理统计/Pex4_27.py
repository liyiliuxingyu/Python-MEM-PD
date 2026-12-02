#程序文件Pex4_27.py
from math import nan
from pandas import Series

data = Series([10.0, None, 20, nan, 30])
missing = data.isna()
print(missing)
print("是否存在缺失值：", missing.any())
