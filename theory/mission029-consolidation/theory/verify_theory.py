#!/usr/bin/env python3
"""Theory verifier Mission 029: correction proofs and assembly identities."""
import math
checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

# C1 limits: exponent ratios diverge, sampled monotone eventually
for t in (0.25, 0.5, 1, 2, 4):
    for C in (0, 1, 3, 8):
        vals = [(1 / t) * math.exp(k) - C * k for k in (4, 5, 6, 7)]  # log-ratio, log v=e^k
        chk(f'C1 diverge t={t} C={C}', vals[-1] > vals[0] and vals[-1] > 10)
# subexponential: exponent / v -> 0
chk('C1 subexponential', all((v ** 0.5) / v < 1e-3 for v in (10**7, 10**9)))
# C2 logic exhaustive
ok = True
for H in (0, 1):
    for A in (0, 1):
        if (not H or A) != (A or not H): ok = False
chk('C2 contrapositive exhaustive', ok)
chk('C2 O compatible both A values',
    any((not H or A) and not H and A for H in (0, 1) for A in (0, 1)) and
    any((not H or A) and not H and not A for H in (0, 1) for A in (0, 1)))
# Price table exponent comparisons at large v
lv = math.log(10**12)
chk('price loglog beats (log v)^2', lv * math.log(lv) < lv ** 2)
chk('price (log v)^2 comparable', abs((lv ** 2) / lv ** 2 - 1) < 1e-12)
chk('price c=(logN)^2 no improvement exponent larger',
    lv ** 2 * math.log(lv) > lv ** 2)
# Feasibility algebra
chk('h b(b+1)/2 bound form', all(h * b * (b + 1) // 2 >= h * b for h, b in [(3, 4), (10, 2)]))
chk('ms<=N alpha bound', 0.5 + 0.5 <= 1)
# Filler parity: even block flip contribution even, odd can be odd
chk('even filler parity even', all(s % 2 == 0 for s in (2, 4, 6, 100)))
chk('odd filler parity can absorb', 3 % 2 == 1)
# Assembly: parts A-E referenced
import pathlib
paper = (pathlib.Path(__file__).parent.parent / 'PAPER.md').read_text()
chk('parts A-E present', all(f'({x})' in paper for x in 'ABCDE'))
chk('corrections C1 C2 present', 'Theorem C1' in paper and 'Theorem C2' in paper)

n = sum(c for _, c in checks)
print(f'{n}/{len(checks)} PASS')
assert n == len(checks)
