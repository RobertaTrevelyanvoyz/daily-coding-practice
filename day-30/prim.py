"""Day 30: Prim 最小生成树

Kruskal（Day 27）是把所有边排序、逐条挑不成环的。Prim 换个角度：
从一个节点出发维护一棵不断长大的树，每次选连接「树内」与「树外」
的最便宜的边，把新节点并进来，直到所有节点都在树里。
用最小堆存候选边，做法和 Dijkstra（Day 26）很像。

运行方法：
    python3 day-30/prim.py
"""

import heapq
from collections import defaultdict


def prim(nodes, edges):
    """edges: [(u, v, weight), ...] 无向边；返回 (选中的边列表, 总权重)。

    图不连通时返回从 nodes[0] 出发那棵最小生成树，边数少于
    len(nodes) - 1。
    """
    if not nodes:
        return [], 0
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))

    start = nodes[0]
    in_tree = {start}
    heap = [(w, start, v) for w, v in graph[start]]
    heapq.heapify(heap)
    chosen, total = [], 0
    while heap and len(in_tree) < len(nodes):
        w, u, v = heapq.heappop(heap)
        if v in in_tree:
            continue  # 两端都在树里，选它会成环
        in_tree.add(v)
        chosen.append((u, v, w))
        total += w
        for w2, nxt in graph[v]:
            if nxt not in in_tree:
                heapq.heappush(heap, (w2, v, nxt))
    return chosen, total


def main() -> None:
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 1),
        ("B", "C", 2),
        ("A", "C", 4),  # 有更便宜的 A-B-C 路径，不会选它
        ("C", "D", 1),
        ("B", "D", 5),
    ]
    chosen, total = prim(nodes, edges)
    print("prim =", chosen, "total =", total)


if __name__ == "__main__":
    # 同 Day 27 的示例图：选 A-B(1)、B-C(2)、C-D(1)，总权重 4，
    # 与 Kruskal 的结果一致，只是选边顺序不同。
    chosen, total = prim(
        ["A", "B", "C", "D"],
        [("A", "B", 1), ("B", "C", 2), ("A", "C", 4), ("C", "D", 1), ("B", "D", 5)],
    )
    assert total == 4 and len(chosen) == 3, (chosen, total)
    # 单节点与空图：不需要边
    assert prim(["A"], []) == ([], 0)
    assert prim([], []) == ([], 0)
    # 不连通：只长出起点所在连通块的树
    chosen, total = prim(["A", "B", "C"], [("A", "B", 3)])
    assert chosen == [("A", "B", 3)] and total == 3
    # 等权重边任选其一，总权重不变
    _, total = prim(["A", "B", "C"], [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)])
    assert total == 2
    main()
    print("all tests passed")
