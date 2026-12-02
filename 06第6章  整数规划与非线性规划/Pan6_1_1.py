#程序文件Pan6_1_1.py
import numpy as np
import pandas as pd
x0=np.array([150, 85, 150, 145, 130, 0])
y0=np.array([140, 85, 155, 50, 150, 0])
q=np.array([243, 236, 220.5, 159, 230, 52])
positions = x0 + 1j * y0
directions = np.exp(1j * np.deg2rad(q))
separation = positions[:, None] - positions
distance = np.abs(separation)
distance[distance == 0] = np.inf
a0 = np.rad2deg(np.arcsin(8 / distance))

# 每一行对应一架飞机。对角线无其他飞机，角度记为 0。
rows, cols = np.where(~np.eye(len(positions), dtype=bool))
b0 = np.zeros_like(distance)
b0[rows, cols] = np.angle(
    (directions[cols] - directions[rows]) / separation[rows, cols], deg=True
)
with pd.ExcelWriter("Pan6_1.xlsx") as writer:
    pd.DataFrame(a0).to_excel(writer, sheet_name="sheet1", index=False)
    pd.DataFrame(b0).to_excel(writer, sheet_name="sheet2", index=False)

