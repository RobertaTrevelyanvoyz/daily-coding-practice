# Day 8：递归（recursion）

## 做法

递归就是函数自己调用自己，每次把问题变小，直到碰到“基本情况”停下来。

- `factorial(n)`：`n! = n × (n-1)!`，`0! = 1` 是基本情况；负数抛 `ValueError`。
- `fibonacci(n)`：`fib(n) = fib(n-1) + fib(n-2)`，`fib(0)=0`、`fib(1)=1` 是基本情况。
- `recursive_sum(values)`：空列表和为 0，否则等于第一个元素加剩余列表的和。

`factorial(5)` 是 120，`fibonacci(10)` 是 55，`[1, 2, 3, 4]` 的和是 10。

## 运行方法

```bash
python3 day-08/recursion.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
