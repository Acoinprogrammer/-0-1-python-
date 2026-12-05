# 类与对象。类是创建对象的模板（图纸），对象是根据类实例化出来的具体实体（房子）。
# 类是一种自定义的数据类型，它把数据（属性）和操作这些数据的方法（函数）封装在了一起。
# 对象就是“实际存在的、具体的东西”，它是根据“类”这个图纸造出来的实体。
# 类与类之间可以继承,即存在父子关系
# 创建类的模板代码如下所示:
# class Yn :
#     a1
#     ...
#     an
#     def __init__(self,q1,...,qn):
#         super().__init__()
#         self.q1 = y1
#         ...
#         self.qn = yn
#     def x1 (x1_1,...x1_n):
#         code1
#     ...
#     def xn (xn_n,...,xn_n):
#         coden
# class X (Y1...Yn) :
#     a1
#     ...
#     an
#     def __init__(self,q1,...,qn,y_q1,...,y_qn):
#         super().__init__(y_q1,...,y_qn)
#         self.q1 = y1
#         ...
#         self.qn = yn
#     def x1 (x1_1,...x1_n):
#         code1
#     ...
#     def xn (xn_n,...,xn_n):
#         coden
#     def y_x1 (...) :
#         codey1
#         ...
#     def y_xn (...) :
#         codeyn
#其中,X代表类的名字,class X (Yn)代表X继承Yn,其中n代表X有n个父类(父类视情况而写.若X无父父类则不用写Yn这种代码了)
#an代表所有种类为X的类共同享有的变量.所有的同种类共同享有操作和使用an的权力
#self代表当前调用该方法的对象实例本身,即自己.当你需要访问或者修改这个对象自己的属性、或者调用它自己的其他方法时，就要用 self
#def __init__ 代表类的初始化,即对象的创建.qn代表初始化的参数,self.qn = yn代表将类初始化之后所创建的对象self的属性qn赋值为yn
#super().__init__(yq1,...,yqn)代表调用父类的初始化,可以不用调用.yqn代表调用父类初始化时传入的参数(如果X没有父类则不需要写.也不用强制写)
#def xn代表X这个类的方法,xn_n代表xn这个方法的参数
#def y_xn(...) : codeyn 代表对父类的xn方法进行重写,codeyn代表对应的代码块(如果X没有父类则不需要写.也不用强制写)
#Y类也同理
class Animals :
    DifferentLifeForms = '碳基生物'# 不同的生命形式
    def __init__(self,name,age,type):
        self.name = name
        self.age = age
        self.type = type

    def same_print(self):
        print(f"我们都是{self.DifferentLifeForms}")

Animals1 = Animals("阿尔法",9,"犬科")
Animals1.same_print()

class Dog (Animals):
    def __init__(self,name,age,type):
        self.name = name
        self.age = age
        self.type = type
    def bark(self):
        print(f"{self.name}犬吠了一声")

class Cat (Animals):
    SocialBehavior = '独居'# 社会行为 / 社交行为
    def __init__(self,name,age,type):
        super().__init__(name,age,type)
    def LaoWu(self):
        print(f"{self.name}哈气了,一直老吴老吴的叫")

Dog1 = Dog("丹尼",5,"犬科")
Cat1 = Cat('阿努比斯',6,"猫科")
print(Dog1.name)
print(Dog1.age)
print(Dog1.type)
print(Dog1.DifferentLifeForms)
print(Dog1.same_print())
print(Dog1.bark())
print(Cat1.name)
print(Cat1.age)
print(Cat1.type)
print(Cat1.DifferentLifeForms)
print(Cat1.same_print())
print(Cat1.LaoWu())
print(Cat1.SocialBehavior)










