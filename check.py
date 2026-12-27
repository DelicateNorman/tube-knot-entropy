"""Replay the two integer tests. Run from this folder with Python 3.10+."""

from pathlib import Path
import runpy
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("enable assertions")

raw = Path("cases.txt").read_text()
cases = [tuple(map(int, line.split())) for line in raw.splitlines()]
target = {(m, r) for m in range(2, 19) for r in range(m, 19) if m * r <= 18}
assert len(cases) == len(target) == 13
assert {(m, r) for m, r, z, k in cases} == target
assert all(0 < z < 10000 and 1 <= k <= 30 for m, r, z, k in cases)

prove = runpy.run_path("lower.py")["prove"]
lines = []
for m, r, z, k in cases:
    n, lo = prove(m, r, z)
    assert lo > 10**8
    lines.append(f"{m} {r} {z} {n} {lo}\n")
assert "".join(lines) == Path("lower.txt").read_text()
try:
    prove(3, 3, 3200)
except ValueError as exc:
    assert str(exc) == "lower growth not certified"
else:
    raise AssertionError("unexpected lower success")

with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp).resolve() / "upper")
    flags = "-O3 -std=c++20 -Wall -Wextra -Wpedantic".split()
    subprocess.run(["g++", *flags, "upper.cpp", "-o", exe], check=True)
    out = subprocess.run([exe], input=raw, text=True, capture_output=True, check=True)
    assert out.stdout == Path("upper.txt").read_text()
    rows = out.stdout.splitlines()
    assert len(rows) == len(cases)
    for case, row in zip(cases, rows):
        *prefix, value, scale, status = row.split()
        assert tuple(map(int, prefix)) == case
        assert int(value) < int(scale) == 10**10 and status == "PASS"
    for data in ("3 3 5000 1\n", "2 9 3360 1\n"):
        out = subprocess.run([exe], input=data, text=True, capture_output=True)
        assert out.returncode == 1 and out.stdout.endswith(" UNPROVED\n")

print("All 13 rectangles, both integer tests and three negative controls passed.")
