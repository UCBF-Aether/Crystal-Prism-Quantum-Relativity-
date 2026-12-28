#!/usr/bin/env python3
"""Mission 008 independent verifier. Set-based, shares no code with the
generator. Recomputes from certificate root sets, exhausts the fixed-A8
block by an independent family reconstruction, and checks entropy,
Boolean classification, one-bit compression, and graph statistics."""
import itertools, json, math, sys
from fractions import Fraction
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("certificate.json")
cert = json.loads(path.read_text())
roots = [tuple(r) for r in cert["roots"]]
assert len(roots) == 240 and len(set(roots)) == 240
def ip(i, j): return sum(x*y for x, y in zip(roots[i], roots[j])) // 4
# roots norm 2
assert all(ip(i, i) == 2 for i in range(240))

def components(s):
    s = set(s); out = []
    while s:
        seed = s.pop(); stack = [seed]; comp = {seed}
        while stack:
            u = stack.pop()
            for v in list(s):
                if ip(u, v) != 0:
                    s.discard(v); comp.add(v); stack.append(v)
        out.append(len(comp))
    return tuple(sorted(out, reverse=True))

TYPE = {(30,): "A5", (20, 2): "A4+A1", (20,): "A4", (6, 6, 2): "A2+A2+A1",
        (12, 2): "A3+A1", (6, 6): "A2+A2", (12,): "A3", (6, 2, 2): "A2+A1+A1",
        (6, 2): "A2+A1", (2, 2, 2): "A1+A1+A1"}
def analyse(A, D, E):
    T = A & D & E
    lad = components((A & D) - T)
    return {"signature": (len(A & D), len(A & E), len(D & E)),
            "type": TYPE[components(T)], "L_AD": lad,
            "L_AE": components((A & E) - T), "L_DE": components((D & E) - T),
            "bit": int(max(lad) >= 15), "leftover": (A & D) - T}

rows = cert["orbit_table"]
assert len(rows) == 22 and cert["joint_classes"] == 20
assert sum(r["global_size"] for r in rows) == 145152000
joint = set(); joint_bit = set()
for r in rows:
    rep = r["representative"]
    A, D, E = set(rep["A_roots"]), set(rep["D_roots"]), set(rep["E_roots"])
    assert (len(A), len(D), len(E)) == (72, 112, 72)
    a = analyse(A, D, E)
    assert list(a["signature"]) == r["signature"], r
    assert a["type"] == r["type"] and list(a["L_AD"]) == r["L_AD"]
    assert list(a["L_AE"]) == r["L_AE"] and list(a["L_DE"]) == r["L_DE"]
    assert a["bit"] == r["bit"] == int(max(r["L_AD"]) >= 15)
    assert r["global_size"] == r["block_size"] * 960
    assert r["global_size"] * r["stabilizer"] == 696729600
    joint.add((a["signature"], a["type"]))
    joint_bit.add((a["signature"], a["type"], a["bit"]))
    # graph statistics recomputed
    left = sorted(a["leftover"])
    edges = sum(1 for i, j in itertools.combinations(left, 2) if ip(i, j) != 0)
    degs = sorted((sum(1 for j in left if j != i and ip(i, j) != 0)
                   for i in left), reverse=True)
    gs = r["graph_stats"]
    assert gs["leftover_size"] == len(left) and gs["edges"] == edges
    assert gs["orthogonal_pairs"] == len(left)*(len(left)-1)//2 - edges
    assert gs["degree_sequence"] == degs
    assert gs["max_component"] == max(a["L_AD"])
    assert gs["min_component"] == min(a["L_AD"])
assert len(joint) == 20 and len(joint_bit) == 22
print("PASS representatives, joint=20, joint+bit=22, graph stats")

# exceptional witnesses must match orbit rows exactly (fast rejection)
exc_rows=[r for r in rows if r["signature"]==[32,22,32] and r["type"] in ("A2+A1","A2+A1+A1")]
exc_rows.sort(key=lambda r:(r["type"],-r["global_size"]))
assert cert["exceptional_witnesses"]==exc_rows

# exceptional values, Boolean classification
exc = cert["exceptional_witnesses"]
assert [r["L_AD"] for r in exc] == [[14, 10], [18, 6], [16, 6], [12, 10]]
assert [r["bit"] for r in exc] == [0, 1, 1, 0]
sep = []
for mask in range(16):
    b = [(mask >> i) & 1 for i in range(4)]
    if b[0] != b[1] and b[2] != b[3]:
        sep.append(b)
assert sep == cert["boolean_separators_on_exceptional_values"]
assert len(sep) == 4 and cert["boolean_separators_up_to_complement"] == 2
# the two complement classes: orbit-size-correlated and max-threshold
assert [0, 1, 1, 0] in sep and [1, 0, 1, 0] in sep
print("PASS Boolean separators: 4 functions, 2 up to complement")

# entropy exact
ent = cert["entropy"]
h23 = math.log2(3) - 2/3
assert abs(ent["binary_entropy_h_2_3_bits"] - h23) < 1e-15
assert abs(ent["H_orbit_given_joint_uniform_triples_bits"]
           - float(Fraction(9, 20)) * h23) < 1e-15
assert abs(ent["H_orbit_given_joint_uniform_20_classes_bits"]
           - float(Fraction(1, 10)) * h23) < 1e-15
sizes = {(r["type"], r["global_size"]) for r in exc}
assert sizes == {("A2+A1", 29030400), ("A2+A1", 14515200),
                 ("A2+A1+A1", 14515200), ("A2+A1+A1", 7257600)}
print("PASS entropy H=(9/20)(log2 3-2/3)=%.15f bits uniform triples"
      % ent["H_orbit_given_joint_uniform_triples_bits"])

# simpler statistics audit recomputed from rows
for name, entry in cert["simpler_statistic_audit"].items():
    if name == "degree_sequence":
        v = [r["graph_stats"]["degree_sequence"] for r in exc]
    else:
        v = [r["graph_stats"][name] for r in exc]
    assert entry["values"] == v, name
    assert entry["separates_both_pairs"] == bool(v[0] != v[1] and v[2] != v[3])
print("PASS simpler-statistic audit table")
# invariance of L and bit under all 240 root reflections, every representative
root_index = {r: i for i, r in enumerate(roots)}
def reflect_set(S, a):
    out = set()
    for i in S:
        v = tuple(roots[i][k] - ip(i, a)*roots[a][k] for k in range(8))
        out.add(root_index[v])
    return out
for r in rows:
    rep = r["representative"]
    A, D, E = set(rep["A_roots"]), set(rep["D_roots"]), set(rep["E_roots"])
    for a in range(240):
        a2 = analyse(reflect_set(A, a), reflect_set(D, a), reflect_set(E, a))
        assert a2["L_AD"] == tuple(r["L_AD"]) and a2["bit"] == r["bit"]
print("PASS L and bit invariant under all 240 reflections x 22 representatives")

# exhaustive fixed-A8 block, families rebuilt independently from seeds
def fam(seed):
    seen = {frozenset(seed)}; frontier = [frozenset(seed)]
    while frontier:
        cur = frontier.pop()
        for a in range(240):
            nxt = frozenset(reflect_set(set(cur), a))
            if nxt not in seen:
                seen.add(nxt); frontier.append(nxt)
    return [set(s) for s in seen]
rep0 = rows[0]["representative"]
A0 = set(rep0["A_roots"])
D_fam = fam(set(rep0["D_roots"])); E_fam = fam(set(rep0["E_roots"]))
assert (len(D_fam), len(E_fam)) == (135, 1120), (len(D_fam), len(E_fam))
from collections import Counter
cnt = Counter(); cnt_joint = Counter()
for D in D_fam:
    for E in E_fam:
        a = analyse(A0, D, E)
        cnt[(a["signature"], a["type"], a["bit"])] += 1
        cnt_joint[(a["signature"], a["type"])] += 1
assert len(cnt) == 22 and len(cnt_joint) == 20
assert sum(cnt.values()) == 151200
expected = {(tuple(r["signature"]), r["type"], r["bit"]): r["block_size"]
            for r in rows}
assert dict(cnt) == expected, (cnt, expected)
print("PASS exhaustive fixed-A8 block: 151200 triples, 20 joint, 22 joint+bit, counts match")

print("ALL CHECKS PASS")
