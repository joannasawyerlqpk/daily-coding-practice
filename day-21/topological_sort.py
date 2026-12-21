"""Day 21: Topological sort (Kahn's algorithm).

Given a directed acyclic graph (DAG) as an adjacency dict, return an
ordering of the nodes such that every edge u -> v has u before v.
Raises ValueError if the graph contains a cycle.
"""

from collections import deque


def topological_sort(graph: dict) -> list:
    """Return a topological ordering of `graph` (node -> iterable of neighbours)."""
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for neighbour in neighbours:
            if neighbour not in indegree:
                indegree[neighbour] = 0
            indegree[neighbour] += 1

    queue = deque(sorted(node for node, degree in indegree.items() if degree == 0))
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in sorted(graph.get(node, [])):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


def _is_valid_order(graph: dict, order: list) -> bool:
    position = {node: i for i, node in enumerate(order)}
    if set(position) != set(graph) | {n for ns in graph.values() for n in ns}:
        return False
    return all(position[u] < position[v] for u, ns in graph.items() for v in ns)


if __name__ == "__main__":
    courses = {
        "math": ["physics", "cs"],
        "physics": ["cs"],
        "cs": ["ai"],
        "english": [],
        "ai": [],
    }
    result = topological_sort(courses)
    assert _is_valid_order(courses, result)
    assert result.index("math") < result.index("ai")

    assert topological_sort({}) == []
    assert topological_sort({"a": []}) == ["a"]
    assert topological_sort({"a": ["b"], "b": ["c"], "c": []}) == ["a", "b", "c"]

    try:
        topological_sort({"a": ["b"], "b": ["a"]})
    except ValueError:
        pass
    else:
        raise AssertionError("cycle should raise ValueError")

    print("topological order:", result)
    print("all tests passed")
