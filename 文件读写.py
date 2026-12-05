# 文件读写。
# 顾名思义就是文件的读取和往文件写入数据
# 通过open(x,y,encoding=z)来以z为编码集l读/写位置为x的文件。默认编码是utf-8
# 其中x代表文件名，y代表操作模式，z代表操作时用什么编码集来读/写数据
# 每次读取文件最后记得再close即可

# 当y='r'时，操作变为读取文件。通过read一次性读取文件:
src_file = open("./Test.txt",'r',encoding='utf-8')
# print(src_file.read())
# 通过for循环获取文件内容
# for i in src_file:
#     print(i)
# 也可通过X.readlines()读取X每一行的内容并把内容转化成列表Y.注意,Y中的每个数据末尾都带有\n,即转义字符,代表当前字符独占一行.所以不推荐用readlines读取数据
# 由于X.readline()每次只能读取一行数据所以不讲述了
read_data = src_file.readlines()
print(read_data)
for line_data in read_data :
    print(line_data)
src_file.close()

# 当y='w'时，操作变为写入文件。通过write写入文件.但是会覆盖掉原文件内容:
# 原文件内容为
# 12
# 34
# src_file = open("./Test.txt",'w',encoding='utf-8')
# src_file.write("\n123")
# src_file.close()
# src_file = open("./Test.txt",'r',encoding='utf-8')
# for i in src_file:
#     print(i)
# src_file.close()

# 所以可以通过y='a'，即追加模式写入文件。还是通过write写入文件.
# 原文件内容为:
# 12
# 34
# src_file = open("./Test.txt",'r',encoding='utf-8')
# for i in src_file:
#     print(i)
# src_file.close()
# src_file = open("./Test.txt",'a',encoding='utf-8')
# src_file.write("123")
# src_file = open("./Test.txt",'r',encoding='utf-8')
# for i in src_file :
#     print(i)
# src_file.close()

# 但是这样子操作文件，代码量大且臃肿，并且不会自动close关闭文件，释放系统资源，并确保数据完整写入磁盘，难维护
# 所以一般使用 with open(x,y,encoding=z) as f : ... 这种操作文件。这样写即简洁又能自动close，极大增加代码可读性，更容易维护
# 其他的模式同理，可以自行推导
# 原文件内容为：
# 12
# 34
# for i in range(1,4):
#     with open("./Test.txt",'a',encoding='utf-8') as f:
#         f.write("\n123")
#
# with open("./Test.txt",'r',encoding='utf-8') as f:
#     print(f.read())
#

