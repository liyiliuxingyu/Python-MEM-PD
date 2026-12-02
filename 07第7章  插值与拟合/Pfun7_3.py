#程序文件名Pfun7_3.py
def diff_quo(xi, fi):
    """递归计算节点 xi、函数值 fi 的最高阶差商。"""
    if len(xi) != len(fi) or not len(xi):
        raise ValueError("需提供等长、非空的节点与函数值")
    if len(xi) == 1:
        return fi[0]
    return (diff_quo(xi[1:], fi[1:]) - diff_quo(xi[:-1], fi[:-1])) / (xi[-1] - xi[0])
