"""Day 20: union-find （并查集）

维护若干互不相交的集合：find 找元素所在集合的代表，
union 把两个集合合并。路径压缩让查找几乎是常数时间。

运行方法：
    python3 day-20/union_find.py
"""


class UnionFind:
    """Disjoint sets over elements 0..n-1."""

    def __init__(self, n: int) -> None:
        self._parent = list(range(n))
        self._size = [1] * n
        self._groups = n

    def find(self, x: int) -> int:
        """Representative of x's set, compressing the path."""
        root = x
        while self._parent[root] != root:
            root = self._parent[root]
        while self._parent[x] != root:
            self._parent[x], x = root, self._parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets of a and b; False if already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self._size[ra] < self._size[rb]:
            ra, rb = rb, ra
        self._parent[rb] = ra
        self._size[ra] += self._size[rb]
        self._groups -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def group_count(self) -> int:
        return self._groups


def main() -> None:
    uf = UnionFind(6)
    uf.union(0, 1)
    uf.union(1, 2)
    uf.union(3, 4)
    print("connected(0, 2) =", uf.connected(0, 2))
    print("connected(0, 3) =", uf.connected(0, 3))
    print("group_count() =", uf.group_count())


if __name__ == "__main__":
    # 自测
    uf = UnionFind(6)
    assert uf.group_count() == 6
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False
    assert uf.connected(0, 2) is True
    assert uf.connected(0, 3) is False
    assert uf.union(3, 4) is True
    assert uf.group_count() == 3
    assert uf.union(2, 3) is True
    assert uf.connected(0, 4) is True
    assert uf.group_count() == 2
    assert UnionFind(1).group_count() == 1
    print("All tests passed.")
    main()
