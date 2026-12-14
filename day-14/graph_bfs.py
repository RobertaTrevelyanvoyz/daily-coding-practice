"""Day 14: graph BFS （图的广度优先搜索）

用邻接表表示一个无向图，再用队列做广度优先搜索（BFS）：
先访问离起点最近的节点，再访问更远的节点。

运行方法：
    python3 day-14/graph_bfs.py
"""


from collections import deque


class Graph:
    """A simple undirected graph stored as an adjacency list."""

    def __init__(self) -> None:
        self._neighbors: dict = {}

    def add_edge(self, start, end) -> None:
        self._neighbors.setdefault(start, []).append(end)
        self._neighbors.setdefault(end, []).append(start)

    def neighbors(self, node) -> list:
        return list(self._neighbors.get(node, []))

    def bfs(self, start) -> list:
        """Return nodes in breadth-first order starting from `start`."""
        if start not in self._neighbors:
            return []
        visited = {start}
        order = []
        queue = deque([start])
        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbor in self._neighbors[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order

    def has_path(self, start, target) -> bool:
        return target in self.bfs(start)


def build_example() -> Graph:
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("A", "C")
    graph.add_edge("B", "D")
    graph.add_edge("C", "E")
    graph.add_edge("D", "E")
    return graph


def main() -> None:
    graph = build_example()
    print("bfs('A') =", graph.bfs("A"))
    print("bfs('D') =", graph.bfs("D"))
    print("has_path('A', 'E') =", graph.has_path("A", "E"))


if __name__ == "__main__":
    # 自测
    empty = Graph()
    assert empty.bfs("A") == []
    assert empty.has_path("A", "B") is False
    graph = build_example()
    assert graph.neighbors("A") == ["B", "C"]
    assert graph.bfs("A") == ["A", "B", "C", "D", "E"]
    assert graph.bfs("D") == ["D", "B", "E", "A", "C"]
    assert graph.has_path("A", "E") is True
    assert graph.has_path("A", "Z") is False
    assert graph.bfs("Z") == []
    line = Graph()
    line.add_edge(1, 2)
    line.add_edge(2, 3)
    assert line.bfs(1) == [1, 2, 3]
    assert line.has_path(1, 3) is True
    print("All tests passed.")
    main()
