"""Day 31: Dijkstra shortest path.

Given a weighted graph with non-negative edge weights, find the shortest
distance from a start node to every other node.
"""

import heapq
from math import inf


def dijkstra(graph, start):
    """Return {node: shortest distance from start} for all nodes in graph.

    graph: dict mapping node -> list of (neighbor, weight) pairs.
    Unreachable nodes get distance inf.
    """
    dist = {node: inf for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:  # stale entry, a shorter path was already settled
            continue
        for neighbor, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbor, inf):
                dist[neighbor] = nd
                heapq.heappush(heap, (nd, neighbor))
    return dist


def _test():
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("D", 8), ("E", 10)],
        "D": [("E", 2)],
        "E": [],
        "F": [],  # isolated node
    }
    dist = dijkstra(graph, "A")
    assert dist["A"] == 0
    assert dist["B"] == 4
    assert dist["C"] == 2
    assert dist["D"] == 9   # A->B->D (4+5) beats A->C->D (2+8)
    assert dist["E"] == 11  # A->B->D->E
    assert dist["F"] == inf

    # Single node, no edges.
    assert dijkstra({"X": []}, "X") == {"X": 0}

    # A cheaper indirect route beats an expensive direct edge.
    g2 = {0: [(1, 10), (2, 1)], 1: [], 2: [(1, 1)]}
    assert dijkstra(g2, 0)[1] == 2

    print("All tests passed.")


if __name__ == "__main__":
    _test()
