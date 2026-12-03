# 示例：按年龄决定票价。程序会停下来等你输入年龄，回车后按分支给出票价。
# input 返回字符串，所以先用 int() 转成整数（第 02 课讲过）。

age = int(input("请输入年龄："))

if age < 18:
    price = 20
elif age >= 60:
    price = 30
else:
    price = 50

print(f"年龄 {age} 岁，票价 {price} 元")
