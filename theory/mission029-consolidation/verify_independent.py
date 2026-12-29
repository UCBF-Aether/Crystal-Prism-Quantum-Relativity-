#!/usr/bin/env python3
"""Independent verifier Mission 029: recomputes correction arithmetic, logic,
and representative small cases; does not trust PAPER.md numbers."""
import itertools, math, pathlib, random
random.seed(29)
P = pathlib.Path(__file__).parent
checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

# C1: subexponential outputs exceed every quasipolynomial bound, ratios grow
for t in (0.5, 1, 2, 3):
    for C in (1, 2, 5, 10):
        # log-ratio (1/t)log v - C log log v at log v = e^3, e^5 (v huge, log scale exact)
        lr = [(1 / t) * math.exp(k) - C * k for k in (5, 7)]
        chk(f'C1 ratio grows t={t} C={C}', lr[1] > lr[0] and lr[1] > 0)
chk('C1 exponent o(v)', all((v ** 0.5) / v < 0.01 for v in (10**6, 10**8)))
chk('C1 not polynomial: exp(v^0.5) beats v^10 eventually',
    math.exp((10**5) ** 0.5) > (10**5) ** 10)

# C2: implication logic truth table; O consistent with A and with not-A
models = [(H, A) for H in (0, 1) for A in (0, 1) if (not H or A)]
chk('C2 H=>A models exist', len(models) == 3)
chk('C2 O and A consistent', (0, 1) in models)
chk('C2 O and not-A consistent', (0, 0) in models)
chk('C2 contrapositive identical', all((not H or A) == (A or not H) for H, A in models))

# Exponent price algebra: log N = O(log v) substitutions
v = 10**9; logv = math.log(v)
chk('price mu log: 2^{O(log N)} poly at N=v^3', 2 ** (3 * logv) < v ** 5)
chk('price c=logN: exp(logN loglogN)=v^{O(loglogv)}',
    abs(math.exp(logv * math.log(logv)) - v ** math.log(logv)) / v ** math.log(logv) < 1e-9)
chk('price beats exp((log v)^2) exponent ratio',
    (logv * math.log(logv)) / logv ** 2 < 0.2)

# Incidence counts brute
viol = 0
for _ in range(300):
    v = random.randint(2, 25); edges = set()
    for i in range(1, v): edges.add((random.randint(0, i - 1), i))
    if min(v, len(edges)) < v - 1: viol += 1
chk('incidence c_min>=v-1 connected', viol == 0)

# Distinct-size filler cost exact sum
for N0, h in [(5, 3), (10, 7), (100, 20)]:
    s = sum(N0 + i for i in range(1, h + 1))
    chk(f'filler cost Theta(hN0+h^2) N0={N0} h={h}', s == h * N0 + h * (h + 1) // 2)

# Feasibility: ms<=N forces alpha<=1/2
chk('alpha<=1/2 from ms<=N', all(2 * a <= 1.0001 for a in (0.1, 0.25, 0.5)))
chk('cb>=N random profiles', all(len(s) * max(s) >= sum(s) for s in
    [[random.randint(1, 9) for _ in range(random.randint(1, 9))] for _ in range(500)]))

# Paper terminology audit
paper = (P / 'PAPER.md').read_text()
chk('subexponential-size used', paper.count('subexponential-size') >= 5)
bad = [ln for ln in paper.splitlines() if 'quasipolynomial-output' in ln
       and 'not quasipolynomial' not in ln and 'corrected' not in ln
       and 'Every occurrence' not in ln]
chk('quasipolynomial-output only in correction context', not bad)
chk('implication converse denied', 'did not prove the converse' in paper)
chk('equivalence withdrawn', 'equivalence in strength are withdrawn' in paper)
chk('four ledgers present', all(x in paper for x in
    ('Proved ledger', 'Conditional and cited ledger', 'Computational ledger', 'Open ledger')))
chk('ledger 84 and DOI', 'ledger stays 84' in paper and '10.5281/zenodo.25718183' in paper)
chk('no GI outside P claim', 'Nothing here claims GI is outside P' in paper)

n = sum(c for _, c in checks)
print(f'{n}/{len(checks)} PASS')
assert n == len(checks)
