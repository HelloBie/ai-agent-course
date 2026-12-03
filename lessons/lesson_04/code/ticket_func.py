# 示例：把「按年龄算票价」打包成一个函数，需要时调用。
# def 是"定义函数"，下面缩进的部分是函数体，return 把结果交回调用它的地方。

def fare(age):
    if age < 18:
        return 20
    elif age >= 60:
        return 30
    else:
        return 50


print(fare(10))
print(fare(20))
print(fare(65))
print(f"成人票价是 {fare(30)} 元")
