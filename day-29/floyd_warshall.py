"""Day 29: Floyd-Warshall all-pairs shortest paths.

Dijkstra (Day 26) and Bellman-Ford (Day 28) each start from one source.
Floyd-Warshall computes the shortest distance between every pair of
nodes at once, and negative edge weights are fine as long as there is
no negative cycle.
"""

INF = float("inf")


def floyd_warshall(nodes, edges):
    """Return {(u, v): shortest distance} for every ordered pair.

    edges is a list of (u, v, w) directed edges. Unreachable pairs
    keep distance INF. Raises ValueError on a negative cycle.
    """
    dist = {(u, v): (0 if u == v else INF) for u in nodes for v in nodes}
    for u, v, w in edges:
        if w < dist[(u, v)]:
            dist[(u, v)] = w

    # Try each node k as an intermediate stop: going u -> k -> v may
    # beat the best u -> v route found so far.
    for k in nodes:
        for u in nodes:
            if dist[(u, k)] == INF:
                continue
            for v in nodes:
                via_k = dist[(u, k)] + dist[(k, v)]
                if via_k < dist[(u, v)]:
                    dist[(u, v)] = via_k

    if any(dist[(u, u)] < 0 for u in nodes):
        raise ValueError("negative cycle detected")
    return dist


def _self_test():
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("C", "B", -3),
        ("B", "D", 2),
        ("C", "D", 5),
    ]
    dist = floyd_warshall(nodes, edges)
    # Same example as Day 28: A->C->B->D is the shortest way to D.
    assert dist[("A", "A")] == 0
    assert dist[("A", "B")] == -1
    assert dist[("A", "C")] == 2
    assert dist[("A", "D")] == 1
    assert dist[("C", "D")] == -1  # C->B->D
    assert dist[("D", "A")] == INF  # no way back

    # Parallel edges: keep the cheaper one.
    dist = floyd_warshall(["X", "Y"], [("X", "Y", 7), ("X", "Y", 3)])
    assert dist[("X", "Y")] == 3

    # A negative cycle makes shortest paths undefined.
    try:
        floyd_warshall(["P", "Q"], [("P", "Q", 1), ("Q", "P", -2)])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for negative cycle")


if __name__ == "__main__":
    _self_test()
    nodes = ["A", "B", "C", "D"]
    edges = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("C", "B", -3),
        ("B", "D", 2),
        ("C", "D", 5),
    ]
    dist = floyd_warshall(nodes, edges)
    for u in nodes:
        row = ", ".join(
            f"{u}->{v}: {'inf' if dist[(u, v)] == INF else dist[(u, v)]}"
            for v in nodes
        )
        print(row)
