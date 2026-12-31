"""Day 28: Bellman-Ford 最短路径（可处理负权边）

Dijkstra（Day 26）要求边权非负；有负权边时改用 Bellman-Ford：
对所有边反复松弛 n-1 轮（n 是节点数），因为最短路径至多含
n-1 条边，每轮至少把一条边“定下来”。若第 n 轮还能松弛，
说明存在从源点可达的负环，最短路径不存在。

运行方法：
    python3 day-28/bellman_ford.py
"""


def bellman_ford(nodes, edges, source):
    """edges: [(u, v, weight), ...]（有向）；返回 {节点: 最短距离}。

    不可达节点距离为 inf；存在可达负环时抛 ValueError。
    """
    dist = {node: float("inf") for node in nodes}
    dist[source] = 0
    # 松弛 n-1 轮；一整轮无更新可提前结束
    for _ in range(len(nodes) - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break
    # 还能松弛 => 可达负环
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            raise ValueError("negative cycle reachable from source")
    return dist


def main() -> None:
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("C", "B", -3),  # 负权边：Dijkstra 处理不了，这里可以
        ("B", "D", 2),
        ("C", "D", 5),
    ]
    print("bellman_ford =", bellman_ford(nodes, edges, "A"))


if __name__ == "__main__":
    # 示例图：A->C(2)->B(-3)->D(2)，B=-1、D=1
    dist = bellman_ford(
        ["A", "B", "C", "D"],
        [("A", "B", 4), ("A", "C", 2), ("C", "B", -3), ("B", "D", 2), ("C", "D", 5)],
        "A",
    )
    assert dist == {"A": 0, "B": -1, "C": 2, "D": 1}, dist
    # 不可达节点为 inf
    dist = bellman_ford(["A", "B"], [], "A")
    assert dist == {"A": 0, "B": float("inf")}, dist
    # 可达负环报错
    try:
        bellman_ford(["A", "B"], [("A", "B", 1), ("B", "A", -2)], "A")
        raise AssertionError("should have raised")
    except ValueError:
        pass
    # 单节点
    assert bellman_ford(["A"], [], "A") == {"A": 0}
    main()
    print("all tests passed")
