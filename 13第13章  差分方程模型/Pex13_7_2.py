#程序文件Pex13_7_2.py
import sympy as sp
a0,b0, c0=sp.symbols('a0 b0 c0')
n=sp.symbols('n',positive=True)
A=sp.Matrix([[1,1/4,0],[0,1/2,0],[0,1/4,1]])
if A.is_diagonalizable():
    P, D = A.diagonalize()
    print("A的对角化矩阵为：\n", (P, D))
    x = P * D**n * P.inv() * sp.Matrix([a0, b0, c0])
    print(sp.simplify(x))
else:
    print("A不能对角化")
