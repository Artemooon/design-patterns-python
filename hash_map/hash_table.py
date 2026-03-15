from typing import NamedTuple, Any

class Pair(NamedTuple):
    key: Any
    value: Any

class HashTable:

    def _index(self, key: Any):
        return hash(key) % len(self)

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.pairs = capacity * [None]

    def __len__(self):
        return len(self.pairs)

    def __setitem__(self, key, value):
        element_index = self._index(key)
        self.pairs[element_index] = Pair(key, value)

    def __getitem__(self, key):
        index = self._index(key)
        pair = self.pairs[index]
        if pair is None:
            raise KeyError(key)
        return pair.value

    def __delitem__(self, key):
        index = self._index(key)
        self.pairs[index] = None

    def __contains__(self, key):
        try:
            self[key]
        except KeyError:
            return False
        else:
            return True

    def __iter__(self):
        yield from self.keys