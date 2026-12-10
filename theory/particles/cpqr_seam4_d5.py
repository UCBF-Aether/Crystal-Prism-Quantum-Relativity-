#!/usr/bin/env python3
"""
cpqr_seam4_d5.py

Follow-up to cpqr_seam4_labels.py (full label table; xPhi are the only
D4-singlet fermions; no D4-singlet lepton).

Next: hypercharge. The E6 route to it is E6 -> SO(10) (D5) -> SU(5) (A4)
-> SU(3) x SU(2) x U(1)_Y. The hypercharge is the u(1) inside SU(5)
that commutes with colour SU(3) and weak SU(2).

Step 1 here: find the D5 (SO(10), 40 roots, rank 5) inside the 72 E6
singlets, by extending the best D4. D5 = D4 + one node attached to a
D4 outer node (chain extension). For each candidate extension, generate
the root system and check it has 40 roots; report shell distributions
and whether the D5 contains the colour A2's commutant structure cleanly.
"""
import itertools
import numpy as np
from collections import Counter

exec(open('cpqr_seam4_our_strategy.py').read().split('\ndef main():')[0])
exec(open('cpqr_seam4_d4.py').read().split('\ndef main():')[0])


def gen_roots(simples, allowed):
    """Close simples under reflections; keep only roots in `allowed`
    (a set of root-indices into the ambient array). Returns the set."""
    S = simples
    idx_of = {tuple(np.round(v, 9)): i for i, v in enumerate(allowed)}
    roots = {tuple(np.round(v, 9)) for v in S}
    changed = True
    while changed:
        changed = False
        for v in list(roots):
            vv = np.array(v)
            for a in S:
                ip = float(vv @ a)
                if abs(ip) > 1e-9:
                    w = vv - ip * a
                    key = tuple(np.round(w, 9))
                    if key not in roots and key in idx_of:
                        roots.add(key)
                        changed = True
    return {idx_of[k] for k in roots}


def main():
    roots = standard_e8_roots()
    sh, radii, r = shell_index(roots)
    members = [0, 3, 5, 6, 28, 31]
    a = b = None
    for i, j in itertools.combinations(members, 2):
        if abs(float(roots[i] @ roots[j]) + 1) < 1e-9:
            a, b = roots[i], roots[j]
            break
    cls = classify(roots, a, b)
    sing_idx = np.where(cls == '1')[0]
    sing = roots[sing_idx]
    G = sing @ sing.T
    n = len(sing)
    neg = [set(np.where(np.abs(G[i] + 1) < 1e-9)[0].tolist()) for i in range(n)]
    # best D4
    best = None
    for c in range(n):
        for trio in itertools.combinations(sorted(neg[c]), 3):
            if any(abs(G[x, y]) > 1e-9 for x, y in itertools.combinations(trio, 2)):
                continue
            d4 = d4_from_simples(sing, (c,) + trio)
            if len(d4) != 24:
                continue
            if sorted(Counter(int(sh[sing_idx[i]]) for i in d4).items()) == [(6, 12), (10, 12)]:
                best = ((c,) + trio, d4)
                break
        if best:
            break
    simples_idx, d4set = best
    simples = sing[list(simples_idx)]
    c, o1, o2, o3 = simples_idx
    print(f"best D4 simples: central={c} outers={o1},{o2},{o3}")
    # extend: find singlet x not in D4 with <x, oi>=-1 for exactly one
    # outer oi and <x, others>=0
    d4l = list(d4set)
    found = []
    for x in range(n):
        if x in d4set:
            continue
        ips = {s: int(round(float(sing[x] @ sing[s]))) for s in simples_idx}
        # must be -1 on exactly one outer, 0 on central and other outers
        neg_outers = [s for s in (o1, o2, o3) if ips[s] == -1]
        if len(neg_outers) == 1 and ips[c] == 0 and all(
                ips[s] == 0 for s in (o1, o2, o3) if s != neg_outers[0]):
            found.append((x, neg_outers[0], tuple(sorted(ips.values()))))
    print(f"candidate D5 extensions: {len(found)}")
    # generate each D5 and check 40 roots
    d5s = {}
    for x, attach, _ in found:
        new_simples = np.vstack([simples, sing[x]])
        d5 = gen_roots(new_simples, sing)
        if len(d5) == 40:
            d5s.setdefault(frozenset(d5), (x, attach))
    print(f"D5 subsystems (40 roots) extending the best D4: {len(d5s)}")
    for d5, (x, attach) in d5s.items():
        dist = sorted(Counter(int(sh[sing_idx[i]]) for i in d5).items())
        print(f"  attach to outer {attach} via singlet {x} (shell "
              f"{int(sh[sing_idx[x]])}, r={round(float(radii[int(sh[sing_idx[x]])]),4)}):"
              f" shells {dist}")
        # the 32 roots outside the D5 (72-40) are the E6/D5 coset
        rest = set(range(n)) - set(d5)
        print(f"     outside D5: {len(rest)} roots, shells "
              f"{sorted(Counter(int(sh[sing_idx[i]]) for i in rest).items())}")


if __name__ == '__main__':
    main()
