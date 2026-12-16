"""Verify analytical calculations using the standard library."""
import csv
from math import sqrt, isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def stay_value(f):
    if not 0 < f <= 1:
        raise ValueError("Stay share must be in (0,1].")
    return (1-f/2)*min(20, 7+2/f)

def volunteer(n, r):
    if n < 2 or not 0 < r < 1:
        raise ValueError("Require n >= 2 and 0 < cost/benefit < 1.")
    p = 1-r**(1/(n-1))
    return p, (1-p)**n

f_star = (-1+sqrt(29))/7
print(f"Stay at 45%: {stay_value(.45):.4f}; break-even share: {f_star:.4%}")
assert isclose(stay_value(f_star), 7)
for n in (2, 5, 10):
    p, p0 = volunteer(n, .25)
    print(f"n={n}: individual={p:.2%}, nobody={p0:.2%}")
payoffs = {("C","C"):(2,2), ("C","D"):(-1,3), ("D","C"):(3,-1), ("D","D"):(0,0)}
total = [0,0]
with (ROOT/"data/prisoners-dilemma.csv").open() as f:
    for row in csv.DictReader(f):
        a,b = payoffs[(row["student_action"],row["ai_action"])]
        assert (a,b)==(int(row["student_payoff"]),int(row["ai_payoff"]))
        total[0]+=a; total[1]+=b
assert total == [6,-2]
print("Verified recorded scores:", total)
with (ROOT/"data/noise-composition.csv").open() as f:
    for row in csv.DictReader(f):
        assert sum(int(row[k]) for k in ("always_defect","copycat","copykitten","grudger")) == 25
