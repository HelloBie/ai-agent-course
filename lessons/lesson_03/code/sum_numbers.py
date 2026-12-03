# 练习 03-4：用 for 循环把 1 到 10 加起来。
# 现在累加的那一行是错的（每次只加 1），所以结果不是 55。
# 先原样运行看结果，再改标 TODO 的那一行。

total = 0
for i in range(1, 11):
    total = total + 1      # TODO：应该加上 i，而不是 1

print(f"1 到 10 的和是 {total}")
