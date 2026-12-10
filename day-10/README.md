# Day 10：队列（queue）

## 做法

队列是先进先出（FIFO）的数据结构：最先放进去的元素最先出来，就像排队买票。

- `Queue`：用 `collections.deque` 实现，`enqueue` 入队、`dequeue` 出队、`peek` 看队首不弹出、`is_empty` 判空、`size` 计数；空队列 `dequeue`/`peek` 抛 `IndexError`。
- `process_in_order(tasks)`：把任务依次入队，再依次出队，返回的就是先到先处理的顺序。

`["a", "b", "c"]` 入队后出队顺序仍是 `["a", "b", "c"]`，和栈（Day 9）正好相反。

## 运行方法

```bash
python3 day-10/queue.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
