"""Day 25: Number of islands (DFS flood fill).

Given a grid of '1' (land) and '0' (water), count the islands.
An island is land connected horizontally or vertically.

Approach: scan every cell; when unvisited land is found, count one
island and flood-fill (iterative DFS with an explicit stack) all land
reachable from it, marking cells visited. Each cell is visited at
most once, so time is O(rows * cols).
"""


def num_islands(grid):
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or visited[r][c]:
                continue
            islands += 1
            stack = [(r, c)]
            visited[r][c] = True
            while stack:
                x, y = stack.pop()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and grid[nx][ny] == "1"
                        and not visited[nx][ny]
                    ):
                        visited[nx][ny] = True
                        stack.append((nx, ny))
    return islands


if __name__ == "__main__":
    assert num_islands([]) == 0
    assert num_islands([["0", "0"], ["0", "0"]]) == 0
    assert num_islands([["1"]]) == 1
    # One big island.
    assert num_islands([
        ["1", "1", "0", "0"],
        ["1", "1", "0", "0"],
        ["0", "0", "1", "0"],
        ["0", "0", "0", "1"],
    ]) == 3
    # Diagonal land is not connected.
    assert num_islands([
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ]) == 5
    # A ring is a single island.
    assert num_islands([
        ["1", "1", "1"],
        ["1", "0", "1"],
        ["1", "1", "1"],
    ]) == 1
    print("All tests passed.")
