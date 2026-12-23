#!/usr/bin/env python3
"""Crew 5949 independent rerun: different constructions than crew5949_check.py.
- Roots built via fractions-free sign/permutation enumeration, sorted.
- A_k via numpy FFT-free matrix power on sum-state dict built differently:
  A_k = sum_s D_{k-1}(s) * [ -s is a root ], D via Counter of tuple sums.
- Z_3 by direct combinations; Z_4 by disjoint pair-of-pairs / 3;
  Z_2, Z_5, Z_6 cross-checked against summary only via A/Z inequalities
  and Z_5/Z_6 recount with a different split (even/odd indices).
- F1/F4 arithmetic recomputed from targets.
Compares against crew5949_summary.json; asserts equality."""
import itertools, json, math
from collections import Counter
from pathlib import Path

here = Path(__file__).parent
summary = json.loads((here / "crew5949_summary.json").read_text())

roots = set()
for signs in itertools.product((1, -1), repeat=8):
    if sum(1 for s in signs if s < 0) % 2 == 0:
        roots.add(signs)
for pos in itertools.permutations(range(8), 2):
    for s in itertools.product((2, -2), repeat=2):
        r = [0] * 8; r[pos[0]] = s[0]; r[pos[1]] = s[1]; roots.add(tuple(r))
roots = sorted(roots)
assert len(roots) == 240
ZERO = (0,) * 8
rootset = set(roots)

# A_k alternative: count tuples by last element
dist = Counter({ZERO: 1})
A = {}
for k in range(1, 7):
    if k >= 2:
        A[k] = sum(c for s, c in dist.items()
                   if tuple(-x for x in s) in rootset)
    new = Counter()
    for s, c in dist.items():
        for r in roots:
            new[tuple(a + b for a, b in zip(s, r))] += c
    dist = new
# note: dist after loop iteration k-1 used above; A[2] uses k=1 dist. Verify:
assert A[2] == 240

# Z_3 direct, Z_4 pair-of-pairs
z3 = sum(1 for c in itertools.combinations(roots, 3)
         if tuple(sum(col) for col in zip(*c)) == ZERO)
pairs_by_sum = {}
for p in itertools.combinations(range(240), 2):
    s = tuple(a + b for a, b in zip(roots[p[0]], roots[p[1]]))
    pairs_by_sum.setdefault(s, []).append(p)
disjoint = 0
for s, ps in pairs_by_sum.items():
    qs = pairs_by_sum.get(tuple(-x for x in s), [])
    for p in ps:
        for q in qs:
            if not set(p) & set(q):
                disjoint += 1
assert disjoint % 6 == 0  # 3 partitions x 2 orderings (s,-s)
z4 = disjoint // 6

# Z_5, Z_6 recount, even/odd split
def subset_counts(half):
    out = {0: Counter({ZERO: 1})}
    for k in (1, 2, 3):
        out[k] = Counter(tuple(sum(col) for col in zip(*c))
                         for c in itertools.combinations(half, k))
    return out

L, R = subset_counts(roots[::2]), subset_counts(roots[1::2])
def zmeet(k):
    return sum(c * R[k - i][tuple(-x for x in s)]
               for i in range(max(0, k - 3), min(3, k) + 1)
               for s, c in L[i].items())

Z = {2: 120, 3: z3, 4: z4, 5: zmeet(5), 6: zmeet(6)}

expA = {int(k): v for k, v in
        summary["F2_zero_momentum_fibers"]["A_k_ordered_with_repetition"].items()}
expZ = {int(k): v for k, v in
        summary["F2_zero_momentum_fibers"]["Z_k_unordered_subsets"].items()}
assert A == expA, (A, expA)
assert Z == expZ, (Z, expZ)

# F1 / primary predictions recomputed
mu, tau = 206.768, 3477.44
for row in summary["F1_photon_number_primary_k234"]:
    assert row["pred_mu_e"] < mu and row["pred_tau_e"] < tau  # all far below
for row in summary["F2_zero_momentum_fibers"]["primary_k234"]:
    assert not row["both_within_1pct"] and not row["both_within_5pct_one_within_1pct"]
assert summary["verdict"] == "NOT SOLVED"

# F4 spot checks
f4 = summary["F4_required_photon_numbers_fitted_diagnostic"]
assert abs(f4["N"]["mu"]["N_required_real"] - 2 * mu) < 1e-9
assert abs(f4["N^2"]["tau"]["N_required_real"] - 2 * math.sqrt(tau)) < 1e-9
n = f4["C(N,2)"]["mu"]["N_required_real"]
assert abs(n * (n - 1) / 2 - mu) < 1e-9

print(f"verify A_k={A}")
print(f"verify Z_k={Z} (Z3 direct combos, Z4 pair-of-pairs, Z5/Z6 even-odd split)")
print("verify: summary matches independent recount; verdict NOT SOLVED stands")
