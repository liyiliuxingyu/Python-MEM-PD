#程序文件Pex10_5.py
from math import inf
from mydijkstra import Dijkstra_all_minpath as _all_minpath


def Dijkstra_all_minpath(matr, start):
    return _all_minpath(matr, start)

a=[[0,1,2,inf,7,inf,4,8],[1,0,2,3,inf,inf,inf,7],
  [2,2,0,1,5,inf,inf,inf],[inf,3,1,0,3,6,inf,inf],
  [7,inf,5,3,0,4,3,inf],[inf,inf,inf,6,4,0,6,4],
  [4,inf,inf,inf,3,6,0,2],[8,7,inf,inf,inf,4,2,0]]
d=Dijkstra_all_minpath(a,3)
print("v3到所有顶点的最短距离为：",d)
