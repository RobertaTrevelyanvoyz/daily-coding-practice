"""Day 26: Dijkstra 最短路径

非负边权图里，从起点出发，每次挑当前距离最小的未定节点定下来，
再用它去更新邻居的距离。用最小堆挑节点。

运行方法：
    python3 day-26/dijkstra.py
"""

import heapq
import math


def dijkstra(graph: dict, start) -> dict:
    """Shortest distances from start; graph[node] = [(neighbor, weight), ...]."""
    dist = {node: math.inf for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue  # 过期条目，跳过
        for neighbor, weight in graph.get(node, []):
            new_d = d + weight
            if new_d < dist.get(neighbor, math.inf):
                dist[neighbor] = new_d
                heapq.heappush(heap, (new_d, neighbor))
    return dist


def main() -> None:
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    print("dijkstra(graph, 'A') =", dijkstra(graph, "A"))


if __name__ == "__main__":
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
        "E": [],  # 不可达
    }
    result = dijkstra(graph, "A")
    assert result["A"] == 0
    assert result["B"] == 1
    assert result["C"] == 3  # A->B->C 比直达的 4 更短
    assert result["D"] == 4  # A->B->C->D
    assert result["E"] == math.inf
    assert dijkstra({"X": []}, "X") == {"X": 0}
    print("All tests passed.")
    main()
