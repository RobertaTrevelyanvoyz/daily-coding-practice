# Day 21：动态规划（dynamic programming）

## 做法

把大问题拆成小问题，小问题的答案只算一次、存下来复用：

- `climb_stairs(n)`：爬到第 `n` 级的方法数，等于爬到第 `n-1` 级（再跨 1 步）加爬到第 `n-2` 级（再跨 2 步）。只保留前两个值滚动更新，空间 O(1)。
- `coin_change(coins, amount)`：`best[x]` 表示凑出金额 `x` 最少要几枚硬币；对每个金额试遍所有面额，`best[x] = min(best[x - coin] + 1)`。凑不出来返回 `-1`。

例如爬 5 级楼梯有 8 种方法；用 `[1, 2, 5]` 凑 11 最少 3 枚（5+5+1）。

## 运行方法

```bash
python3 day-21/dynamic_programming.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
