"""Khan, Hayat and Haidar, Theorem 7.2 at k=r=4, by subset enumeration."""
from collections import Counter
from itertools import combinations, product

vertices = list(product(range(4), range(3)))
apex = None


def distance(x, y):
    if x == y:
        return 0
    if apex in (x, y):
        return 1
    i, c = x
    j, d = y
    return 1 if i != j and (c != d or c == d == 0) else 2


def enumerate_sets(V):
    pairs = list(combinations(V, 2))
    counts = Counter()
    for n in range(len(V)+1):
        for S in combinations(V, n):
            if all(sum(distance(v, x) != distance(v, y) for v in S) >= 4
                   for x, y in pairs):
                counts[n] += 1
    print(len(V), 'vertices,', len(pairs), 'pairs,', 2**len(V),
          'subsets. Generator counts by size', sorted(counts.items()))
    return counts


old = enumerate_sets(vertices)
joined = enumerate_sets(vertices + [apex])
assert min(old) == 8 and min(joined) == 13
print('The minimum sizes for H and its join are 8 and 13.')
