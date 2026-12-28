"""Day 25: topological sort （拓扑排序）

给一堆带先后依赖的任务排一个可执行顺序：
先做没有前置依赖的，做完解锁它的后继。
如果最后排不完，说明依赖里有环。

运行方法：
    python3 day-25/topological_sort.py
"""

from collections import deque


def topo_sort(nodes, edges):
    """edges 里 (a, b) 表示 a 必须在 b 之前。返回一个合法顺序，有环返回 None。"""
    indegree = {n: 0 for n in nodes}
    graph = {n: [] for n in nodes}
    for a, b in edges:
        graph[a].append(b)
        indegree[b] += 1

    # 入度为 0 = 没有未完成的前置依赖，可以先做
    queue = deque(n for n in nodes if indegree[n] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == len(nodes) else None


def main() -> None:
    tasks = ["洗菜", "切菜", "炒菜", "煮饭", "摆盘"]
    deps = [("洗菜", "切菜"), ("切菜", "炒菜"), ("煮饭", "摆盘"), ("炒菜", "摆盘")]
    print("顺序：", " -> ".join(topo_sort(tasks, deps)))
    print("有环时：", topo_sort(["A", "B"], [("A", "B"), ("B", "A")]))


if __name__ == "__main__":
    order = topo_sort([1, 2, 3, 4], [(1, 3), (2, 3), (3, 4)])
    assert order.index(1) < order.index(3) < order.index(4)
    assert order.index(2) < order.index(3)
    assert sorted(order) == [1, 2, 3, 4]
    assert topo_sort(["A", "B"], [("A", "B"), ("B", "A")]) is None
    assert topo_sort([], []) == []
    print("All tests passed.")
    main()
