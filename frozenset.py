fs = frozenset([1, 2, 3])
print("Frozenset:", fs)

fs = frozenset({1, 2, 3})
print("Immutable:", fs)

fs1 = frozenset({1, 2, 3})
fs2 = frozenset({3, 4})
print("Union:", fs1 | fs2)
print("Intersection:", fs1 & fs2)

data = {frozenset({1, 2}): "Pair 1-2"}
print(data[frozenset({1, 2})])
