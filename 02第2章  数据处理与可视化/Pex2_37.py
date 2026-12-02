#程序文件Pex2_37.py
import matplotlib.pyplot as plt
import numpy as np

# 可直接粘贴以空格或制表符分隔的数据。
text = "27.0  26.8  26.5  26.3  26.1  25.7  25.3  24.8"
y = np.array(text.split(), dtype=float)
x = np.arange(len(y))
plt.scatter(x, y)
plt.savefig("figure2_23.png", dpi=500)
plt.show()
