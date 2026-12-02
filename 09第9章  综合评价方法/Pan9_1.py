#程序文件Pan9_1.py
from scipy.sparse.linalg import eigs
from numpy import array, hstack
a=array([[1,1/2,5,5,3],[2,1,7,7,5],[1/5,1/7,1,1/2,1/3],
        [1/5,1/7,2,1,1/2],[1/3,1/5,3,2,1]])
L,V=eigs(a,1);
CR=(L-5)/4/1.12  #计算矩阵A的一致性比率
W=V/sum(V); print("最大特征值为：",L)
print("最大特征值对应的特征向量W=\n",W)
print("CR=",CR)
B1 = array([[1,1/3,1/2],[3,1,1/2],[2,2,1]])
B2 = array([[1,3,2],[1/3,1,2],[1/2,1/2,1]])
B3 = array([[1,4,3],[1/4,1,2],[1/3,1/2,1]])
B4 = B2  # 第四个准则采用与第二个相同的判断矩阵。
B5 = array([[1,2,3],[1/2,1,1/2],[1/3,2,1]])

weights = []
for criterion, matrix in enumerate((B1, B2, B3, B4, B5), start=1):
    _, vector = eigs(matrix, 1)
    weight = vector / vector.sum(axis=0)
    weights.append(weight)
    print(f"P{criterion}=", weight)

K = hstack(weights) @ W  # 将各准则的局部权重汇总
print("K=", K)
