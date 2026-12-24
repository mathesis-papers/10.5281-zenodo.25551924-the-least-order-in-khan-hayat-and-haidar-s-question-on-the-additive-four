"""Order-twelve classification. Python 3.10+, standard library only."""
from collections import Counter
from itertools import combinations, permutations, product
import sys

# Row i consists of centre 8+i and two other vertices 2i, 2i+1.
outer = range(8)
centres = range(8, 12)
rows = range(4)
edges = list(combinations(outer, 2))
index = {pair: j for j, pair in enumerate(edges)}


def fixed(u, v):
    """Distance determined by the four triples, or None for a free pair."""
    if u == v:
        return 0
    x, y = sorted((u, v))
    if y < 8:
        return None
    return 2 if x < 8 and x // 2 == y - 8 else 1


def apart(a, b):
    return sum(x != y for x, y in zip(a, b)) >= 4


def labelled(m):
    """Graphs for one specified basis with m centres, encoded by 28 bits."""
    # In the first m rows omit the odd vertex. Elsewhere omit the centre.
    selected = [v for v in outer if v % 2 == 0 or v // 2 >= m]
    omitted = [v for v in outer if v not in selected]
    basis = selected + list(centres)[:m]
    position = {u: j for j, u in enumerate(basis)}
    centre_words = [tuple(fixed(u, v) for v in basis) for u in centres]
    assert all(apart(a, b) for a, b in combinations(centre_words, 2))

    def words(u):
        slots = [(1, 2) if fixed(u, v) is None else (fixed(u, v),)
                 for v in basis]
        return [a for a in product(*slots) if all(apart(a, b) for b in centre_words)]

    order = selected + omitted
    hidden = [index[pair] for pair in combinations(omitted, 2)]
    chosen = {}

    def finish():
        mask = 0
        for j, (u, v) in enumerate(edges):
            if v in position:
                d = chosen[u][position[v]]
            elif u in position:
                d = chosen[v][position[u]]
            else:
                continue
            if d == 1:
                mask |= 1 << j
        for bits in product((0, 1), repeat=len(hidden)):
            yield mask + sum(b << j for b, j in zip(bits, hidden))

    def extend(i, pool):
        if i == len(order):
            yield from finish()
            return
        u = order[i]
        for a in pool[u]:
            new = {}
            for v in order[i+1:]:
                # Two selected vertices specify their mutual distance twice.
                new[v] = [b for b in pool[v]
                          if (v not in position or b[position[u]] == a[position[v]])
                          and apart(a, b)]
                if not new[v]:
                    break
            else:
                chosen[u] = a
                yield from extend(i+1, new)

    yield from extend(0, {v: words(v) for v in outer})


def actions():
    """Images of the edge bits under all row permutations and pair swaps."""
    for p in permutations(rows):
        for flip in product((0, 1), repeat=4):
            perm = [2*p[u//2] + (u%2 ^ flip[u//2]) for u in outer]
            yield [1 << index[tuple(sorted((perm[u], perm[v])))] for u, v in edges]


def orbit(mask, group):
    bits = [j for j in range(28) if (mask >> j) & 1]
    return {sum(g[j] for j in bits) for g in group}


def profile(mask):
    """Count centre vertices in each basis, testing all subsets of size eight."""
    def distance(u, v):
        d = fixed(u, v)
        if d is not None:
            return d
        return 1 if (mask >> index[tuple(sorted((u, v)))]) & 1 else 2

    vertices = range(12)
    assert [u for u in vertices if sum(distance(u, v) == 1 for v in vertices) == 9] == list(centres)
    diffs = [sum(1 << i for i in vertices if distance(i, x) != distance(i, y))
             for x, y in combinations(vertices, 2)]
    bases = [s for s in range(4096) if s.bit_count() == 8
             and all((d & s).bit_count() >= 4 for d in diffs)]
    assert bases
    return tuple(sorted((s >> 8).bit_count() for s in bases))


def main():
    group = list(actions())
    assert len(group) == 384
    candidates = set()
    for m in range(5):
        masks = list(labelled(m))
        assert len(masks) == len(set(masks))
        print(m, 'centres in the specified basis,', len(masks), 'graphs')
        candidates.update((m, mask) for mask in masks)
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding='ascii') as source:
            direct = {tuple(map(int, line.split())) for line in source}
        if direct != candidates:
            raise ValueError('Distinct candidate sets')
        print('Direct enumeration agrees on all', len(direct), 'pairs.')
    remaining = {mask for _, mask in candidates}
    reps = {}
    while remaining:
        images = orbit(remaining.pop(), group)
        reps[min(images)] = len(images)
        remaining.difference_update(images)
    # H_{4,4}: outer vertices are adjacent across rows in different columns.
    witness = sum(1 << j for j, (u, v) in enumerate(edges)
                  if u//2 != v//2 and u%2 != v%2)
    assert min(orbit(witness, group)) in reps
    counts = Counter(profile(mask) for mask in reps)
    print('Orbits', len(reps), 'graphs with the rows fixed', sum(reps.values()))
    print('Centre counts per basis, number of orbits')
    for key in sorted(counts):
        print(key, counts[key])
    print('Least masks in hexadecimal, bits in lexicographic edge order')
    for i, mask in enumerate(sorted(reps)):
        print(f'{mask:07x}', end='\n' if i % 8 == 7 else ' ')


if __name__ == '__main__':
    main()
