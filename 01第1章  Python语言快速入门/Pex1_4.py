#程序文件Pex1_4.py
from math import radians

angle = float(input("请输入角度："))
x = radians(angle)
term = total = x
n = 0
while abs(term) >= 1e-6:
    term *= -x * x / (2 * n + 3) / (2 * n + 2)
    n += 1
    total += term
print(f"x={angle},sin(x)={total}")
