# Day 25: Number of Islands

Count islands in a grid of `'1'` (land) and `'0'` (water), where land
connects horizontally or vertically (diagonals do not count).

## Approach

Scan every cell. When unvisited land is found, that starts a new
island: increment the count and flood-fill all reachable land with an
iterative DFS (explicit stack), marking cells visited so each cell is
processed at most once. Time complexity is O(rows × cols); the visited
grid uses O(rows × cols) extra space.

## Run

```bash
python3 day-25/number_of_islands.py
```

The script runs a few `assert` self-tests (empty grid, all water,
diagonal-only land, a ring-shaped island) and prints
`All tests passed.` on success.
