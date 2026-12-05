# 元组。用（）定义，与列表类似，但是不可修改。常用于固定数据，比如坐标，个人信息
# 可以直接定义
t = ("张三",18,"男")
print(t)
# tuple定义
t = tuple()
print(t)

# 与列表一样，可以用X[i]来获取数据
t = ("张三",18,"男")
print(t[0])

# 支持组包与解包，即x1，x2，。。。，xn = y。其中，x[i]代表y[i]
name,age,gender = t
print(name)
print(age)
print(gender)
