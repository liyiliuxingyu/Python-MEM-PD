#程序文件Pex20_13.py
from display_support import show_image
from PIL import Image, ImageDraw
from example_font import example_font
a=Image.open('flower.jpg')  #读入图像
b=ImageDraw.Draw(a) #实例化Draw类
myfont = example_font(48)
b.text((20,20),"美丽的花",font=myfont,fill=(255,0,0))
show_image(a); a.save("figure20_13.png")
