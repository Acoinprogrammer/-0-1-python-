# 字典是键值对的无序可变映射，键必须可哈希且唯一，通过键快速查找值。
# 用{x:y}定义，可以定义多对数据集
data_dict = {"键1":"值1","键2":"值2"}
print(data_dict)

# 可以通过每一对键值对中的键来获取对的值
print(data_dict['键1'])
# 也可以通过X.get(x,y)获取。即获取X中键为x的数据
# 如果没有，则会输出y
print(data_dict.get('键3',"当前值不存在"))

# 同时，X[i]具有增，改，查的作用
data_dict = {"键1":"值1","键2":"值2"}
data_dict['键3'] = '值3'
print(data_dict)
data_dict['键1'] = '值3'
print(data_dict)
print(data_dict['键1'])

# del X[i]可以删除键为i的数据集
data_dict = {"键1":"值1","键2":"值2"}
del data_dict['键1']
# print(data_dict['键1'])

# 可以通过items（）同时遍历键和值
data_dict = {"键1":"值1","键2":"值2"}
for k,v in data_dict.items():
    print(k,v)