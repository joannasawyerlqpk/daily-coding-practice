"""Day 15: Breadth-first traversal of a graph.

BFS explores a graph level by level from a start node, using a queue
to remember which nodes to visit next. On an unweighted graph it also
finds the shortest path (fewest edges) from the start to every node.
"""

from collections import deque


def bfs(graph, start):
    """Return nodes in BFS visit order starting from ``start``.

    ``graph`` maps a node to an iterable of its neighbours. Nodes that
    are unreachable from ``start`` are not included.
    """
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_path(graph, start, goal):
    """Return a shortest path from ``start`` to ``goal``, or None."""
    if start == goal:
        return [start]
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour not in parent:
                parent[neighbour] = node
                if neighbour == goal:
                    path = [goal]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    return path[::-1]
                queue.append(neighbour)
    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],  # disconnected node
    }

    assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs(graph, "G") == ["G"]
    assert bfs({}, "X") == ["X"]
    # A cycle must not loop forever or repeat nodes.
    assert bfs({"A": ["B"], "B": ["A"]}, "A") == ["A", "B"]

    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None

    print("BFS order from A:", bfs(graph, "A"))
    print("Shortest path A -> F:", shortest_path(graph, "A", "F"))
    print("All tests passed.")
