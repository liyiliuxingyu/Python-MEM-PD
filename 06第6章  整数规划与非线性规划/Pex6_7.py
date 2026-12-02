# 程序文件 Pex6_7.py
import cvxpy as cp
import numpy as np

c1 = np.array([1, 1, 3, 4, 2])
c2 = np.array([-8, -2, -3, -1, -2])
a = np.array([
    [1, 1, 1, 1, 1],
    [1, 2, 2, 1, 6],
    [2, 1, 6, 0, 0],
    [0, 0, 1, 1, 5],
])
b = np.array([400, 800, 200, 200])

x = cp.Variable(5, integer=True)
obj = cp.Minimize(c1 @ (x**2) + c2 @ x)
prob = cp.Problem(obj, [0 <= x, x <= 99, a @ x <= b])
prob.solve(solver=cp.SCIP)
if prob.status != cp.OPTIMAL:
    raise RuntimeError(f"SCIP 未能确认最优解，求解状态为 {prob.status}")
print("最优值为：", prob.value)
print("最优解为：", x.value)
