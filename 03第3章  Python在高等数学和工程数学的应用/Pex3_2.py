#程序文件Pex3_2.py
from sympy import apart, simplify, symbols, together

x1, x2, x3, x4 = symbols('m1:5')
x = symbols('x')
expr = x1 / x2 + x3 / x4
print(expr)
print(together(expr))

rational = (2*x**2 + 3*x + 4) / (x + 1)
print(rational)
print(simplify(rational))  # 化简没有效果
print(apart(rational))
