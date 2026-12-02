#程序文件Pex2_34.py
import pandas as pd

a = pd.read_excel("Pdata2_33.xlsx", usecols=range(1, 4))
c = a.set_axis(["用户A", "用户B", "用户C"], axis="columns")
c.index = range(1, len(c) + 1)
with pd.ExcelWriter("Pdata2_34.xlsx") as writer:
    for sheet in ("sheet1", "sheet2"):
        c.to_excel(writer, sheet_name=sheet)
