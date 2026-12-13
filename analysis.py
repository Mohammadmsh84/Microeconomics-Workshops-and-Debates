"""Reproduce the workshop's synthetic revealed-preference analysis."""
import csv
from fractions import Fraction
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / "data/token-allocation.csv").open() as f:
    rows = [(r["budget"], *[int(r[k]) for k in ("tokens", "self_rate", "other_rate", "donated")]) for r in csv.DictReader(f)]
bundles = [(a * (m - x), b * x) for _, m, a, b, x in rows]
cost = [[Fraction(s, a) + Fraction(o, b) for s, o in bundles] for _, _, a, b, _ in rows]
n = len(rows)
reach = [[cost[i][j] <= rows[i][1] for j in range(n)] for i in range(n)]
direct = [(rows[i][0], rows[j][0]) for i in range(n) for j in range(n) if i != j and reach[i][j]]
for k in range(n):
    for i in range(n):
        for j in range(n):
            reach[i][j] |= reach[i][k] and reach[k][j]
violations = [(rows[i][0], rows[j][0]) for i in range(n) for j in range(n)
              if reach[i][j] and cost[j][i] < rows[j][1]]
optima = [max(range(m+1), key=lambda x: sqrt(a*(m-x)) + .5*sqrt(b*x)) for _,m,a,b,_ in rows]
print("Cost matrix:", [[str(c) for c in row] for row in cost])
print("Direct preferences:", direct)
print("GARP violations:", violations)
print("Integer optima:", optima)
assert not violations
assert optima == [r[4] for r in rows]
with (ROOT / "data/control-transfers.csv").open() as f:
    for r in csv.DictReader(f):
        print("Minimum", r["minimum"], "free minus controlled:", round(float(r["free_mean"])-float(r["controlled_mean"]), 2))
