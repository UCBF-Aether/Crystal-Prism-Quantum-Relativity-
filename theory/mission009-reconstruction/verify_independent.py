#!/usr/bin/env python3
"""Independent verifier for Mission 009. Shares no code with reconstruct.py
or generate_certificate.py: set-based roots, families rebuilt by orbit
under 8 simple reflections only, profiles recomputed from scratch, table
checked for bijectivity/counts/canonical minimality. Imports no orbit
labels; profile classes are derived here."""
import itertools, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si in (2, -2):
        for sj in (2, -2):
            v = [0] * 8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for s in itertools.product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0:
        roots.append(s)
assert len(roots) == 240
def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) / 4
# Simple reflections: seven two-coordinate roots plus one spinor root;
# these generate W(E8) (verified by family orbit sizes below).
simple = []
for s in [(1,-1,0,0,0,0,0,0),(0,1,-1,0,0,0,0,0),(0,0,1,-1,0,0,0,0),
          (0,0,0,1,-1,0,0,0),(0,0,0,0,1,-1,0,0),(0,0,0,0,0,1,-1,0),
          (0,0,0,0,0,1,1,0)]:
    simple.append(tuple(2 * x for x in s))
simple.append((-1, -1, -1, -1, -1, -1, 1, 1))
for s in simple:
    assert s in roots, s
def reflect(r, a):
    c = dot(r, a)
    return tuple(r[k] - int(c) * a[k] for k in range(8))
def orbit(seed):
    seen = {frozenset(seed)}; fr = [frozenset(seed)]
    while fr:
        c = fr.pop()
        for a in simple:
            n = frozenset(reflect(r, a) for r in c)
            if n not in seen:
                seen.add(n); fr.append(n)
    return seen
# Seeds by definition, independent of generator choices.
Dseed = frozenset(r for r in roots if sum(1 for x in r if x) == 2)
# A8 seed: roots e_i-e_j type subsystem: two-coordinate roots with entries
# (+2,-2) pattern forming A8? Use closure of a simple chain found by search.
chain = []
def bt():
    if len(chain) == 8:
        return True
    for r in roots:
        if all(dot(r, c) == (-1 if k == len(chain) - 1 else 0)
               for k, c in enumerate(chain)):
            chain.append(r)
            if bt():
                return True
            chain.pop()
    return False
assert bt()
Aseed = set(chain); fr = list(chain)
while fr:
    c = fr.pop()
    for a in chain:
        n = reflect(c, a)
        if n not in Aseed:
            Aseed.add(n); fr.append(n)
# E6 seed: orthogonal to an A2 pair.
a2 = next((x, y) for x in roots for y in roots if dot(x, y) == -1)
Eseed = frozenset(r for r in roots if dot(r, a2[0]) == 0 and dot(r, a2[1]) == 0)
A_fam = orbit(frozenset(Aseed)); D_fam = orbit(Dseed); E_fam = orbit(Eseed)
assert (len(A_fam), len(D_fam), len(E_fam)) == (960, 135, 1120), \
    (len(A_fam), len(D_fam), len(E_fam))
print("PASS families 960/135/1120 via simple-reflection orbits")

def pattern(s):
    s = set(s); sizes = []
    while s:
        stack = [s.pop()]; n = 0
        while stack:
            u = stack.pop(); n += 1
            nb = [v for v in s if dot(u, v) != 0]
            for v in nb:
                s.discard(v); stack.append(v)
        sizes.append(n)
    return tuple(sorted(sizes, reverse=True))
TYPE = {(30,): "A5", (20, 2): "A4+A1", (20,): "A4", (6, 6, 2): "A2+A2+A1",
        (12, 2): "A3+A1", (6, 6): "A2+A2", (12,): "A3", (6, 2, 2): "A2+A1+A1",
        (6, 2): "A2+A1", (2, 2, 2): "A1+A1+A1"}
def profile(a, d, e):
    ad = a & d; core = ad & e
    L = pattern(ad - core)
    return ((len(ad), len(a & e), len(d & e)), TYPE[pattern(core)],
            int(max(L) >= 15), L)

table = json.loads((HERE / "table.json").read_text())["rows"]
assert len(table) == 22
keys = [(tuple(r["signature"]), r["type"], r["bit"]) for r in table]
assert len(set(keys)) == 22, "profile map not injective"
assert len({(k[0], k[1]) for k in keys}) == 20
print("PASS table 22 profiles injective, 20 joint classes")

idx = {r: i for i, r in enumerate(roots)}
def enc(s):
    return tuple(sorted(idx[r] for r in s))
a_min_enc = min(enc(a) for a in A_fam)
a_min = next(a for a in A_fam if enc(a) == a_min_enc)
# Exhaustive A=a_min block: profile counts + canonical lex-min per profile.
counts = {}; best = {}
for d in D_fam:
    for e in E_fam:
        sig, typ, bit, L = profile(a_min, d, e)
        k = (sig, typ, bit)
        counts[k] = counts.get(k, 0) + 1
        cand = (enc(d), enc(e))
        if k not in best or cand < best[k]:
            best[k] = cand
assert sum(counts.values()) == 151200
assert set(counts) == set(keys), "attainable profiles != table profiles"
print("PASS exhaustive block 151200, attainable profiles = table (total+surjective)")
for r in table:
    k = (tuple(r["signature"]), r["type"], r["bit"])
    assert counts[k] == r["block_size"], (k, counts[k], r["block_size"])
    assert counts[k] * 960 == r["global_size"]
    rep = r["canonical_representative"]
    assert tuple(rep["A_roots"]) == a_min_enc, "canonical A is not lex-min A"
    assert (tuple(rep["D_roots"]), tuple(rep["E_roots"])) == best[k], \
        f"orbit {r['orbit_id']} canonical rep not lex-min in A_min slice"
    # Representative profile recomputed from root sets.
    a = frozenset(roots[i] for i in rep["A_roots"])
    d = frozenset(roots[i] for i in rep["D_roots"])
    e = frozenset(roots[i] for i in rep["E_roots"])
    assert a in A_fam and d in D_fam and e in E_fam
    sig, typ, bit, L = profile(a, d, e)
    assert (sig, typ, bit) == k and list(L) == r["L"]
print("PASS counts, canonical reps lex-min + admissible + profile match")
assert sum(r["global_size"] for r in table) == 145152000
# Exceptional splits present with correct sizes.
exc = [r for r in table if r["signature"] == [32, 22, 32]
       and r["type"] in ("A2+A1", "A2+A1+A1")]
assert sorted((r["type"], r["bit"], r["global_size"]) for r in exc) == [
    ("A2+A1", 0, 29030400), ("A2+A1", 1, 14515200),
    ("A2+A1+A1", 0, 7257600), ("A2+A1+A1", 1, 14515200)]
print("PASS exceptional splits separated by bit, sizes exact")
print("ALL CHECKS PASS")
