#!/usr/bin/env python3
"""Crew 6054: A1xE7 global census certificate generator.

Roots built as D8 roots (+-2,+-2,0...) plus even-parity spinor roots
(+-1,...) in x2-scaled coordinates (norm^2 = 8).
"""
import itertools
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def build_roots():
    roots = []
    for i, j in itertools.combinations(range(8), 2):
        for si in (2, -2):
            for sj in (2, -2):
                v = [0] * 8
                v[i] = si
                v[j] = sj
                roots.append(tuple(v))
    for signs in itertools.product((1, -1), repeat=8):
        if sum(1 for s in signs if s < 0) % 2 == 0:
            roots.append(signs)
    return roots


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def main():
    roots = build_roots()
    assert len(roots) == 240
    idx = {r: i for i, r in enumerate(roots)}

    # Antipodal pairs, canonical representative = first seen.
    reps = []
    seen = set()
    for r in roots:
        if r in seen:
            continue
        seen.add(r)
        seen.add(tuple(-x for x in r))
        reps.append(r)
    assert len(reps) == 120

    blocks = []
    masks = []
    for u in reps:
        members = [i for i, r in enumerate(roots) if dot(r, u) == 0]
        blocks.append(members)
        m = 0
        for i in members:
            m |= 1 << i
        masks.append(m)

    # Adjacency by |dot| = 4 for component analysis.
    adj = [0] * 240
    for i in range(240):
        for j in range(240):
            if abs(dot(roots[i], roots[j])) == 4:
                adj[i] |= 1 << j

    def components(mask):
        out = []
        while mask:
            seed = mask & -mask
            comp = seed
            frontier = seed
            while frontier:
                nb = 0
                f = frontier
                while f:
                    bit = f & -f
                    nb |= adj[bit.bit_length() - 1]
                    f ^= bit
                frontier = nb & mask & ~comp
                comp |= frontier
            out.append(comp.bit_count())
            mask &= ~comp
        return sorted(out)

    # B1 data
    block_sizes = Counter(len(b) for b in blocks)
    distinct = len(set(masks))
    orth_to_block = []
    outside_dots = Counter()
    for u, members in zip(reps, blocks):
        orth = [i for i, r in enumerate(roots)
                if all(dot(r, roots[k]) == 0 for k in members)]
        orth_to_block.append(sorted(orth))
        member_set = set(members)
        for i, r in enumerate(roots):
            if i not in member_set:
                outside_dots[dot(r, u)] += 1
    outside_dots = {str(k): v // 120 for k, v in sorted(outside_dots.items())}

    # B3 pair census
    pair_census = Counter()
    per_block = Counter()
    for (u, a), (v, b) in itertools.combinations(zip(reps, masks), 2):
        inter = a & b
        key = (abs(dot(u, v)), inter.bit_count(),
               tuple(components(inter)))
        pair_census[key] += 1
    for n, (u, a) in enumerate(zip(reps, masks)):
        kinds = Counter()
        for m, (v, b) in enumerate(zip(reps, masks)):
            if m == n:
                continue
            kinds[(abs(dot(u, v)), (a & b).bit_count())] += 1
        per_block[tuple(sorted(kinds.items()))] += 1

    # B4 incidence
    incidence = Counter()
    for members in blocks:
        for i in members:
            incidence[i] += 1
    root_incidence = Counter(incidence.values())
    coinc = Counter()
    for a, b in itertools.combinations(range(240), 2):
        together = sum(1 for m in masks if (m >> a) & 1 and (m >> b) & 1)
        coinc[(dot(roots[a], roots[b]), together)] += 1

    # B5 triple census
    triple_census = Counter()
    for (u, a), (v, b), (w, c) in itertools.combinations(
            zip(reps, masks), 3):
        inter = a & b & c
        key = (tuple(sorted((abs(dot(u, v)), abs(dot(u, w)),
                             abs(dot(v, w))))),
               inter.bit_count(), tuple(components(inter)))
        triple_census[key] += 1

    # B6 unique completion
    pair_id = {}
    for n, u in enumerate(reps):
        pair_id[u] = n
        pair_id[tuple(-x for x in u)] = n
    completions = []
    for (u, a), (v, b) in itertools.combinations(zip(reps, masks), 2):
        d = dot(u, v)
        if abs(d) != 4:
            continue
        s = 1 if d > 0 else -1
        w = tuple(u[i] - s * v[i] for i in range(8))
        assert w in idx
        third = pair_id[w]
        completions.append([pair_id[u], pair_id[v], third])

    cert = {
        "crew": 6054,
        "title": "A1xE7 global census inside E8",
        "coordinates": "x2-scaled, norm^2=8, unscaled dot = scaled/4",
        "roots": [list(r) for r in roots],
        "representatives": [list(u) for u in reps],
        "blocks": blocks,
        "block_sizes": {str(k): v for k, v in sorted(block_sizes.items())},
        "distinct_blocks": distinct,
        "orthogonal_to_block": orth_to_block,
        "outside_dots_per_block": outside_dots,
        "pair_census": [
            {"abs_dot": k[0], "intersection": k[1],
             "components": list(k[2]), "count": v}
            for k, v in sorted(pair_census.items())
        ],
        "per_block_pair_kinds": [
            {"kinds": [[list(k), v] for k, v in kinds], "blocks": n}
            for kinds, n in sorted(per_block.items())
        ],
        "root_incidence": {str(k): v for k, v in sorted(root_incidence.items())},
        "root_pair_coincidence": [
            {"dot": k[0], "together": k[1], "count": v}
            for k, v in sorted(coinc.items())
        ],
        "triple_census": [
            {"abs_dots": list(k[0]), "intersection": k[1],
             "components": list(k[2]), "count": v}
            for k, v in sorted(triple_census.items())
        ],
        "completions": completions,
    }
    text = json.dumps(cert, indent=1, sort_keys=True) + "\n"
    (HERE / "certificate.json").write_text(text)
    print(f"certificate.json {len(text)} bytes")
    print("blocks", distinct, dict(block_sizes))
    print("pairs", [(k, v) for k, v in sorted(pair_census.items())])
    print("triples", sum(triple_census.values()),
          [(k, v) for k, v in sorted(triple_census.items())])
    print("completions", len(completions))


if __name__ == "__main__":
    main()
