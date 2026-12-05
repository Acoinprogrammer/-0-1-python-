# 函数是一段被命名的、可重复调用的代码块，它接收输入（参数），执行特定逻辑。可以自行选择返回结果或者返回多少个结果
# 模板代码如下(X代表函数名字，v(1-n)代表参数,y(1-h)代表返回结果)：
# def X (v1,v2,...,vn):
#     ...
#     return y1,y2,...,yh
# 如果不指定返回结果，则默认为None，比如：
def add (c,d):
    return
print(add(1,2))
# 或者不写return也行
def add (a,b):
    a+b
# print(add(1,2))
# 如果两个函数同名且参数个数相同，则默认执行后写入的函数，比如：
def add (a,b) :
    return a+b
print(add(1,2))

# 就算参数个数不同，同名函数还是会被后续出现的同名函数替代，比如：
def add (a,b,c):
    return a+b+c
# print(add(1,2))
# print(add(1,2,3))

# 同时可以设置参数的默认值，这样就算对应位置的参数没有也会默认它为这个值
def add(a,b,c=1):
    return a+b+c
print(add(1,2))
# 可以显式传参，比如:
def sub(a,b):
    return a-b
print(sub(1,b=2))
# 不过要记得被设置的参数右边一定有另一个被设置的参数直到右括号，以及显式传参也有同理的规则，比如：
def add(a,b,c=1):
    return a+b+c
print(add(1,2))
# print(add(a=1,2))
# 如果没有显式传参，传入无默认参数的个数一定要和函数的无参数个数一致，比如：
# print(add(1))

# 除此之外,还可以使用函数的lambda形式,其模板代码为:
# lambda x1,x2,...,xn : ...
fx = lambda a,b : print(a+b)
fx(1,2)

# 函数还可以嵌套使用,比如:
print(add(add(1,2),2,3))








