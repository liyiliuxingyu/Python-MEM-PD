#程序文件Pex18_1_2.py
import numpy as np
y=np.array([423,358,434,445,527,429,426,502,480,384,427,446])
for window in (3, 5):
    weights = np.ones(window) / window
    forecast = np.convolve(y, weights, mode='valid')
    error = np.sqrt(((y[window:] - forecast[:-1]) ** 2).mean())
    print(f'N={window}时,预测值：', forecast, '，预测的标准误差：', error)
