#程序文件Pex1_2.py
from ast import literal_eval

a, b = literal_eval(input("请输入a,b两个数："))
print("最大数为：", max(a, b))
