#程序文件Pex17_5.py
from pathlib import Path

from matplotlib import rc_file
from sklearn.neural_network import MLPRegressor
from numpy import array, loadtxt
import matplotlib.pyplot as plt

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
plt.rc('font', size=15)
a = loadtxt("Pdata17_5.txt")
x0 = a[:, :3]
x = array([[73.39, 3.9635, 0.988], [75.55, 4.0975, 1.0268]])
years = range(1990, 1990 + len(a))
fig, axes = plt.subplots(1, 2)

def fit_and_plot(ax, y, label, location='best'):
    model = MLPRegressor(solver='lbfgs', alpha=1e-5, hidden_layer_sizes=10)
    model.fit(x0, y)
    print(model.score(x0, y))
    print(f"{label}的预测值为：", model.predict(x))
    ax.plot(years, y, 'o', label="原始数据")
    ax.plot(years, model.predict(x0), '-*', label=f"网络输出{label}")
    ax.set_xticks(years)
    ax.tick_params(axis='x', labelrotation=55)
    ax.legend(loc=location)


fit_and_plot(axes[0], a[:, 3], "客运量")
print("----------------")
fit_and_plot(axes[1], a[:, 4], "货运量", location='upper left')
plt.show()
