#程序文件Pex20_9.py
from PIL import Image
from display_support import pyplot, show_plot

plt = pyplot()
a=Image.open('flower.jpg')  #读入图像
ra,ga,ba=a.split()  #图像分割成R、G、B三个通道
c=Image.merge('RGB',(ra,ga,ba)) #三个通道合成一张彩色图像
_, axes = plt.subplots(2, 2)
for ax, image in zip(axes.flat, (ra, ga, ba, c)):
    ax.imshow(image)
show_plot(plt)
