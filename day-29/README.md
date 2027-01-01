# Day 29：Floyd-Warshall 全源最短路径

## 做法

Dijkstra（Day 26）和 Bellman-Ford（Day 28）都是从一个源点出发。Floyd-Warshall 一次算出任意两点之间的最短距离，边权可以为负（但不能有负环）：

1. 初始化距离表：自己到自己为 0，有直达边的是边权，其余无穷大；平行边取最小。
2. 依次把每个节点 `k` 当作中转站：若 `dist[u][k] + dist[k][v] < dist[u][v]`，就更新 `dist[u][v]`。
3. 所有节点都试过中转后，表里就是全源最短距离。
4. 若某个 `dist[u][u] < 0`，说明有负环，最短路径不存在，报错。

例如 A→B 权重 4、A→C 权重 2、C→B 权重 -3、B→D 权重 2、C→D 权重 5（同 Day 28 的例子）：A 到 D 最短是 A→C→B→D，距离 1；C 到 D 是 C→B→D，距离 -1；D 没有出边，到别处都是无穷大。

## 运行方法

```bash
python3 day-29/floyd_warshall.py
```

先跑少量 `assert` 自测，通过后打印示例图的全源最短距离表。
