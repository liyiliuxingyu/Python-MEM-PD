#程序文件Pex16_9_2.py
import numpy as np
a=2; b=3; lamda=10; M1=0
n = 10_000
for u in range(1, 2 * lamda):
    d=np.random.poisson(lamda,n)  #产生n个服从Poiss分布的需求量数据
    M2 = np.mean(b * np.minimum(u, d) - a * u)  # 销售收入减去全部进货成本
    if M2 <= M1:
        print('最佳购进量:', u - 1)
        break
    M1 = M2


