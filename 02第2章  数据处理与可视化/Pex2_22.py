#程序文件Pex2_22.py
import numpy as np

# 原始二进制文件没有类型信息；读写双方约定使用小端 32 位整数。
dtype = "<i4"
filename = "Pdata2_22.bin"
a = np.arange(6, dtype=dtype).reshape(2, 3)
a.tofile(filename)
b = np.fromfile(filename, dtype=dtype).reshape(a.shape)
print(b)
