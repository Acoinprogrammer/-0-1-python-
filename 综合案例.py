# 猜数字小游戏:
# 开始随机生成一个1~100的整数.需要不断在控制台输入数值代表所猜的数
# 如果没猜对就输出:你猜错了。你输入的这个数比目标数要小/大.
# 如果和随机生成的数相等,那么输出:恭喜你猜对了！这个数字是:N.其中N为开局随机生成的数
# 样例:
# (开局生成98)
# 请猜一下当前的数值:75
# 你猜错了。你输入的这个数比目标数要小.
# 请猜一下当前的数值:99
# 你猜错了。你输入的这个数比目标数要大.
# 请猜一下当前的数值:98
# 恭喜你猜对了!

import random

# random.randint(X,X)代表从1~100中随机挑选一个整数
random_number = random.randint(1,100)

while True :
    input_value = int(input("请猜一下当前的数值:"))
    if input_value < random_number :
        print("你猜错了。你输入的这个数比目标数要小.")
    elif input_value > random_number :
        print("你猜错了。你输入的这个数比目标数要大.")
    else :
        print("恭喜你猜对了!")
        break



