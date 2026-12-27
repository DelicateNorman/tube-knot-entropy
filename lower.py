"""Count all unordered two-strand bridges by choosing two disjoint planar paths."""

from collections import Counter
from itertools import combinations


def lower(m, r):
    d = m * r
    E = [[] for _ in range(d)]
    for i, j in combinations(range(d), 2):
        if j == i + m or (j == i + 1 and j % m):
            E[i].append(j)
            E[j].append(i)
    pairs = list(combinations(range(d), 2))
    loc = {p: i for i, p in enumerate(pairs)}
    table = []
    for s, t in pairs:
        row = Counter()

        def grow(i, used, first):
            if first is None:
                grow(t, used, i)
            else:
                row[loc[tuple(sorted((i, first)))], used.bit_count()] += 1
            for j in E[i]:
                if used >> j & 1 == 0:
                    grow(j, used | 1 << j, first)

        grow(s, (1 << s) | (1 << t), None)
        table.append(row)
    return table


def prove(m, r, z, trials=60):
    d = m * r
    D = 10000**d
    table = lower(m, r)
    C = [[0] * len(table) for _ in table]
    for i, row in enumerate(table):
        for (j, k), v in row.items():
            C[i][j] += v * z**k * 10000 ** (d - k)
    assert all(C[i][j] == C[j][i] for i in range(len(C)) for j in range(i))
    x = [1] * len(C)
    for n in range(1, trials + 1):
        y = [sum(a * b for a, b in zip(row, x)) for row in C]
        lo = min(a * 10**8 // (D * b) for a, b in zip(y, x))
        if lo > 10**8:
            return n, lo
        if max(a - D * b for a, b in zip(y, x)) <= 0:
            break
        x = y
    raise ValueError("lower growth not certified")


if __name__ == "__main__":
    from pathlib import Path

    if not __debug__:
        raise RuntimeError("enable assertions")
    for line in Path("cases.txt").read_text().splitlines():
        m, r, z, k = map(int, line.split())
        print(m, r, z, *prove(m, r, z), flush=True)
