# Day 9：栈（stack）

## 做法

栈是后进先出（LIFO）的数据结构：最后放进去的元素最先出来，就像一摞盘子。

- `Stack`：用列表实现，`push` 压入、`pop` 弹出、`peek` 看栈顶不弹出、`is_empty` 判空、`size` 计数；空栈 `pop`/`peek` 抛 `IndexError`。
- `is_balanced(text)`：遇到左括号压栈，遇到右括号就弹出一个比对，配不上或栈空了就是不配对；最后栈空才算配对。
- `reverse_string(text)`：把每个字符压栈再逐个弹出，顺序自然就反过来了。

`"([{}])"` 配对，`"([)]"` 不配对，`"hello"` 反转是 `"olleh"`。

## 运行方法

```bash
python3 day-09/stack.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
