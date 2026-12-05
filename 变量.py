# 变量。变量是Python中用于存储数据值的命名引用，通过赋值创建，无需声明类型，其本质是指向内存对象的标签。
# 变量=标识符+字面量，使用=赋值，以下列几个变量举例子：
value1 = 1
value2 = 2

# 变量的标识符有命名规范。对标识符不熟悉的可以往上翻标识符的讲解视频

# 如果对同一个变量重复赋值，那么这个变量就会使用最后一次赋值的结果，比如：
value3 = 1
value4 = '2'
print(value3,value4)
print(type(value3),type(value4))
value3 = value4
print(value3,value4)
print(type(value3),type(value4))

# 变量之间可以相互作用。比如：
print(value1+value2)

# 要注意，不同的变量之间的类型可能不同，这就导致变量之间相互作用的时候可能会出错，比如
value3 = '3'
# print(value1+value3)

# 虽然一般情况下有的变量之间可以自动相互转换，即自动转型。比如：
print(1+1.1)

# 但是绝大部分情况下还是无法互转的，之前已经举过一个例子了。所以一般情况下需要转化成相同的类型，才能够相互作用
# 所以先查看变量的数据类型，再根据类型选择性转换，比如：
print(type(value3))
value3 = int(value3)
print(value1+value3)

# 常见的转化方式有以下几种：
value1 = 2026
print(value1)
value1 = str(2026)
print(value1)
value1 = int(2026)
print(value1)
value1 = float(2026)
print(value1)
value1 = 2026
print(value1)

# 不过可能会出错,比如：
value4 = int("字符串")
print(value4)
# 所以有的时候需要自行搜索更多的转化方式




