#!/usr/bin/env python3
"""multiset — Multiset (bag) data structure with set operations. Zero deps."""

class Multiset:
    def __init__(self, iterable=None):
        self._counts = {}
        if iterable:
            for item in iterable: self.add(item)

    def add(self, item, count=1):
        self._counts[item] = self._counts.get(item, 0) + count

    def remove(self, item, count=1):
        if item in self._counts:
            self._counts[item] -= count
            if self._counts[item] <= 0: del self._counts[item]

    def count(self, item): return self._counts.get(item, 0)

    def __len__(self): return sum(self._counts.values())
    def __contains__(self, item): return item in self._counts
    def __iter__(self):
        for item, count in self._counts.items():
            for _ in range(count): yield item

    def union(self, other):
        result = Multiset()
        for item in set(self._counts) | set(other._counts):
            result._counts[item] = max(self.count(item), other.count(item))
        return result

    def intersection(self, other):
        result = Multiset()
        for item in self._counts:
            c = min(self.count(item), other.count(item))
            if c > 0: result._counts[item] = c
        return result

    def difference(self, other):
        result = Multiset()
        for item, c in self._counts.items():
            d = c - other.count(item)
            if d > 0: result._counts[item] = d
        return result

    def most_common(self, n=None):
        items = sorted(self._counts.items(), key=lambda x: -x[1])
        return items[:n] if n else items

    def __repr__(self): return f"Multiset({dict(self._counts)})"

def main():
    a = Multiset("abracadabra")
    b = Multiset("abcdef")
    print(f"a = Multiset('abracadabra') = {a}")
    print(f"b = Multiset('abcdef') = {b}")
    print(f"len(a) = {len(a)}")
    print(f"a.count('a') = {a.count('a')}")
    print(f"a.most_common(3) = {a.most_common(3)}")
    print(f"a ∪ b = {a.union(b)}")
    print(f"a ∩ b = {a.intersection(b)}")
    print(f"a - b = {a.difference(b)}")

if __name__ == "__main__":
    main()
