# Day 19：前缀和（prefix sum）

## 做法

预先算好每个位置之前所有数之和，存成前缀和数组：`prefix[i]` 是前 `i` 个数之和，`prefix[0] = 0`。

- `range_sum(left, right)`：区间 `[left, right]`（两端都包含）的和等于 `prefix[right + 1] - prefix[left]`，一次减法完成，查询 O(1)；下标越界抛 `IndexError`。
- `total()`：整个列表的和，就是最后一个前缀和。

预处理 O(n)、额外空间 O(n)，之后查多少次区间和都很快。例如 `[3, 1, 4, 1, 5, 9]` 的 `range_sum(2, 4)` 是 `4 + 1 + 5 = 10`。

## 运行方法

```bash
python3 day-19/prefix_sum.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
