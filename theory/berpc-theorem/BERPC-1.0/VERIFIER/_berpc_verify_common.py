"""Independent verifier core for BERPC-1.0.

Deliberately shares no code with CERTIFICATES/generate_certificates.py:
roots are built spinor-first (generator: D8-first), projected positions
use Q(sqrt5) keys (generator: Q(phi) keys), and every census below is
re-derived from the root-system definition, then compared witness by
witness against the certificates.  Exact integer/Fraction arithmetic
only; no floats in any decision, no RNG.
"""
import itertools
import json
import sys
from collections import Counter, deque
from fractions import Fraction as F
from functools import cmp_to_key
from pathlib import Path

CERT_DIR = Path(__file__).resolve().parent.parent / "CERTIFICATES"
if len(sys.argv) > 1:  # tests point the verifier at corrupted copies
    CERT_DIR = Path(sys.argv[1])

roots = [s for s in itertools.product((1, -1), repeat=8)
         if sum(x < 0 for x in s) % 2 == 0]
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product((2, -2), repeat=2):
        v = [0] * 8
        v[i], v[j] = si, sj
        roots.append(tuple(v))
idx = {r: i for i, r in enumerate(roots)}
assert len(roots) == len(idx) == 240
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
G = [[dot(a, b) for b in roots] for a in roots]
assert all(G[i][i] == 8 for i in range(240))


def pkey(r):
    """Projected position key in Q(sqrt5): coordinate k is
    (x_k + phi x_{k+4})/2 with phi=(1+sqrt5)/2, stored as (A,B)=A+B*sqrt5.
    Common factor 1/sqrt(2+phi) omitted: equality/zero unaffected."""
    out = []
    for k in range(3):
        x, y = F(r[k], 2), F(r[k + 4], 2)
        out.append((x + y / 2, y / 2))
    return tuple(out)


def r2(r):
    """Exact squared projected radius as (A,B) = A + B*sqrt5.
    Numerator sum |pkey|^2 divided by (2+phi) = (5+sqrt5)/2."""
    A = B = F(0)
    for p, q in pkey(r):
        A += p * p + 5 * q * q
        B += 2 * p * q
    return ((5 * A - 5 * B) / 10, (5 * B - A) / 10)


def _sign(A, B):
    if B == 0:
        return (A > 0) - (A < 0)
    if A == 0:
        return (B > 0) - (B < 0)
    if (A > 0) == (B > 0):
        return 1 if A > 0 else -1
    c = (A * A > 5 * B * B) - (A * A < 5 * B * B)
    return c if A > 0 else -c


shells = sorted({r2(r) for r in roots},
                key=cmp_to_key(lambda p, q: _sign(p[0] - q[0], p[1] - q[1])))
sh = [shells.index(r2(r)) for r in roots]


def sig(idxs):
    occ = [0] * len(shells)
    for i in idxs:
        occ[sh[i]] += 1
    return tuple(occ), len({pkey(roots[i]) for i in idxs})


def load(name):
    return json.loads((CERT_DIR / name).read_text())


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)
