"""Day 27: Trie (prefix tree).

Insert words, then answer exact-match and prefix queries in
O(len(word)) time by walking one node per character.
"""


class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _walk(self, prefix: str):
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


if __name__ == "__main__":
    trie = Trie()
    for w in ["apple", "app", "application", "banana"]:
        trie.insert(w)

    assert trie.search("apple")
    assert trie.search("app")
    assert not trie.search("appl")
    assert not trie.search("apples")
    assert trie.starts_with("appl")
    assert trie.starts_with("ban")
    assert not trie.starts_with("band")
    assert not trie.search("")

    empty = Trie()
    assert not empty.search("a")
    assert empty.starts_with("")

    print("All tests passed.")
