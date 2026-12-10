#!/usr/bin/env python3
"""
cpqr_seam4_d2.py

Follow-up to cpqr_seam4_triality.py (triality generations confirmed:
48 leptons = 2 x (8_V + 8_S+ + 8_S-)).

Next: individual labels. Inside the best D4 (graviweak, 24 roots), the
roots decompose as:
  D4 = D2_G x D2_ew  +  (4,4)
  4 roots (gravity so(3,1)) + 4 roots (electroweak su(2)_L x su(2)_R)
  + 16 roots (frame-Higgs ephi, the (4,4) weights).

Find all D2 x D2 decompositions of the best D4: pairs of orthogonal D2
subsystems (each 4 roots {+-a, +-b}, <a,b>=0) such that the remaining
16 roots are all charged under both D2s (nonzero inner product with
each). Report each decomposition's shell distribution for the two D2s
and the 16 frame-Higgs, and how the two D2s act on the fermions
(their Dynkin labels on the 48 leptons + 162 quarks).
"""
import itertools
import numpy as np
from collections import Counter

exec(open('cpqr_seam4_our_strategy.py').read().split('\ndef main():')[0])
exec(open('cpqr_seam4_d4.py').read().split('\ndef main():')[0])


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
    # best D4: spans shells 6 and 10 (12+12)
    best = None
    for c in range(n):
        for trio in itertools.combinations(sorted(neg[c]), 3):
            if any(abs(G[x, y]) > 1e-9 for x, y in itertools.combinations(trio, 2)):
                continue
            simples_idx = (c,) + trio
            d4 = d4_from_simples(sing, simples_idx)
            if len(d4) != 24:
                continue
            dist = Counter(int(sh[sing_idx[i]]) for i in d4)
            if sorted(dist.items()) == [(6, 12), (10, 12)]:
                best = (simples_idx, d4)
                break
        if best:
            break
    assert best
    simples_idx, d4set = best
    d4 = sorted(d4set)
    d4roots = sing[d4]
    print(f"best D4: {len(d4)} roots")
    # D2 subsystems inside the D4: 4 roots {+-a, +-b}, <a,b>=0
    # index into d4 list
    m = len(d4)
    Gd = d4roots @ d4roots.T
    # find all unordered pairs (p,q) in d4 with <p,q>=0, then D2 = {+-p,+-q}
    d2s = {}
    for p in range(m):
        for q in range(p + 1, m):
            if abs(Gd[p, q]) > 1e-9:
                continue
            # find -p, -q in d4
            def neg_idx(v):
                for k in range(m):
                    if np.allclose(d4roots[k], -v):
                        return k
                return None
            np_ = neg_idx(d4roots[p])
            nq_ = neg_idx(d4roots[q])
            if np_ is None or nq_ is None:
                continue
            d2 = frozenset([p, q, np_, nq_])
            if len(d2) == 4:
                d2s[d2] = (p, q)
    print(f"D2 subsystems in the D4: {len(d2s)}")
    # pairs of D2s that are mutually orthogonal and leave 16 roots,
    # all charged under both D2s
    decomps = []
    d2list = sorted(d2s.keys())
    for A, B in itertools.combinations(d2list, 2):
        if A & B:
            continue
        # mutually orthogonal?
        ok = True
        for x in A:
            for y in B:
                if abs(Gd[x, y]) > 1e-9:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        rest = set(range(m)) - set(A) - set(B)
        if len(rest) != 16:
            continue
        # every rest root charged under both D2s (nonzero ip with some
        # root of each D2)
        charged = True
        for k in rest:
            cA = any(abs(Gd[k, x]) > 1e-9 for x in A)
            cB = any(abs(Gd[k, y]) > 1e-9 for y in B)
            if not (cA and cB):
                charged = False
                break
        if not charged:
            continue
        decomps.append((A, B, rest))
    print(f"D2 x D2 decompositions (frame-Higgs charged under both): {len(decomps)}")
    for A, B, rest in decomps:
        def shells(idxs):
            return sorted(Counter(int(sh[sing_idx[d4[i]]]) for i in idxs).items())
        print(f"\n  D2a shells: {shells(A)}   D2b shells: {shells(B)}"
              f"   frame-Higgs(16) shells: {shells(rest)}")
        # radii for readability
        def rad(idxs):
            return sorted(set(round(float(radii[int(sh[sing_idx[d4[i]]])]), 4) for i in idxs))
        print(f"    D2a radii: {rad(A)}  D2b radii: {rad(B)}"
              f"  frame-Higgs radii: {rad(rest)}")


if __name__ == '__main__':
    main()
