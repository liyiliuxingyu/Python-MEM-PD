#程序文件Pex18_5_1.py
from pathlib import Path

from matplotlib import rc_file
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
plt.rc('font',size=16)
d = pd.read_csv('sunspots.csv')
counts = d['counts']
md = ARIMA(counts, order=(9, 0, 1)).fit(method_kwargs={"maxiter": 500})
years = d['year'].astype(int).to_numpy()
dhat=md.predict()
plt.plot(years[-20:],counts.iloc[-20:],'o-k')
plt.plot(years[-20:],dhat.values[-20:],'P--')
plt.legend(('原始观测值','预测值')); plt.show()
dnext = md.forecast(steps=1)
print(dnext)  #显示下一期的预测值






