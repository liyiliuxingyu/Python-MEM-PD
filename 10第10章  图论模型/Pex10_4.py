#程序文件Pex10_4.py
import numpy as np
import networkx as nx
a=np.loadtxt("Pdata10_2.txt")
G=nx.Graph(a)     #利用邻接矩阵构造赋权无向图
print("图的顶点集为：", G.nodes(),"\n边集为：", G.edges())
print("邻接表为：", list(G.adjacency()))  #显示图的邻接表
print("列表字典为：", nx.to_dict_of_lists(G)) 
B=nx.to_numpy_array(G)  # 无向图的稠密邻接数组
C=nx.to_scipy_sparse_array(G)  # 无向图的稀疏邻接数组
