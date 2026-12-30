"""Day 30: Union-Find (disjoint set union).

Maintain a partition of elements into disjoint sets with:
- find(x): representative of x's set, with path compression
- union(a, b): merge the sets containing a and b, by rank
- connected(a, b): whether a and b are in the same set
- count_components(): number of remaining sets
"""


class UnionFind:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        if not 0 <= x < len(self.parent):
            raise IndexError("element out of range")
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the path at the root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets of a and b. Return True if a merge happened."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        # Union by rank: attach the shallower tree under the deeper one.
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def count_components(self) -> int:
        return self.components


if __name__ == "__main__":
    uf = UnionFind(6)
    assert uf.count_components() == 6
    assert not uf.connected(0, 1)

    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False  # already in the same set
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert uf.count_components() == 4

    uf.union(3, 4)
    uf.union(4, 5)
    assert uf.connected(3, 5)
    assert uf.count_components() == 2

    uf.union(2, 5)
    assert uf.connected(0, 5)
    assert uf.count_components() == 1

    # Empty structure and self-union edge cases.
    assert UnionFind(0).count_components() == 0
    single = UnionFind(1)
    assert single.union(0, 0) is False
    assert single.count_components() == 1

    print("All tests passed.")
