"""Exact column transfer on the square prism with an m by r vertex section."""

from collections import Counter, defaultdict
from itertools import combinations


def graph(m, r):
    d = m * r
    return [
        (i, j)
        for i, j in combinations(range(d), 2)
        if (j == i + 1 and j % m != 0) or j == i + m
    ]


def subsets(m, r):
    d = m * r
    edges = graph(m, r)
    trans = defaultdict(list)
    for mask in range(1 << len(edges)):
        e = [a for k, a in enumerate(edges) if mask >> k & 1]
        deg = [0] * d
        for i, j in e:
            deg[i] += 1
            deg[j] += 1
        if max(deg) > 2:
            continue
        for h in range(1 << d):
            if h.bit_count() % 2:
                continue
            o = 0
            for i, t in enumerate(deg):
                if t + (h >> i & 1) > 2:
                    break
                if t + (h >> i & 1) == 1:
                    o |= 1 << i
            else:
                trans[h].append((e, o))
    return trans


def states(d):
    def pair(t):
        if not t:
            yield ()
        else:
            for i in range(1, len(t)):
                for a in pair(t[1:i] + t[i + 1 :]):
                    yield ((t[0], t[i]),) + a

    return [
        a
        for k in range(2, d + 1, 2)
        for t in combinations(range(d), k)
        for a in pair(t)
    ]


def apply(d, match, e, o):
    p = list(range(d))

    def root(i):
        while p[i] != i:
            i = p[i]
        return i

    for i, j in [*match, *e]:
        a, b = root(i), root(j)
        if a == b:
            return
        p[a] = b
    z = {}
    out = []
    for i in range(d):
        if o >> i & 1:
            v = root(i)
            if v in z:
                out.append((z.pop(v), i))
            else:
                z[v] = i
    assert not z
    return tuple(sorted(out))


def transfer(m, r):
    d = m * r
    T = subsets(m, r)
    S = states(d)
    pos = {a: i for i, a in enumerate(S)}
    rows = []
    for a in S:
        h = sum(1 << v for edge in a for v in edge)
        counts = Counter()
        for e, o in T[h]:
            b = apply(d, a, e, o)
            if b:
                counts[pos[b], len(e) + len(a) + len(b)] += 1
        rows.append(counts)
    return S, rows
