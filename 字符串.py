# 字符串是由字符组成的序列，用于表示文本数据。
# 三种定义方式：单引号、双引号、三引号（可换行）
# 单引号
print('这是一个字符串')
# 双引号
print('这是一个字符串')
# 三引号
print("""这是一个字符串""")

# 字符串可以拼接.有以下几种方式:
# 加号拼接:
print('1'+"2="+"""3""")
# 格式化方式 "...%...",X,... 占位拼接:
print("123%",4)
# 格式化方式 "...{X}...{Y}...".format(X,Y,...) 拼接:
print("1+2={}".format(1+2))
# 格式化 f-string 拼接.模板:f"{X}...{Y}...":
name = '张三'
age = 18
print(f"{name}今年{age}岁了")

# 对于整数,浮点数这种数字类型,可以用精度控制 {?:.Xf} 保留X位小数,比如:
value = 3.14
print(f"保留一位小数{value:.1f}")

# 字符串常用的方法有以下几种:
# 长度:len(?),代表?的长度
print(len("这是一个字符串"))
# 去除首尾空格:?.strip(),代表去除?的首尾空格
print(" 这是一个字符串  ".strip())
# 转小写:?.lower(),代表将?的A-Z字母转化为a-z,即将大写字母转化为小写字母
print("这是一个字符串:Hello Python".lower())
# 转大写:?.upper(),代表将?的a-z转化为A-Z,即将小写字母转化为大写字母
print("这是一个字符串:Hello Python".upper())
# 替换字符串:?.replace(x1,x2),即将?中的x1转化为x2
print("Hello PythOn".replace("O",'o'))
# 分割字符串:?.split(X),即将字符串以x为间隔把?分割.分割的结果是一个列表后续会讲到列表是什么
print("Hello,Python,I,like,code".split())
# 是否包含X: X in ?,即判断X是否在?中,返回值是布尔类型.false代表不存在,true代表存在.
print("Hello  " in "Hello Python")
