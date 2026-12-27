"""Independent edge-subset enumeration, including loops for the upper test."""

from pathlib import Path
from fractions import Fraction as Q
import runpy

root = Path(__file__).parent
lo = runpy.run_path(str(root / "lower.py"))["lower"]
mod = runpy.run_path(str(root / "prism.py"))


def check(m, r, z):
    d = m * r
    states, matrix = mod["transfer"](m, r)
    count = d * (d - 1) // 2
    small = lo(m, r)
    for i in range(count):
        assert {(j, k): v for (j, k), v in matrix[i].items() if j < count} == small[i]
    # Independent row sums for one unrestricted layer.
    top = Q(0)
    Z = Q(z, 10000)
    for mask, row in mod["subsets"](m, r).items():
        if mask.bit_count() < 4:
            continue
        s = Q(0)
        for edges, right in row:
            if right.bit_count() >= 4:
                s += Z ** (len(edges) + (mask.bit_count() + right.bit_count()) // 2)
        top = max(top, s)
    assert top < 1
    print(m, r, count, "all lower entries matched; exact upper maximum", top)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for line in Path("cases.txt").read_text().splitlines():
        m, r, z, k = map(int, line.split())
        if m * r <= 9:
            check(m, r, z)
