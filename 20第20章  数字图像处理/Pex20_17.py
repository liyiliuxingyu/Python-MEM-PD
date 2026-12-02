# 程序文件 Pex20_17.py
from PIL import Image

base = Image.open("flower.jpg").convert("RGBA")
watermark = Image.open("logo.jpg").convert("RGBA").resize((100, 100))
position = (base.width - watermark.width, base.height - watermark.height)
base.paste(watermark, position, mask=watermark)
base.show()
base.save("figure20_17.png")
