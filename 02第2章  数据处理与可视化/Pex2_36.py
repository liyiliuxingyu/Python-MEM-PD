#程序文件Pex2_36.py
from pathlib import Path

from matplotlib import rc_file
import numpy as np, pandas as pd
from matplotlib.pyplot import *

rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
a=pd.read_excel("Pdata2_33.xlsx",usecols=range(1,4))  #提取第2列到第4列的数据
c = a.sum(axis="index")  #求每一列的和
ind=np.array([1,2,3]); width=0.2
rc('font',size=16); bar(ind,c,width); ylabel("消费数据")
xticks(ind,['用户A','用户B','用户C'],rotation=20)  #旋转20度
savefig('figure2_36.png',dpi=500)   #保存图片为文件figure2_36.png，像素为500
show()
