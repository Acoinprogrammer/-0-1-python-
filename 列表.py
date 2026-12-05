# 列表。用于存储数据的容器之一，用[]定义，可以存放多个数据，可以修改
# 可以通过以下几种方式创建列表：
# 直接创建:
data_list = list()
print(data_list)
data_list = [1,2,3]
print(data_list)
# 内嵌套for循环创建:
data_list = [i for i in range(1,10)]
print(data_list)

# 可以通过X[i]来获取数据，或者for i in X来获取数据，也可以直接输出X来获取数据
data_list = [1,2,3]
print(data_list[1])
for i in data_list:
    print(i)
print(data_list)

# 通过len（X）（X代表一个列表）来获取X的长度，即X的数据个数。
print(len(data_list))

# 可以使用'X'.join(Y)来将数据类型全为字符串的列表Y的每个数据之间填充上X之后输出为字符串:
result = ','.join(['1','2','3'])
print(result)
print(type(result))

# 通过索引来访问列表的数据。比如X[i]代表X上索引为i的数据，索引的范围是0~len(X)
# print(data_list[1])

# 也支持负数索引。比如X[-i]代表从X末尾往前数第i个数的数据,负数索引的范围是-len(X)~-i:
# print(data_list[-2])

# 同时也支持类似for循环一样的获取数据，称为切片操作。可以自行跳转到序列与切片这个视频进行学习
# 可以通过X[x:y:z]来获取X从索引x开始到索引y的数据，每获取一次就会跳转到x+z获取数据
# print(data_list[0:5:2])
# 也可以通过X[-x:-y:-z]来获取X从索引-x开始到索引-y的数据，每获取一次就会跳转到(-x)+(-z)获取数据
# print(data_list[-1:-9:-1])
# 如果要正向遍历所有数据可以这样遍历(X[:]默认从索引0开始遍历到索引(len（X）-1)):
# print(data_list[:])
# 如果要逆向遍历所有数据可以这样遍历(X[::-1]默认从索引-len(X)开始遍历到索引-1:
# print(data_list[::-1])
# 如果X[x,y,z]中三个参数的正负性不同，则优先按照第一个:前的正负性来转化成同号性的X[x:y:z]，比如：
# print(data_list[-1:3:-1])
# 同时还要符合遍历逻辑。以data_list为例子,data_list[1:3:-1]，这个遍历顺序已经是定死了的，从
# 索引1开始遍历到索引3，但是却要倒过来遍历。由于[1,3]，1已经在最左端，所以直接默认不再遍历，直接返回
# 空列表
# print(data_list[1:3:-1])

# 常用方法如下：
# X.count(x),即统计X中值x的个数:
new_list = [1,1,2,3]
print(new_list.count(1))
# X.index(x),即统计X中x第一次出现的位置，即:X[i]:
new_list = [1,2,2,3]
print(new_list.index(2))
# X.append(y)，即从X的末尾添加数据y
new_list = [1,2]
print(new_list)
new_list.append(3)
print(new_list)
# X.insert(x,y).即从X索引为x的位置插入新数据y，原来索引上的数据从x开始都要往后挪一个位置
new_list = [1,2,3]
new_list.insert(1,4)
print(new_list)
# X[i]=x,即指定X上索引为i的数据更改为x
new_list[1]=2
print(new_list)
# del X[i],即删除X上索引为i的数据
new_list = [1,2,2,3]
del new_list[1]
print(new_list)
# remove(x),即删除X中值为x的数据。如果有多个相同的数据，则默认删除索引最小的那个数据
new_list = [1,2,3,2,4]
new_list.remove(2)
print(new_list)
# X.sort()，即对X排序。不过要注意，当X中所有的数据类型都一样才能使用sort方法，否则会报错。
new_list = ['字','串','符','字符串']
new_list.sort()
print(new_list)
new_list = ['字符串',1,'字']
# new_list.sort()
# print(new_list)
# X.reverse()，即翻转X，效果如下:
new_list = [1,2,3,4,5]
new_list.reverse()
print(new_list)



