#程序文件game.py
import numpy.random as nr

deck = [1, 2, 3, 4, 5, 6] * 4
nr.shuffle(deck)
first = second = 0
while first < 31 and second < 31 and deck:
    first += deck.pop()
    second += deck.pop()
    if first == 31 or second > 31:
        print("The first person win!")
        break
    if second == 31 or first > 31:
        print("The second person win!")
        break
else:
    print("The second person win!")  #每轮两人各抽一张，抽牌数必为偶数
