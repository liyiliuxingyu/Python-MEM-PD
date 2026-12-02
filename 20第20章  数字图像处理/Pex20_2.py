# 程序文件 Pex20_2.py
from itertools import count
from pathlib import Path

import cv2

from display_support import opencv_gui, write_image

gui = opencv_gui()
output = Path("source")
output.mkdir(exist_ok=True)
video = cv2.VideoCapture("test.avi")
try:
    if not video.isOpened():
        raise OSError("无法打开 test.avi")
    for index in count():
        ok, frame = video.read()
        if not ok:
            break
        if gui:
            cv2.imshow("Frame", frame)
            cv2.waitKey(2)
        write_image(output / f"{index}.jpg", frame)
finally:
    video.release()
    if gui:
        cv2.destroyAllWindows()
