# Day 15: Breadth-First Graph Traversal

## Approach

Breadth-first search (BFS) explores a graph level by level from a start
node: first the start, then all its neighbours, then their neighbours,
and so on.

- A `collections.deque` acts as the queue of nodes waiting to be visited,
  so nodes are processed in the order they were discovered.
- A `visited` set records nodes already queued, which prevents repeats
  and keeps cycles from looping forever.
- `shortest_path` additionally records each node's parent when it is
  first discovered. Because BFS discovers nodes in order of distance,
  the first time the goal is found the parent chain back to the start
  is a shortest path (fewest edges) in an unweighted graph.

Time complexity is O(V + E) for V nodes and E edges; extra space is O(V).

## Run

```bash
python3 day-15/bfs_graph.py
```

The script runs a few `assert` self-tests (visit order, disconnected
nodes, cycles, shortest path, unreachable goal) and prints the results.
