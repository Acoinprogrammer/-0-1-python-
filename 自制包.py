# 自制包.自制包其实就是自己建一个文件夹，把写好的 .py 文件放进去，再配上一个“说明书”。这样不仅你自己能在别的代码里导入使用，还能打包发给别人。
# 制作流程:
# 首先需要模块包
# 你的模块包目录/
# ├── My_Model/            <-- 这是一个包（文件夹）
# │   ├── __init__.py      <-- 必须有这个文件，告诉 Python 这是一个包
# │   ├── f1.py    <-- 模块1
# │   └── fn.py    <-- 模块n
# └── main.py              <-- 你的主程序（在这里导入包）
# 在对应的fn写代码,并且可以自行选择在__init__.py"暴露"接口方便他人使用
# My_Model/__init__.py
# from .math_tools import add
# from .text_tools import shout
# 注意事项:
# 避开死循环：模块 A 导模块 B，模块 B 又导模块 A，会导致 Python 报错（Circular Import）。如果你的代码报这个错，说明结构设计需要优化。
# 别用内置名字：自己写文件时，千万别起名叫 math.py 或 random.py这种python已经有的模块了。否则 Python 会先导入你写的这个，导致原版标准库失效，引发莫名其妙的错误。

from My_Model import class1
import My_Model
from My_Model.class1 import Data_T1
class1.T1()
My_Model.class2.T2()
print(Data_T1)
print(My_Model.class2.Data_T2)
