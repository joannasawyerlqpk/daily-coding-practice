"""Day 32: Kruskal's minimum spanning tree.

Given an undirected weighted graph, repeatedly take the cheapest edge
that does not form a cycle (checked with a small union-find) until
n - 1 edges are chosen.
"""


def kruskal(num_vertices, edges):
    """Return (total_weight, chosen_edges) for the MST.

    edges: iterable of (weight, u, v) with vertices in range(num_vertices).
    Raises ValueError if the graph is disconnected.
    """
    parent = list(range(num_vertices))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    chosen = []
    total = 0
    for weight, u, v in sorted(edges):
        ru, rv = find(u), find(v)
        if ru == rv:
            continue  # would form a cycle
        parent[ru] = rv
        chosen.append((weight, u, v))
        total += weight
        if len(chosen) == num_vertices - 1:
            break

    if num_vertices > 1 and len(chosen) != num_vertices - 1:
        raise ValueError("graph is disconnected")
    return total, chosen


if __name__ == "__main__":
    # Classic example: MST weight 19 (edges 1,2,3,4,5,4 -> pick cheapest acyclic)
    edges = [
        (7, 0, 1), (5, 0, 3), (8, 1, 2), (9, 1, 3), (7, 1, 4),
        (5, 2, 4), (15, 3, 4), (6, 3, 5), (8, 4, 5), (9, 4, 6),
        (11, 5, 6),
    ]
    total, chosen = kruskal(7, edges)
    assert total == 39, total
    assert len(chosen) == 6

    # Triangle: skip the most expensive edge.
    total, chosen = kruskal(3, [(1, 0, 1), (2, 1, 2), (3, 0, 2)])
    assert total == 3 and len(chosen) == 2

    # Single vertex needs no edges.
    assert kruskal(1, []) == (0, [])

    # Disconnected graph raises.
    try:
        kruskal(3, [(1, 0, 1)])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for disconnected graph")

    print("All tests passed. Example MST weight:", kruskal(7, edges)[0])
