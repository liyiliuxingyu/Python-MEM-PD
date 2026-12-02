from math import inf
from mydijkstra import Dijkstra_all_minpath

a=[[0,50,inf,40,25,10],[50,0,15,20,inf,25],
   [inf,15,0,10,20,inf],[40,20,10,0,10,25],
   [25,inf,20,10,0,55],[10,25,inf,25,55,0]]

d=Dijkstra_all_minpath(a,0)
print("计算结果为：\n")
print(d)
