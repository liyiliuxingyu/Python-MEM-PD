#程序文件Pex18_2.py
import numpy as np
import pandas as pd
y=np.array([4.81,4.8,4.73,4.7,4.7,4.73,4.75,4.75,5.43,5.78,5.85])
def ExpMove(y,a):
    M = np.zeros(len(y))
    M[0] = (y[0] + y[1]) / 2
    for i in range(1, len(y)):
        M[i]=a*y[i-1]+(1-a)*M[i-1]
    return M
forecasts = [ExpMove(y, alpha) for alpha in (0.2, 0.5, 0.8)]
errors = [np.sqrt(((y - forecast) ** 2).mean()) for forecast in forecasts]
pd.DataFrame(np.column_stack(forecasts)).to_excel("Pdata18_2.xlsx")
print("预测的标准误差分别为：", *errors)
yh = 0.8 * y[-1] + 0.2 * forecasts[-1][-1]
print("下一期的预测值为：",yh)
