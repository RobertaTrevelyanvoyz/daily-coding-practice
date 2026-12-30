"""Day 27: Kruskal 最小生成树

把所有边按权重从小到大排，依次尝试加入：若边的两端不在同一集合
（加入不会成环），就选它并合并两集合；选满 n-1 条边即得到
最小生成树。用并查集判环（Day 20 的做法）。

运行方法：
    python3 day-27/kruskal.py
"""


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # 路径压缩
            x = self.parent[x]
        return x

    def union(self, a, b) -> bool:
        """合并 a、b 所在集合；已同集合（会成环）时返回 False。"""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[rb] = ra
        return True


def kruskal(nodes, edges):
    """edges: [(u, v, weight), ...]；返回 (选中的边列表, 总权重)。

    图不连通时返回的是最小生成森林，边数少于 len(nodes) - 1。
    """
    uf = UnionFind(nodes)
    chosen, total = [], 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if uf.union(u, v):
            chosen.append((u, v, w))
            total += w
            if len(chosen) == len(nodes) - 1:
                break
    return chosen, total


def main() -> None:
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 1),
        ("B", "C", 2),
        ("A", "C", 4),  # A、B、C 已连通，选它会成环，跳过
        ("C", "D", 1),
        ("B", "D", 5),
    ]
    chosen, total = kruskal(nodes, edges)
    print("kruskal =", chosen, "total =", total)


if __name__ == "__main__":
    # 示例图：选 A-B(1)、C-D(1)、B-C(2)，总权重 4
    chosen, total = kruskal(
        ["A", "B", "C", "D"],
        [("A", "B", 1), ("B", "C", 2), ("A", "C", 4), ("C", "D", 1), ("B", "D", 5)],
    )
    assert total == 4 and len(chosen) == 3, (chosen, total)
    # 单节点：不需要边
    assert kruskal(["A"], []) == ([], 0)
    # 不连通：得到生成森林，边数不足 n-1
    chosen, total = kruskal(["A", "B", "C"], [("A", "B", 3)])
    assert chosen == [("A", "B", 3)] and total == 3
    # 等权重边任选其一，总权重不变
    _, total = kruskal(["A", "B", "C"], [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)])
    assert total == 2
    main()
    print("all tests passed")
