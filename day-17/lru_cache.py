"""Day 17: LRU cache.

A least-recently-used (LRU) cache with fixed capacity. Both ``get`` and
``put`` run in O(1) average time by combining a hash map with a doubly
linked list (here provided by ``collections.OrderedDict``, which keeps
insertion order and can move a key to either end in O(1)).
"""

from collections import OrderedDict


class LRUCache:
    """Fixed-capacity cache that evicts the least recently used entry."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        # Keys are ordered from least to most recently used.
        self._store: OrderedDict = OrderedDict()

    def get(self, key):
        """Return the value for ``key``, or -1 if absent.

        A successful lookup marks the key as most recently used.
        """
        if key not in self._store:
            return -1
        self._store.move_to_end(key)
        return self._store[key]

    def put(self, key, value) -> None:
        """Insert or update ``key``; evict the LRU entry if over capacity."""
        if key in self._store:
            self._store.move_to_end(key)
        self._store[key] = value
        if len(self._store) > self.capacity:
            # popitem(last=False) removes the least recently used entry.
            self._store.popitem(last=False)

    def __len__(self) -> int:
        return len(self._store)


def main() -> None:
    cache = LRUCache(2)
    cache.put(1, "one")
    cache.put(2, "two")
    assert cache.get(1) == "one"      # 1 is now most recently used
    cache.put(3, "three")             # evicts 2, the least recently used
    assert cache.get(2) == -1
    cache.put(4, "four")              # evicts 1
    assert cache.get(1) == -1
    assert cache.get(3) == "three"
    assert cache.get(4) == "four"
    assert len(cache) == 2

    # Updating an existing key refreshes its recency without growing.
    cache.put(3, "THREE")
    cache.put(5, "five")              # evicts 4, not the refreshed 3
    assert cache.get(4) == -1
    assert cache.get(3) == "THREE"

    # Capacity of one keeps only the newest entry.
    single = LRUCache(1)
    single.put("a", 1)
    single.put("b", 2)
    assert single.get("a") == -1
    assert single.get("b") == 2

    print("All LRU cache tests passed.")
    print("Example: capacity 2, put 1, 2 -> get 1 -> put 3 evicts 2")


if __name__ == "__main__":
    main()
