#程序文件Pex2_32.py
import pandas as pd

a = pd.read_csv(
    "Pdata2_32.txt", encoding="gbk", skiprows=2, skipfooter=2,
    comment="#", thousands="&", engine="python",
)
date_columns = ["year", "month", "day"]
birthday = pd.to_datetime(a[date_columns])
a = a.drop(columns=date_columns)
a.insert(0, "birthday", birthday)
print(a)
