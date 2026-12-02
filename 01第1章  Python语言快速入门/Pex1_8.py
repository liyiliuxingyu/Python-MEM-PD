#程序文件Pex1_8.py
def fac(n):
    if n <= 1:
        return 1
    return n * fac(n - 1)


n = int(input("请输入n的值："))
print(f"{n}!={fac(n):5d}")
