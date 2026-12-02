#程序文件Pex1_3.py
number = int(input("请输入整数："))
ascending = range(1, number + 1)
for title, numbers in (
    ("从小到大排列输出数字：", ascending),
    ("从大到小排列输出数字：", reversed(ascending)),
):
    print(title)
    total = 0
    for index, value in enumerate(numbers, start=1):
        print(value, end="=" if index == number else "+")
        total += value
    print(total)
