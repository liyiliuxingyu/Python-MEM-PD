#程序文件Pex2_25.py
from pathlib import Path

text = Path("Pdata2_25.txt").read_text()
print(text)
print("元音的个数为：", sum(char in "aeiouAEIOU" for char in text))
