# 第 04 课第 1 部分练习

范围：本部分已讲的函数定义、参数、`return`、`print` 与 `return` 的区别、调用。三道题都要动手运行。

命令在 `lessons/lesson_04/code` 目录下执行：

```
cd "/Users/autumn/Desktop/ai agent开发/lessons/lesson_04/code"
```

## 04-1：动手+说明——函数调用的过程

运行 [code/ticket_func.py](../code/ticket_func.py)。

1. 贴出完整输出。
2. 以 `print(fare(20))` 为例，逐步说明发生了什么（从调用到打印，写出每一步）。
3. 把函数里第一支的 `return 20` 改成 `return 25`，重新运行。哪几行输出变了？为什么其他行没变？
4. 用一句话说明本课讲的「`print` 和 `return` 的区别」。

我的答案：

1.
2.
3.
4.

验收：输出与讲义一致（20/50/30/成人票价 50 元）；第 2 问写出「传 20 → 判断 <18 为 False → 判断 >=60 为 False → 走 else 返回 50 → 外层 print 打印 50」；第 3 问指出只有 `fare(10)` 那行变成 25；第 4 问抓住「print 给人看、return 给程序用」。

## 04-2：动手+说明——补全一个返回字符串的函数

打开 [code/greet_func.py](../code/greet_func.py)，把函数体补成一句 `return`，使得调用 `greet("小明")` 得到字符串「你好，小明！」，并由外面的 `print` 打印出来。

1. 贴出你写的函数体那一行。
2. 贴出运行输出。
3. 如果把 `return` 改成 `print`（函数体只有 `print(f"你好，{name}！")`），最外层 `print(greet("小明"))` 会输出什么？请写出完整输出并解释多出来的那个 `None` 从哪来。
4. 为什么 `print(greet("小明"))` 这种「函数调用写在 print 里」是合法的？

我的答案：

1.
2.
3.
4.

验收：第 1 问用了 f-string 且 `return`；第 3 问写出两行输出——先「你好，小明！」再 `None`，并说明函数没有返回值时 Python 自动返回 `None`；第 4 问指出函数调用的结果是值，可以像普通值一样放进 `print` 的括号里。

## 04-3：动手+说明——三层错误：语法、运行、逻辑

打开 [code/func_bug.py](../code/func_bug.py)，**修一处、运行一次**，直到程序只打印一个 `8`，不再出现 `None`。

1. 第一次运行的报错是什么？在哪一行？
2. 只修好第一处后，新的报错是什么？属于哪一类错误？
3. 前两处修好后程序能运行了，但输出是两行（`8` 和 `None`）。这属于哪一类错误？为什么会出现 `None`？怎么改才能只打印一个 `8`？
4. 贴出最终正确的完整代码。

我的答案：

1.
2.
3.
4.

验收：第 1 问写出 `SyntaxError: expected ':'`；第 2 问写出 `NameError: name 'c' is not defined`，判为运行错误；第 3 问判为逻辑错误，指出函数体用了 `print` 而没有 `return`，所以调用方拿到 `None`，应把 `print(total)` 改成 `return total`；第 4 问代码正确、运行只输出 8。
