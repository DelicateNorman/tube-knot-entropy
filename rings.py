"""Small slabs: whole edge sets versus assembly from separately enumerated arcs."""

from collections import Counter
from functools import lru_cache
from itertools import permutations


def compare(m, r, height):
    grid = list(range(m * r))
    ports = list(permutations(grid, 2))

    def paths(h, start, blocked=frozenset()):
        path = [start]
        used = set(blocked) | {start}

        def visit(x, p):
            yield path
            for y, q in (
                (x + 1, p),
                (x - 1, p),
                (x, p + m),
                (x, p - m),
                (x, p + 1 if p % m + 1 < m else -1),
                (x, p - 1 if p % m else -1),
            ):
                v = (y, q)
                if 0 <= y < h and q in grid and v not in used:
                    path.append(v)
                    used.add(v)
                    yield from visit(y, q)
                    used.remove(v)
                    path.pop()

        yield from visit(*start)

    def seams(h, *arcs):
        counts = [0] * (h - 1)
        for path in arcs:
            for (x, _), (y, _) in zip(path, path[1:]):
                if x != y:
                    counts[min(x, y)] += 1
        return counts

    whole = Counter()
    for i in grid:
        for a in paths(height, (0, i)):
            if len(a) < 4 or a[-1][0] != 0 or a[-1][1] <= i:
                continue
            if min(p for x, p in a if x == 0) != i:
                continue
            j = a[-1][1]
            if a[1][0] == 0 and a[1][1] > j:
                continue
            if not (j == i + m or (j == i + 1 and j % m)):
                continue
            if max(x for x, p in a) == height - 1:
                whole[len(a), seams(height, a).count(2)] += 1

    @lru_cache(None)
    def caps(h, i, j):
        c = Counter()
        for a in paths(h, (0, i)):
            if a[-1] == (0, j) and all(t >= 4 for t in seams(h, a)):
                c[len(a)] += 1
        return c

    @lru_cache(None)
    def pieces(h, i, j):
        c = Counter()
        for a in paths(h, (0, i), {(0, j)}):
            if a[-1][0] != h - 1:
                continue
            for b in paths(h, (0, j), a):
                if b[-1][0] == h - 1 and all(t >= 4 for t in seams(h, a, b)):
                    c[len(a) + len(b), a[-1][1], b[-1][1]] += 1
        return c

    @lru_cache(None)
    def tail(h, i, j):
        c = Counter({(n, 0): v for n, v in caps(h, i, j).items()})
        for k in range(1, h):
            for (n, p, q), count in pieces(k, i, j).items():
                for (rest, cuts), v in tail(h - k, p, q).items():
                    c[n + rest, cuts + 1] += count * v
        return c

    assembled = Counter()
    for k in range(1, height):
        for i, j in ports:
            for n, count in caps(k, j, i).items():
                for (rest, cuts), v in tail(height - k, i, j).items():
                    assembled[n + rest, cuts + 1] += count * v
    assert assembled == Counter({a: 2 * v for a, v in whole.items() if a[1]})
    print(
        m,
        r,
        height,
        "unoriented",
        sum(whole.values()),
        "oriented cut",
        sum(assembled.values()),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for args in [(2, 2, 2), (2, 2, 3), (2, 2, 4), (2, 3, 3)]:
        compare(*args)
