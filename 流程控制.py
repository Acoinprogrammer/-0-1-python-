# 流程控制.通过条件判断来进行哪些代码.有以下三种语句:
# if语句,有单分支,双分支,多分支,并且条件后要加:,执行语句要缩进(推荐4个空格)
value1 = 2
value2 = 3

if value1 > value2:
 print("{}更大".format(value1))

if value1 > value2:
    print("{}更大".format(value1))
elif value1 < value2:
    print("{}更大".format(value2))

if value1 > value2:
    print("{}更大".format(value1))
elif value1 < value2:
    print("{}更大".format(value2))
else :
    print("二者相等")

# if语句还可以嵌套使用:
value = 29

if value <= 60:
    print(f"{value}<=60")
    if value <= 30 :
        print("{}不仅<=60并且还<=30".format(value))

# while语句.通过条件判断来决定是否要执行语句内代码,否则不执行,比如:
value = 1
while value <= 100 :
    value+=1
print(value)

# 但是如果条件始终成立则会死循环,比如:
# while true : print(true)
# 所以需要对条件进行控制

# for循环语句。语法为for X in Y，代表从Y内顺序遍历每一个值，遍历期间所遍历到的值称呼为X
# 普通遍历，代表从0开始遍历到X但不包括X。想要包括就必须遍历到X+1.比如:
for i in range(3):
    print(i)
for i in range(4):
    print(i)
# 指定位置遍历，代表从x开始遍历到y但不包括y，比如:
for i in range(1,3):
    print(i)
# 也可以在指定从x遍历到y的同时，决定每一次遍历的步数z，比如：
for i in range(1,4,2):
    print(i)
# 遍历字符串
for c in "Hello Python":
    print(c)

# 可以通过continue来跳过本次循环判断，进入下次循环判断，比如：
for i in range(10) :
    if i % 2 == 0 :
        continue
    print(i)

# 可以通过break结束整个循环判断，比如：
for i in range(1,10) :
    if i % 2 == 0:
        break
    print(i)






