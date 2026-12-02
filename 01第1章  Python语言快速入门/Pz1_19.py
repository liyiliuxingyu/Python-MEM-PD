#程序文件Pz1_19.py
def show_data(label, data):
    print(label, end='')
    for index, value in enumerate(data[:2]):
        print(f"data[{index}]={value:2d}", end='\t')


def change(data):
    data[0], data[1] = data[1], data[0]
    show_data("函数内交换位置后：", data)


data = [16, 25]
show_data("原始数据为：", data)
print("\n-------------------------------------------------------")
change(data)
print("\n-------------------------------------------------------")
show_data("排序后数据为：", data)
