#程序文件Pex3_8.py
from sympy import factor, oo, summation, symbols
k,n=symbols('k  n')
sum_squares = summation(k**2, (k, 1, n))
print(sum_squares)
print(factor(sum_squares))  #把计算结果因式分解
print(summation(1/k**2,(k,1,oo)))  #这里是两个小o表示正无穷
