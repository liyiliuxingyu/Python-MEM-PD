#程序文件Pex2_23.py
import numpy as np
a=np.arange(6).reshape(2,3)
np.save("Pdata2_23_1.npy",a)
b=np.load("Pdata2_23_1.npy")

c=np.arange(6,12).reshape(2,3)
d=np.sin(c)
np.savez("Pdata2_23_2.npz",c,d)
with np.load("Pdata2_23_2.npz") as archive:
    f1 = archive["arr_0"]  # 提取第一个数组
    f2 = archive["arr_1"]  # 提取第二个数组

