#程序文件Pan6_1_2.py
import numpy as np
import pandas as pd
from scipy.optimize import minimize

sheets = pd.read_excel("Pan6_1.xlsx", sheet_name=[0, 1])
a0 = sheets[0].to_numpy()
b0 = sheets[1].to_numpy()
n = len(a0)
i, j = np.triu_indices(n, k=1)  # 每一对飞机只取一次

def objective(x):
    return np.abs(x).sum()

def separation_margin(x):
    return np.abs(b0[i, j] + (x[i] + x[j]) / 2) - a0[i, j]

res = minimize(
    objective, np.ones(n), bounds=[(-30, 30)] * n,
    constraints={"type": "ineq", "fun": separation_margin},
)
print(res)
