#程序文件名Pex7_5.py
import matplotlib.pyplot as plt
import numpy as np
from numpy.linalg import norm
from scipy.interpolate import RectBivariateSpline

z=np.loadtxt("Pdata7_5.txt")  #加载高程数据
x=np.arange(0,1500,100)
y=np.arange(1200,-100,-100)
# 高程表从北向南排列；样条函数要求两个坐标轴都递增。
f = RectBivariateSpline(y[::-1], x, z[::-1], kx=3, ky=3)
xn=np.linspace(0,1400,141)
yn=np.linspace(0,1200,121)
zn = f(yn, xn)

def triangle_area(a, b, c):
    """用海伦公式，由三条边长求三角形面积。"""
    half = (a + b + c) / 2
    return np.sqrt(half * (half - a) * (half - b) * (half - c))


s = 0
for i in range(len(xn) - 1):
    for j in range(len(yn) - 1):
        p1=np.array([xn[i],yn[j],zn[j,i]])
        p2=np.array([xn[i+1],yn[j],zn[j,i+1]])
        p3=np.array([xn[i+1],yn[j+1],zn[j+1,i+1]])
        p4=np.array([xn[i],yn[j+1],zn[j+1,i]])
        p12=norm(p1-p2); p23=norm(p3-p2); p13=norm(p3-p1);
        p14=norm(p4-p1); p34=norm(p4-p3);
        s += triangle_area(p12, p23, p13) + triangle_area(p13, p14, p34)   
print("区域的面积为：", s)

plt.rc('font',size=16)
plt.subplot(121); contr=plt.contour(xn,yn,zn); plt.clabel(contr)
plt.xlabel('$x$'); plt.ylabel('$y$',rotation=90)
ax=plt.subplot(122,projection='3d'); 
X,Y=np.meshgrid(xn,yn)
ax.plot_surface(X, Y, zn,cmap='viridis')
ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_zlabel('$z$')
plt.savefig('figure7_5.png',dpi=500); plt.show()
