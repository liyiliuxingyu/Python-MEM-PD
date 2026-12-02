# 程序文件 Pex20_3.py
import cv2
from display_support import pyplot, read_image, show_plot

plt = pyplot()

bgr = read_image("peppers.png")
panels = [
    ("BGR", bgr),
    ("RGB", cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)),
    ("GRAY", cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)),
    ("HSV", cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)),
    ("YcrCb", cv2.cvtColor(bgr, cv2.COLOR_BGR2YCrCb)),
    ("HLS", cv2.cvtColor(bgr, cv2.COLOR_BGR2HLS)),
    ("XYZ", cv2.cvtColor(bgr, cv2.COLOR_BGR2XYZ)),
    ("LAB", cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)),
    ("YUV", cv2.cvtColor(bgr, cv2.COLOR_BGR2YUV)),
]
_, axes = plt.subplots(3, 3)
for ax, (title, image) in zip(axes.flat, panels):
    ax.imshow(image)
    ax.set_title(title)
    ax.set_axis_off()

show_plot(plt)
