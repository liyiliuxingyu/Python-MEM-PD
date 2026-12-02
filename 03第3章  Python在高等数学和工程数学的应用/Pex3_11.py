#程序文件Pex3_11.py
from sympy import roots, solve, symbols
x,y=symbols('x  y')
print(solve(x**3-1,x))
polynomial = (x - 2)**2 * (x - 1)**3
print(solve(polynomial, x))
print(roots(polynomial, x))  #roots可以得到根的重数信息
