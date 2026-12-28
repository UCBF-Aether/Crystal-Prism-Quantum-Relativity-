#!/usr/bin/env python3
"""Mission 009 generator: exhaustive fixed-A8 block, 22 profiles, canonical
representatives (global lexicographic minimum per orbit), table.json +
certificate.json. No input-keyed orbit labels are produced; the table is
keyed by invariant profile (signature,type,bit)."""
import collections, hashlib, json, time
from pathlib import Path
import reconstruct as R

HERE = Path(__file__).resolve().parent
t0 = time.time()
fam = R.families()
A0, D_fam, E_fam = fam["A0"], fam["D"], fam["E"]

# Exhaustive fixed-A8 block profiles.
records = {}
for di, D in enumerate(D_fam):
    AD = A0 & D
    for ei, E in enumerate(E_fam):
        records[(di, ei)] = R.profile(A0, D, E)
assert len(records) == 151200

# Orbits in block under A0-stabilizer generators (chain reflections;
# antipode acts trivially on root subsystems).
gens = []
for g in fam["chain"]:
    p = R.REFL[g]
    assert R.act(A0, p) == A0
    gens.append(([fam["D_index"][R.act(m, p)] for m in D_fam],
                 [fam["E_index"][R.act(m, p)] for m in E_fam]))
parent = list(range(135 * 1120))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for dp, ep in gens:
    for di in range(135):
        for ei in range(1120):
            ra, rb = find(di * 1120 + ei), find(dp[di] * 1120 + ep[ei])
            if ra != rb:
                parent[ra] = rb
orbits = collections.defaultdict(list)
for di in range(135):
    for ei in range(1120):
        orbits[find(di * 1120 + ei)].append((di, ei))
assert len(orbits) == 22, len(orbits)

# Canonical representative: global lexicographic minimum encoded triple.
# Every orbit contains triples with every A member (W transitive on A
# family), so the minimum has A = lexicographically smallest A encoding.
a_min = min(fam["A"], key=lambda m: tuple(R.members(m)))
w0 = R._word_to_a_min(A0, a_min)
assert R.apply_word(A0, w0) == a_min

W = 696729600
rows = []
for mem in orbits.values():
    profs = {(tuple(records[m]["signature"]), records[m]["type"],
              records[m]["bit"], tuple(records[m]["L"])) for m in mem}
    assert len(profs) == 1, profs
    sig, typ, bit, L = next(iter(profs))
    # Transport block orbit to A=a_min slice; lex-min (D,E) there is the
    # global lex-min representative of the orbit.
    best = None
    for di, ei in mem:
        d2 = R.apply_word(D_fam[di], w0); e2 = R.apply_word(E_fam[ei], w0)
        key = (tuple(R.members(d2)), tuple(R.members(e2)))
        if best is None or key < best[0]:
            best = (key, d2, e2)
    _, dcan, ecan = best
    # Canonical rep must carry the same profile.
    cp = R.profile(a_min, dcan, ecan)
    assert (tuple(cp["signature"]), cp["type"], cp["bit"]) == (sig, typ, bit)
    gsize = len(mem) * 960
    rows.append({
        "signature": list(sig), "type": typ, "bit": bit, "L": list(L),
        "block_size": len(mem), "global_size": gsize,
        "stabilizer": W // gsize,
        "canonical_representative": {
            "A_roots": R.members(a_min), "D_roots": R.members(dcan),
            "E_roots": R.members(ecan)}})
rows.sort(key=lambda r: (r["signature"], r["type"], r["bit"]))
for i, r in enumerate(rows, 1):
    r2 = {"orbit_id": i}; r2.update(r); rows[i - 1] = r2
profiles = {(tuple(r["signature"]), r["type"], r["bit"]) for r in rows}
joint = {(tuple(r["signature"]), r["type"]) for r in rows}
assert len(profiles) == 22 and len(joint) == 20
assert sum(r["global_size"] for r in rows) == 145152000
assert sum(r["block_size"] for r in rows) == 151200
# Every block triple's profile is in the table exactly once.
table_keys = profiles
for rec in records.values():
    assert (tuple(rec["signature"]), rec["type"], rec["bit"]) in table_keys

table = {"description": "Mission 009 reconstruction map: invariant profile "
                        "(signature,type,bit) -> W(E8) orbit. Keyed by "
                        "profile, never by input triple.",
         "root_ordering": "scaled x2 integer E8 roots: 112 two-coordinate "
                          "roots then 128 even-sign spinor roots, as in "
                          "reconstruct.ROOTS",
         "rows": rows}
(HERE / "table.json").write_text(json.dumps(table, indent=1, sort_keys=True) + "\n")

cert = {
    "mission": "009 reconstruction",
    "hypotheses": ["H1 family completeness 960/135/1120",
                   "H2 Missions 006-008: 20 joint classes, 22 orbits, "
                   "signature+type+bit separates",
                   "H3 fixed-A8 block x960 lift by transitivity"],
    "block_triples": 151200, "global_triples": 145152000,
    "joint_classes": 20, "profiles": 22, "orbits": 22,
    "a_min_roots": R.members(a_min), "w0_word_length": len(w0),
    "rows": rows,
    "table_sha256": hashlib.sha256(
        (HERE / "table.json").read_bytes()).hexdigest(),
}
(HERE / "certificate.json").write_text(
    json.dumps(cert, indent=1, sort_keys=True) + "\n")
print(f"orbits=22 profiles=22 joint=20 block=151200 global=145152000 "
      f"w0_len={len(w0)} seconds={time.time()-t0:.1f}")
for r in rows:
    print(r["orbit_id"], r["signature"], r["type"], "b=", r["bit"],
          "L=", r["L"], "size=", r["global_size"], "stab=", r["stabilizer"])
