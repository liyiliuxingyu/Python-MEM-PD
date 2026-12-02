#程序文件Pex17_2.py
import numpy as np
from numpy.random import randint, rand, shuffle
from matplotlib.pyplot import plot, show, rc
a=np.loadtxt("Pdata17_2.txt")
xy,d=a[:,:2],a[:,2:]; N=len(xy)
w=50; g=10  #w为种群的个数，g为进化的代数
J = []
for _ in range(w):
    c=np.arange(1,N-1); shuffle(c)
    c1 = np.r_[0, c, N - 1]
    improved = True
    while improved:
        improved = False
        for m in range(1, N - 3):
            for n in range(m + 1, N - 2):
                if d[c1[m],c1[n]]+d[c1[m+1],c1[n+1]]<\
                   d[c1[m],c1[m+1]]+d[c1[n],c1[n+1]]:
                    c1[m+1:n+1] = c1[n:m:-1]
                    improved = True
    c1[c1]=np.arange(N); J.append(c1)
J=np.array(J)/(N-1)
for _ in range(g):
    A=J.copy()
    c1=np.arange(w); shuffle(c1) #交叉操作的染色体配对组
    c2=randint(2, N - 2, w)  #交叉点的数据
    for i in range(0, w, 2):
        left, right = c1[i:i + 2]
        tail = slice(c2[i], N - 1)
        A[[left, right], tail] = A[[right, left], tail]  #同时交换两个亲本的尾段
    selected = rand(w) < 0.1
    B = A[:w][selected]  #从前 w 个染色体中选取样本
    G=np.r_[J,A,B]
    ind=np.argsort(G,axis=1)  #把染色体翻译成0,1，…，101
    L = np.zeros(len(ind))
    for i in range(N - 1):
        L += d[ind[:, i], ind[:, i + 1]]  #逐段累加各条路径的长度
    ind2=np.argsort(L)
    J=G[ind2,:]
path=ind[ind2[0],:]; zL=L[ind2[0]]
xx=xy[path,0]; yy=xy[path,1]; rc('font',size=16)
plot(xx,yy,'-*'); show()  #画巡航路径
print("所求的巡航路径长度为：",zL)


