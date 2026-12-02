#程序文件Pex1_9.py
from ast import literal_eval


def p(x, n):
    if n == 1:
        return x
    return x * (1 - p(x, n - 1))


x, n = literal_eval(input("请输入x和n的值："))
print("p(%d,%d)=%d" % (x, n, p(x, n)))
