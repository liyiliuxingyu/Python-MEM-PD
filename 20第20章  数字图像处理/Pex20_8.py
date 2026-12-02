#程序文件Pex20_8.py
from PIL import Image
from display_support import pyplot, show_plot

plt = pyplot()
a=Image.open('flower.jpg')  #读入图像
b=a.resize((128,128))  #改变图像尺寸
c=b.convert('CMYK')  #转换为CMYK模式
plt.subplot(121); plt.imshow(b)
plt.subplot(122); plt.imshow(c); show_plot(plt)

