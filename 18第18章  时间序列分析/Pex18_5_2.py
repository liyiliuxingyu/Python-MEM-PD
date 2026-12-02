#程序文件Pex18_5_2.py
from pathlib import Path

from matplotlib import rc_file
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)

plt.rc('axes',unicode_minus=False)
plt.rc('font',size=16)
d=pd.read_csv('sunspots.csv'); dd=d['counts']
years=d['year'].values.astype(int)
plt.plot(years,dd.values,'-*'); plt.figure()
ax1=plt.subplot(121); plot_acf(dd,ax=ax1,title='自相关')
ax2=plt.subplot(122); plot_pacf(dd,ax=ax2,title='偏自相关')

for i in range(1,6):
    for j in range(1,6):
        md = ARIMA(dd, order=(i, 0, j)).fit(method_kwargs={"maxiter": 500})
        print([i, j, float(md.aic), float(md.bic)])
zmd = ARIMA(dd, order=(4, 0, 2)).fit(method_kwargs={"maxiter": 500})
print(zmd.summary())  #显示模型的所有信息

residuals = pd.DataFrame(zmd.resid)
fig, ax = plt.subplots(1,2)
residuals.plot(title="残差", ax=ax[0])
residuals.plot(kind='kde', title='密度', ax=ax[1])
plt.legend(''); plt.ylabel('') 

dhat=zmd.predict(); plt.figure()
plt.plot(years[-20:],dd.values[-20:],'o-k')
plt.plot(years[-20:],dhat.values[-20:],'P--')
plt.legend(('原始观测值','预测值'))
dnext = zmd.forecast(steps=1)
print(dnext)  #显示下一期的预测值
plt.show()


