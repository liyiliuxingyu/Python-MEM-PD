#程序文件Pex20_19.py
from display_support import show_image
from PIL import Image
import qrcode
qr=qrcode.QRCode(
    version=2, 
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,  
    border=1
)
qr.add_data("https://www.python.org/") 
qr.make(fit=True) 
img=qr.make_image().convert("RGBA")
icon = Image.open("logo.jpg")
width = min(icon.width, img.width // 4)
height = min(icon.height, img.height // 4)
icon = icon.resize((width, height))
position = ((img.width - width) // 2, (img.height - height) // 2)
img.paste(icon, position)  # 将图标粘贴到二维码的中心位置
show_image(img); img.save("figure20_19.png")
    


