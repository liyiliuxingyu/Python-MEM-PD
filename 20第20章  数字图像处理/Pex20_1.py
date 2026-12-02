# 程序文件 Pex20_1.py
import cv2

from display_support import opencv_gui, read_image, write_image

gui = opencv_gui()
img = read_image("Lena.bmp")
write_image("Lena.jpg", img)
if gui:
    try:
        cv2.imshow("image", img)
        cv2.waitKey(0)  # 按键关闭图像窗口
    finally:
        cv2.destroyAllWindows()
