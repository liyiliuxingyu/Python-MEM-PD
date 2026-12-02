# 程序文件 Pex20_2.py
from itertools import count
from pathlib import Path

import cv2

output = Path("source")
output.mkdir(exist_ok=True)
video = cv2.VideoCapture("test.avi")
try:
    for index in count():
        ok, frame = video.read()
        if not ok:
            break
        cv2.imshow("Frame", frame)
        cv2.waitKey(2)
        cv2.imwrite(str(output / f"{index}.jpg"), frame)
finally:
    video.release()
