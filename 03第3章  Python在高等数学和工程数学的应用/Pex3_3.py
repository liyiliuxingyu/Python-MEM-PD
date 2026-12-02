#程序文件Pex3_3.py
from sympy.plotting import plot
from sympy import pi
from sympy.abc import x
from sympy.functions import sin,cos
plot((2*sin(x),(x,-6,6)),(cos(x+pi/4),(x,-5,5)))
