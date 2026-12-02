#程序文件Pex2_28.py
import os
from pathlib import Path

# Windows 例题查看 C 盘，其他系统查看文件系统根目录。
root = Path("C:/") if os.name == "nt" else Path("/")
print(os.listdir(root))
print("-------------------------------------")
print(os.listdir("."))
