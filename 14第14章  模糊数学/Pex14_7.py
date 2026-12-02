#程序文件Pex14_7.py
import numpy as np
a=np.array([[0.4,0.3,0.5,0.3],[0.3,0.3,0.4,0.4],[0.2,0.3,0.3,0.3]])
b=np.array([0.2,0.3,0.4,0.3])
N = [1 - np.linalg.norm(row - b) / 2 for row in a]
print("贴近度分别为：",N)
           
