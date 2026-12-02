#程序文件Pex16_10
from numpy.random import exponential, uniform, seed
from numpy import array, mean
seed(4)  #进行一致性比较,每次运行结果一样
def oneday():
    W=[0]  #第一个顾客的等待时间
    c = exponential(10)  # 第一个顾客到达
    g = c + uniform(4, 15)  # 第一个顾客离开
    while g<480:
        c += exponential(10)  # 下一个到达时刻
        w=max(0,g-c)  #下一个等待时间
        g=max(g,c)+uniform(4,15)  #下一个离开时刻
        W.append(w)  #把等待时间保存到列表中
    return len(W), mean(W)
W1=oneday(); print("服务人数和平均等待时间分别为：",W1)
d=1000  #模拟的天数
daily_results = array([oneday() for _ in range(d)])
N, T = daily_results.T
print("平均服务人数为：",round(N.mean()))
print("平均等待时间为：",T.mean())
