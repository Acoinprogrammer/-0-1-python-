# 导包.即把别人写好的、或者放在其他文件里的代码（模块/库）拿过来，在当前代码里直接使用。通常需要写在文件的最顶部
# 标准库（如 os、sys） > 第三方库（如 requests、numpy） > 自己写的本地模块。每类之间空一行
# 导入整个模块
import random
# 为模块起别名
import random as rd
# 导入模块中的函数
from math import sqrt
# 导入模块冲的所有内容(不推荐,容易引起命名冲突)
from math import *

