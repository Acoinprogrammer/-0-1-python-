# 集合是可变、无序、元素唯一的容器（可哈希元素），常用于去重和成员判断。
# 用{}定义，可以自动去除重复的数据（保留索引最小的重复数据），但是每次输出的顺序可能不同。
data_set = {1,3,3,3,4,3}
print(data_set)
for i in data_set :
    print(i)

# 常用方法：
# X.add(x)，即向X添加x
data_set.add(5)
print(data_set)
# X.remove(x)，即向X中删除x
data_set.remove(5)
print(data_set)

# x in X，即判断x是否在X中，返回值为布尔类型。True代表在X中，False则代表不在X中
print(6 in data_set)

# 支持数学中的集合操作，比如交集&，并集|，差集-
data_set1 = {1,2,3,5,6,7}
data_set2 = {1,3,9}
print(data_set1)
print(data_set2)
# X&Y代表X和Y所有的公共数据(也可称为元素)
print(data_set1&data_set2)
# X|Y代表X和Y的所有数据
print(data_set1|data_set2)
# X-Y代表X中除去和Y中相同数据之后的数据集
print(data_set1-data_set2)
