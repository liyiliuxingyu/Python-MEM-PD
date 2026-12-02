#程序文件Pex3_9.py
from matplotlib.pyplot import rc
from sympy import plot, sin, symbols

rc('font', size=16)
rc('text', usetex=True)
x = symbols('x')
y = sin(x)
series = [y.series(x, 0, order) for order in (3, 5, 7)]
for expansion in series:
    print(expansion)
plot(y, *(expansion.removeO() for expansion in series),
     (x, 0, 2), xlabel='$x$', ylabel='$y$')
