#程序文件Pex20_14.py
from PIL import Image,ImageFilter
from display_support import pyplot, show_plot

plt = pyplot()
a=Image.open('flower.jpg')  #读入图像
b=a.filter(ImageFilter.CONTOUR)  #使用轮廓滤镜
plt.subplot(121); plt.imshow(a)
plt.subplot(122); plt.imshow(b); show_plot(plt)
