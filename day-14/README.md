# Day 14：图的广度优先搜索（graph BFS）

## 做法

图用邻接表表示：每个节点对应一个邻居列表。广度优先搜索（BFS）用队列从起点一层层往外找，先访问离起点近的节点。

- `Graph`：`add_edge` 加一条无向边（两个方向都记）、`neighbors` 看一个节点的邻居、`bfs(start)` 返回从起点出发的 BFS 访问顺序、`has_path(start, target)` 判断两点是否连通。
- BFS 里用集合记已访问节点，避免重复入队；起点不在图里时返回空列表。

示例图 A 连 B、C，B 连 D，C 连 E，D 连 E：从 A 出发 BFS 是 `["A", "B", "C", "D", "E"]`。

## 运行方法

```bash
python3 day-14/graph_bfs.py
```

先跑少量 `assert` 自测，通过后打印几个示例的计算结果。
