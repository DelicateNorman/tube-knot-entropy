"""Separate numerical check using a tensor for every vertex, no integer code imports."""

from pathlib import Path
import numpy as np


def compute(m, r, z, steps):
    d = m * r
    keep = np.fromiter(
        (x.bit_count() >= 4 and x.bit_count() % 2 == 0 for x in range(1 << d)), bool
    )
    u = keep * 1.0
    counts = np.array([j.bit_count() for j in range(8)])
    K = counts[:, None] + counts[None, :]
    for _ in range(steps):
        data = np.zeros((2,) * (d + m + 1))
        data[(0,) * (m + 1)] = u.reshape((2,) * d)
        for i in range(d):
            A = (K == 0) + (z / 10000) * (K == 2)
            if i % m == m - 1:
                A[1::2] = 0
            if i >= d - m:
                A[[2, 3, 6, 7]] = 0
            axes = [d + m - i, m - i % m, 0]
            temp = np.moveaxis(data, axes, [0, 1, 2])
            data = np.moveaxis(
                (A @ temp.reshape(8, -1)).reshape(data.shape), [0, 1, 2], axes
            )
        u = data[(0,) * (m + 1)].ravel() * keep
    return float(u.max())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    lines = Path("upper.txt").read_text().splitlines()
    assert len(lines) == 13
    for line in lines:
        m, r, z, k, upper, scale = map(int, line.split()[:6])
        y = compute(m, r, z, k)
        diff = upper / scale - y
        print(m, r, y, diff, flush=True)
        assert -1e-9 <= diff < 0.0005
