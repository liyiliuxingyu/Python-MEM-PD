#程序文件Pex20_7.py
from display_support import show_image
from PIL import Image
a=Image.new("RGB",(640,480),(50, 50, 100))  #创建新图像 
a.save("figure20_7.jpg")  #保存图像
show_image(a)  #显示图像
