#程序文件Pex4_26.py
import pandas as pd

a = pd.read_excel("Pdata4_26_1.xlsx")
print("是否存在重复观测：", a.duplicated().any())
a = a.drop_duplicates()
a.to_excel("Pdata4_26_2.xlsx")
