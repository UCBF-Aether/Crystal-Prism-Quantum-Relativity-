#!/usr/bin/env python3
"""Crew 6054 independent verifier. Shares no code with the generator:
roots are re-derived from the E8 lattice definition by bounded
enumeration (x2-scaled coords all even or all odd, sum divisible by
4, norm^2 = 8), and every certificate field is recomputed from the
certificate's own witnesses.
"""
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKS = []


def check(name, ok):
    CHECKS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)
    return ok


def lattice_roots():
    out = []
    for v in itertools.product(range(-2, 3), repeat=8):
        if sum(x * x for x in v) != 8:
            continue
        parities = {abs(x) % 2 for x in v}
        if len(parities) != 1:
            continue
        if sum(v) % 4 != 0:
            continue
        out.append(v)
    return out


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
    cert = json.loads(path.read_text())
    roots = [tuple(r) for r in cert["roots"]]
    reps = [tuple(u) for u in cert["representatives"]]
    blocks = [list(b) for b in cert["blocks"]]

    lat = lattice_roots()
    check("lattice enumeration gives 240 roots", len(lat) == 240)
    check("certificate roots = lattice roots as a set",
          set(roots) == set(lat) and len(roots) == 240)
    check("all roots norm^2 = 8",
          all(dot(r, r) == 8 for r in roots))

    # Representatives are one per antipodal pair.
    check("120 representatives, each a root",
          len(reps) == 120 and all(u in set(roots) for u in reps))
    covered = []
    for u in reps:
        covered.append(u)
        covered.append(tuple(-x for x in u))
    check("representatives cover all roots exactly once up to sign",
          sorted(covered) == sorted(roots))

    # Blocks recomputed from representatives.
    masks = []
    blocks_ok = True
    for u, members in zip(reps, blocks):
        expect = sorted(i for i, r in enumerate(roots) if dot(r, u) == 0)
        if sorted(members) != expect:
            blocks_ok = False
        m = 0
        for i in members:
            m |= 1 << i
        masks.append(m)
    check("every block = roots orthogonal to its representative", blocks_ok)
    check("120 distinct blocks of 126 roots",
          len(set(masks)) == 120
          and all(len(b) == 126 for b in blocks)
          and cert["distinct_blocks"] == 120
          and cert["block_sizes"] == {"126": 120})

    # Connectedness via |dot| = 4 graph, BFS per block.
    adj = [0] * 240
    for i in range(240):
        for j in range(240):
            if abs(dot(roots[i], roots[j])) == 4:
                adj[i] |= 1 << j

    def components(mask):
        rest = mask
        sizes = []
        while rest:
            seed = rest & -rest
            comp = seed
            frontier = seed
            while frontier:
                nb = 0
                f = frontier
                while f:
                    bit = f & -f
                    nb |= adj[bit.bit_length() - 1]
                    f ^= bit
                frontier = nb & rest & ~comp
                comp |= frontier
            sizes.append(comp.bit_count())
            rest &= ~comp
        return sorted(sizes)

    check("every block connected (126)",
          all(components(m) == [126] for m in masks))

    # Orthogonal complement of each block is exactly {+-u}.
    idx = {r: i for i, r in enumerate(roots)}
    orth_ok = True
    for u, members, claimed in zip(reps, blocks,
                                   cert["orthogonal_to_block"]):
        orth = sorted(i for i, r in enumerate(roots)
                      if all(dot(r, roots[k]) == 0 for k in members))
        if orth != sorted(claimed):
            orth_ok = False
        if set(orth) != {idx[u], idx[tuple(-x for x in u)]}:
            orth_ok = False
    check("roots orthogonal to a block = its defining pair (bijection)",
          orth_ok)

    outside = Counter()
    for u, members in zip(reps, blocks):
        ms = set(members)
        for i, r in enumerate(roots):
            if i not in ms:
                outside[dot(r, u)] += 1
    outside = {str(k): v // 120 for k, v in sorted(outside.items())}
    check("outside a block: dots {-8:1,-4:56,4:56,8:1}",
          outside == {"-8": 1, "-4": 56, "4": 56, "8": 1}
          and cert["outside_dots_per_block"] == outside)

    # Weyl transitivity: reflections in all roots, orbit of block 0.
    pair_id = {}
    for n, u in enumerate(reps):
        pair_id[u] = n
        pair_id[tuple(-x for x in u)] = n

    def reflect(r, u):
        d = dot(r, u) // 4
        return tuple(u[i] - d * r[i] for i in range(8))

    seen = {0}
    frontier = [0]
    while frontier:
        n = frontier.pop()
        for r in roots:
            m = pair_id[reflect(r, reps[n])]
            if m not in seen:
                seen.add(m)
                frontier.append(m)
    check("Weyl orbit of one block = all 120", len(seen) == 120)

    # Pair census.
    pair_census = Counter()
    for (u, a), (v, b) in itertools.combinations(zip(reps, masks), 2):
        inter = a & b
        pair_census[(abs(dot(u, v)), inter.bit_count(),
                     tuple(components(inter)))] += 1
    claimed_pairs = Counter({
        (e["abs_dot"], e["intersection"], tuple(e["components"])): e["count"]
        for e in cert["pair_census"]})
    check("pair census matches certificate", pair_census == claimed_pairs)
    check("pair census = 3780x(0,60) + 3360x(4,72), connected",
          pair_census == Counter({(0, 60, (60,)): 3780,
                                  (4, 72, (72,)): 3360}))

    per_block = Counter()
    for n, (u, a) in enumerate(zip(reps, masks)):
        kinds = Counter()
        for m, (v, b) in enumerate(zip(reps, masks)):
            if m != n:
                kinds[(abs(dot(u, v)), (a & b).bit_count())] += 1
        per_block[tuple(sorted(kinds.items()))] += 1
    check("per block: 63 orthogonal-kind + 56 dot-4-kind partners",
          per_block == Counter({(((0, 60), 63), ((4, 72), 56)): 120}))

    # Incidence design.
    incidence = Counter()
    for members in blocks:
        for i in members:
            incidence[i] += 1
    check("each root in exactly 63 blocks",
          Counter(incidence.values()) == Counter({63: 240})
          and cert["root_incidence"] == {"63": 240})
    coinc = Counter()
    for a, b in itertools.combinations(range(240), 2):
        together = sum(1 for m in masks if (m >> a) & 1 and (m >> b) & 1)
        coinc[(dot(roots[a], roots[b]), together)] += 1
    claimed_coinc = Counter({
        (e["dot"], e["together"]): e["count"]
        for e in cert["root_pair_coincidence"]})
    check("root-pair co-incidence matches certificate",
          coinc == claimed_coinc)
    check("co-incidence: antipodal 63, dot+-4 36, dot0 30",
          coinc == Counter({(-8, 63): 120, (-4, 36): 6720,
                            (0, 30): 15120, (4, 36): 6720}))

    # Triple census.
    triple_census = Counter()
    for (u, a), (v, b), (w, c) in itertools.combinations(
            zip(reps, masks), 3):
        inter = a & b & c
        triple_census[(tuple(sorted((abs(dot(u, v)), abs(dot(u, w)),
                                     abs(dot(v, w))))),
                       inter.bit_count(),
                       tuple(components(inter)))] += 1
    claimed_triples = Counter({
        (tuple(e["abs_dots"]), e["intersection"],
         tuple(e["components"])): e["count"]
        for e in cert["triple_census"]})
    check("triple census matches certificate",
          triple_census == claimed_triples)
    by_size = Counter()
    for (_, size, _), n in triple_census.items():
        by_size[size] += n
    check("triple sizes 26:37800 30:120960 40:120960 72:1120",
          by_size == Counter({26: 37800, 30: 120960,
                              40: 120960, 72: 1120}))

    # Unique completion.
    completions = [tuple(c) for c in cert["completions"]]
    comp_ok = len(completions) == 3360
    seen_pairs = Counter()
    seen_triples = Counter()
    for n, m, t in completions:
        u, v = reps[n], reps[m]
        d = dot(u, v)
        if abs(d) != 4:
            comp_ok = False
            continue
        s = 1 if d > 0 else -1
        w = tuple(u[i] - s * v[i] for i in range(8))
        if pair_id.get(w) != t:
            comp_ok = False
        if masks[n] & masks[m] & ~masks[t]:
            comp_ok = False
        if (masks[n] & masks[m] & masks[t]).bit_count() != 72:
            comp_ok = False
        seen_pairs[tuple(sorted((n, m)))] += 1
        seen_triples[tuple(sorted((n, m, t)))] += 1
    check("completion formula w = u - sign(dot) v, block contains "
          "the 72-intersection", comp_ok)
    check("each dot-4 pair completed exactly once; 1120 triples",
          len(seen_pairs) == 3360
          and all(v == 1 for v in seen_pairs.values())
          and len(seen_triples) == 1120
          and all(v == 3 for v in seen_triples.values()))

    failed = [name for name, ok in CHECKS if not ok]
    print(f"{len(CHECKS) - len(failed)}/{len(CHECKS)} PASS")
    if failed:
        print("FAILED:", failed)
        return 1
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
