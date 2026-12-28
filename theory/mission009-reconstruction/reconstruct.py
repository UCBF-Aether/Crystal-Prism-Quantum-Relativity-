#!/usr/bin/env python3
"""Mission 009 reconstruction engine.

Given an admissible triple (a,d,e) -- a an A8 subsystem, d a D8 subsystem,
e an E6 centralizer of E8, each encoded as sorted root indices under the
fixed root ordering below -- compute pairwise signature, triple type, the
Mission 007 leftover pattern L and Mission 008 bit b=[max L>=15] from the
input root sets only, then map (signature,type,b) through the certified
22-row reconstruction table (table.json) to the W(E8) orbit.

The table is keyed by invariant profile, never by input triple: no
precomputed orbit label for the input is consulted. Orbit reconstruction
identifies the orbit, not the original triple.
"""
import argparse, hashlib, itertools, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Fixed ordering of the 240 E8 roots (scaled x2 integer coordinates,
# inner product = scaled dot / 4). Same ordering as Missions 006-008.
ROOTS = []
for _i, _j in itertools.combinations(range(8), 2):
    for _si in (2, -2):
        for _sj in (2, -2):
            _v = [0] * 8; _v[_i] = _si; _v[_j] = _sj; ROOTS.append(tuple(_v))
for _s in itertools.product((1, -1), repeat=8):
    if _s.count(-1) % 2 == 0:
        ROOTS.append(_s)
assert len(ROOTS) == 240
IDX = {r: k for k, r in enumerate(ROOTS)}

def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) // 4

REFL = [[IDX[tuple(r[k] - dot(r, a) * a[k] for k in range(8))] for r in ROOTS]
        for a in ROOTS]
ANTIPODE = [IDX[tuple(-x for x in r)] for r in ROOTS]
ADJ = [0] * 240
for _i in range(240):
    for _j in range(240):
        if _i != _j and dot(ROOTS[_i], ROOTS[_j]) != 0:
            ADJ[_i] |= 1 << _j

TYPE = {(30,): "A5", (20, 2): "A4+A1", (20,): "A4", (6, 6, 2): "A2+A2+A1",
        (12, 2): "A3+A1", (6, 6): "A2+A2", (12,): "A3", (6, 2, 2): "A2+A1+A1",
        (6, 2): "A2+A1", (2, 2, 2): "A1+A1+A1"}
EXPECTED = {"A": 72, "D": 112, "E": 72}

def mask_of(idxs):
    m = 0
    for i in idxs:
        m |= 1 << i
    return m

def members(m):
    return [i for i in range(240) if m >> i & 1]

def act(m, p):
    o = 0
    while m:
        b = m & -m; o |= 1 << p[b.bit_length() - 1]; m ^= b
    return o

def pattern(m):
    sizes = []
    while m:
        b = m & -m; stack = [b.bit_length() - 1]; m ^= b; s = 0
        while stack:
            u = stack.pop(); s += 1; nb = ADJ[u] & m
            while nb:
                bb = nb & -nb; stack.append(bb.bit_length() - 1)
                m ^= bb; nb ^= bb
        sizes.append(s)
    return tuple(sorted(sizes, reverse=True))

def _orbit(seed):
    seen = {seed}; fr = [seed]
    while fr:
        c = fr.pop()
        for p in REFL:
            n = act(c, p)
            if n not in seen:
                seen.add(n); fr.append(n)
    return sorted(seen)

def _seeds():
    d = mask_of([i for i, r in enumerate(ROOTS) if sum(1 for x in r if x) == 2])
    a2 = next((i, j) for i in range(240) for j in range(240)
              if dot(ROOTS[i], ROOTS[j]) == -1)
    e = mask_of([i for i, r in enumerate(ROOTS)
                 if dot(r, ROOTS[a2[0]]) == 0 and dot(r, ROOTS[a2[1]]) == 0])
    chain = []
    def bt():
        if len(chain) == 8:
            return True
        for i in range(240):
            if all(dot(ROOTS[i], ROOTS[c]) == (-1 if k == len(chain) - 1 else 0)
                   for k, c in enumerate(chain)):
                chain.append(i)
                if bt():
                    return True
                chain.pop()
        return False
    assert bt()
    aset = set(chain); fr = list(chain)
    while fr:
        c = fr.pop()
        for ci in chain:
            n = REFL[ci][c]
            if n not in aset:
                aset.add(n); fr.append(n)
    return mask_of(aset), d, e, chain

_FAMILIES = None
def families():
    global _FAMILIES
    if _FAMILIES is None:
        a0, d0, e0, chain = _seeds()
        A, D, E = _orbit(a0), _orbit(d0), _orbit(e0)
        assert (len(A), len(D), len(E)) == (960, 135, 1120)
        _FAMILIES = {"A0": a0, "chain": chain, "A": A, "D": D, "E": E,
                     "A_set": set(A), "D_set": set(D), "E_set": set(E),
                     "D_index": {m: i for i, m in enumerate(D)},
                     "E_index": {m: i for i, m in enumerate(E)}}
    return _FAMILIES

class InvalidInput(ValueError):
    pass

def validate(name, idxs):
    if not isinstance(idxs, (list, tuple)):
        raise InvalidInput(f"{name}: root indices must be a list")
    if any(not isinstance(i, int) or isinstance(i, bool) for i in idxs):
        raise InvalidInput(f"{name}: root indices must be integers")
    if any(i < 0 or i > 239 for i in idxs):
        raise InvalidInput(f"{name}: root index out of range 0..239")
    if len(set(idxs)) != len(idxs):
        raise InvalidInput(f"{name}: duplicate root indices")
    if len(idxs) != EXPECTED[name]:
        raise InvalidInput(
            f"{name}: expected {EXPECTED[name]} roots, got {len(idxs)}")
    m = mask_of(idxs)
    fam = families()
    if m not in fam[name + "_set"]:
        raise InvalidInput(f"{name}: root set is not an admissible family member")
    return m

def profile(a, d, e):
    """Invariant profile from root-set masks only. No orbit label consulted."""
    ad, ae, de = a & d, a & e, d & e
    core = ad & e
    core_pattern = pattern(core)
    if core_pattern not in TYPE:
        raise InvalidInput(f"core component pattern {core_pattern} is not a "
                           "known triple type; input is not admissible")
    left = pattern(ad & ~core)
    return {"signature": [bin(ad).count("1"), bin(ae).count("1"),
                          bin(de).count("1")],
            "type": TYPE[core_pattern], "L": list(left),
            "bit": int(max(left) >= 15)}

def load_table():
    data = json.loads((HERE / "table.json").read_text())
    return {(tuple(r["signature"]), r["type"], r["bit"]): r
            for r in data["rows"]}, data

def _word_to_a_min(a_mask, a_min):
    """BFS word of root reflections mapping a_mask to a_min (A-family graph)."""
    if a_mask == a_min:
        return []
    parent = {a_mask: None}; fr = [a_mask]
    while fr:
        nxt = []
        for c in fr:
            for gi, p in enumerate(REFL):
                n = act(c, p)
                if n not in parent:
                    parent[n] = (c, gi)
                    if n == a_min:
                        word = []; cur = n
                        while parent[cur] is not None:
                            prev, g = parent[cur]; word.append(g); cur = prev
                        return word[::-1]
                    nxt.append(n)
        fr = nxt
    raise AssertionError("A family not connected")

def apply_word(mask, word):
    for g in word:
        mask = act(mask, REFL[g])
    return mask

def weyl_witness(a, d, e, canonical):
    """Constructive word w (root-reflection indices, applied left to right)
    with w.(a,d,e) = canonical representative. Two stages: map a to the
    lexicographically smallest A encoding, then BFS in the stabilizer
    orbit on (d,e) index pairs."""
    fam = families()
    a_min = mask_of(canonical["A_roots"])
    w1 = _word_to_a_min(a, a_min)
    d1, e1 = apply_word(d, w1), apply_word(e, w1)
    target = (fam["D_index"][mask_of(canonical["D_roots"])],
              fam["E_index"][mask_of(canonical["E_roots"])])
    start = (fam["D_index"][d1], fam["E_index"][e1])
    if start == target:
        return w1
    # Stabilizer generators of a_min: conjugate A0-stabilizer gens by w0,
    # where w0 maps A0 to a_min. Each conjugate is a reflection word.
    w0 = _word_to_a_min(fam["A0"], a_min)
    gen_words = []
    for g in fam["chain"]:
        gen_words.append(w0 + [g] + w0[::-1])
    # antipode is central; represent as product of 8 coordinate reflections?
    # -I is in W(E8) and equals the longest element; use it via its action
    # on indices with a marker word built from a fixed reflection word for
    # -I found by BFS on roots is expensive, so instead use stabilizer
    # generators that are genuine reflections only and check reachability.
    perms = []
    for gw in gen_words:
        dp = [fam["D_index"][apply_word(m, gw)] for m in fam["D"]]
        ep = [fam["E_index"][apply_word(m, gw)] for m in fam["E"]]
        perms.append((dp, ep, gw))
    # Antipode action as an extra generator with word = None sentinel;
    # resolved below by expressing -I as a reflection word via chain basis.
    anti_dp = [fam["D_index"][act(m, ANTIPODE)] for m in fam["D"]]
    anti_ep = [fam["E_index"][act(m, ANTIPODE)] for m in fam["E"]]
    perms.append((anti_dp, anti_ep, None))
    parent = {start: None}; fr = [start]
    found = False
    while fr and not found:
        nxt = []
        for c in fr:
            for gi, (dp, ep, gw) in enumerate(perms):
                n = (dp[c[0]], ep[c[1]])
                if n not in parent:
                    parent[n] = (c, gi)
                    if n == target:
                        found = True; break
                    nxt.append(n)
            if found:
                break
        fr = nxt
    if not found:
        raise AssertionError("stabilizer BFS did not reach canonical representative")
    segs = []; cur = target
    while parent[cur] is not None:
        prev, gi = parent[cur]; segs.append(perms[gi][2]); cur = prev
    segs = segs[::-1]
    if any(s is None for s in segs):
        # Replace antipode steps: -I word via BFS on A-family is not valid;
        # instead note antipode fixes every subsystem setwise? No: it maps
        # each root set to its antipode, which for root subsystems equals
        # itself since subsystems are closed under negation.
        # Indeed every root subsystem contains -r whenever it contains r,
        # so antipode acts trivially on (d,e). BFS steps using it are loops
        # and can be dropped.
        segs = [s for s in segs if s is not None]
    word = list(w1)
    for s in segs:
        word += s
    # Verify before returning; never emit a false witness.
    assert apply_word(a, word) == a_min
    assert apply_word(d, word) == mask_of(canonical["D_roots"])
    assert apply_word(e, word) == mask_of(canonical["E_roots"])
    return word

def reconstruct(a_idxs, d_idxs, e_idxs, witness=False):
    a = validate("A", a_idxs); d = validate("D", d_idxs); e = validate("E", e_idxs)
    prof = profile(a, d, e)
    table, _ = load_table()
    key = (tuple(prof["signature"]), prof["type"], prof["bit"])
    if key not in table:
        raise InvalidInput(f"profile {key} is not attainable; input rejected")
    row = table[key]
    enc = {"A_roots": sorted(a_idxs), "D_roots": sorted(d_idxs),
           "E_roots": sorted(e_idxs)}
    cert = {
        "input_encoding": enc,
        "input_sha256": hashlib.sha256(
            json.dumps(enc, sort_keys=True).encode()).hexdigest(),
        "computed_profile": prof,
        "reconstructed_orbit": row["orbit_id"],
        "orbit_size": row["global_size"],
        "stabilizer_order": row["stabilizer"],
        "canonical_representative": row["canonical_representative"],
        "ambiguity": ("orbit identified, not the original triple; "
                      f"{row['global_size']} triples share this orbit"),
    }
    if witness:
        word = weyl_witness(a, d, e, row["canonical_representative"])
        cert["verification_witness"] = {
            "kind": "weyl_word",
            "reflection_root_indices_applied_left_to_right": word,
            "word_length": len(word),
            "checks": "applying the word to the input triple yields the "
                      "canonical representative exactly"}
    else:
        cert["verification_witness"] = {
            "kind": "equivalent_profile_witness",
            "checks": ("computed profile equals the certified table profile "
                       "for this orbit; by Missions 006-008 hypotheses the "
                       "profile determines the orbit uniquely. This is an "
                       "equivalent witness, not a group element; rerun with "
                       "--witness for a constructive Weyl word.")}
    return cert

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?",
                    help="JSON file {\"A_roots\":[...],\"D_roots\":[...],"
                         "\"E_roots\":[...]}")
    ap.add_argument("--witness", action="store_true",
                    help="also construct a Weyl word to the canonical rep")
    ap.add_argument("--demo-orbit", type=int, metavar="N",
                    help="reconstruct the canonical representative of orbit N")
    args = ap.parse_args(argv)
    try:
        if args.demo_orbit is not None:
            _, data = load_table()
            row = next(r for r in data["rows"]
                       if r["orbit_id"] == args.demo_orbit)
            rep = row["canonical_representative"]
            out = reconstruct(rep["A_roots"], rep["D_roots"], rep["E_roots"],
                              witness=args.witness)
        elif args.input:
            data = json.loads(Path(args.input).read_text())
            out = reconstruct(data["A_roots"], data["D_roots"],
                              data["E_roots"], witness=args.witness)
        else:
            ap.error("give an input JSON file or --demo-orbit N")
    except (InvalidInput, KeyError, StopIteration) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
