# Day 17: LRU Cache

Implement a least-recently-used (LRU) cache with a fixed capacity:
when the cache is full and a new key is inserted, the entry that has
gone longest without being read or written is evicted.

## Approach

- Store entries in `collections.OrderedDict`, which combines a hash map
  with a doubly linked list, so lookup, insertion, and reordering are
  all O(1) on average.
- Keep keys ordered from least to most recently used.
- `get(key)` returns the value (or `-1` if absent) and moves the key
  to the most-recently-used end.
- `put(key, value)` inserts or updates the key, marks it most recently
  used, and if the size exceeds capacity, evicts the key at the
  least-recently-used end with `popitem(last=False)`.

Time complexity: O(1) average for both `get` and `put`.
Space complexity: O(capacity).

## Run

```bash
python3 day-17/lru_cache.py
```

The script runs a few `assert` self-tests, then prints examples.
