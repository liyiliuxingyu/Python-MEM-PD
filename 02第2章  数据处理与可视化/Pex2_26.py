#程序文件Pex2_26.py
from pathlib import Path

path = Path("Pdata2_26.txt")
with path.open("w", encoding="utf-8") as file:
    file.writelines(["Hello", " ", "World!"])
    file.write("\n")
    file.writelines(["Hello", "World!"])
print(path.read_text(encoding="utf-8"))
