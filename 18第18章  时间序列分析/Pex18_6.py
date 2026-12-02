#程序文件Pex18_6.py
from pathlib import Path

from matplotlib import rc_file
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)

plt.rc('axes',unicode_minus=False)
plt.rc('font',size=16)
df=pd.read_csv('austa.csv')
plt.subplot(121); plt.plot(df.value.diff())
plt.title('一次差分')
ax2=plt.subplot(122)
plot_acf(df.value.diff().dropna(), ax=ax2,title='自相关')

md = ARIMA(df.value, order=(2, 1, 0), trend='t')  #原序列的线性趋势对应一阶差分中的常数
mdf = md.fit(method_kwargs={"maxiter": 500})
print(mdf.summary())

residuals = pd.DataFrame(mdf.resid.iloc[1:])  #从有前期观测值的第二期开始
fig, ax = plt.subplots(1,2)
residuals.plot(title="残差", ax=ax[0])
residuals.plot(kind='kde', title='密度', ax=ax[1])
plt.legend(''); plt.ylabel('')          

fig, ax = plt.subplots()
df.value.iloc[1:].plot(ax=ax, label='value')
mdf.predict(start=1).plot(ax=ax, label='forecast')
ax.legend()
plt.show()

