#程序文件Pex2_14.py
import numpy as np
a=np.arange(10,15); b=np.arange(5,10)
c=a+b; d=a*b  #对应元素相加和相乘
e1, e2 = np.modf(a / b)  # 商的小数部分和整数部分
