# 示例一：用 for 遍历一串数字，并把它们加起来。
# range(1, 5) 生成 1、2、3、4——注意不包含 5。

total = 0
for n in range(1, 5):
    print(f"这一轮拿到 {n}")
    total = total + n
print(f"加起来是 {total}")
