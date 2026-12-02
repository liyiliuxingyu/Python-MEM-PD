#程序文件Pex2_28.py
from pathlib import Path

current = Path.cwd()
root = Path(current.anchor)  # 当前盘符、网络共享或 Unix 文件系统的根目录
print([entry.name for entry in root.iterdir()])
print("-------------------------------------")
print([entry.name for entry in current.iterdir()])
