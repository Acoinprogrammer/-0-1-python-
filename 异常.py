# 异常.异常是程序运行中发生的错误事件，它会打断正常执行流程；如果不被捕获处理，程序就会崩溃退出。
# 模板代码为:
# try :
#     ...
# except X1 as x1 :
#     ...
# except Xn as xn :
#     ...
# finally :
#     ...
# 其中,Xn代表什么种类的异常,xn代表当前异常捕获中给当前异常Xn取的别名,try中放可能报错的代码,finally放不论是否报错都需要执行的代码,except是try中程序异常报错后所需要执行的代码
# 总体流程为先进入try运行代码.如果没有异常,则进入finally分支(如果没有finally分支,则执行完try内的代码后继续执行后续的代码)
# 如果捕获异常,则会执行except Xn as xn异常捕获内的代码
try :
    print(1+'1')
except Exception as e:
    print(e)
finally:
    print("一切正常")

