#!/usr/bin/env python3
"""
cpqr_seam4_d4.py

Follow-up to cpqr_seam4_our_strategy.py + cpqr_seam4_centralizer.py.

State: colour SU(3) solved in our basis (E6 x SU(3) route). Centralizer
is E6 (72 singlets, rank 6). The 24 singlets at r=0.8507 have rank 5,
NOT the graviweak D4 as a standalone set.

Next: find the graviweak D4 = so(7,1) inside the E6 centralizer (the 72
singlets). D4 has 24 roots, rank 4, simply laced. Its simple roots are
4 roots whose Gram matrix is the D4 Cartan matrix: one central root with
inner product -1 against each of the other three, the three outer roots
mutually orthogonal.

For each D4 found, report:
  * its 24 roots and their shell distribution
  * the remaining 48 singlets (the leptons) and their shell distribution
  * whether the 48 leptons split into 3 groups of 16 (generations) that
    respect the shells

A distinguished D4 is one whose 24 roots and whose 48 leftover singlets
both group cleanly by shell.
"""
import itertools
import numpy as np
from collections import Counter

exec(open('cpqr_seam4_our_strategy.py').read().split('def main')[0])


def d4_from_simples(sing, simples):
    """Given 4 simple roots (indices into sing), generate the full D4 root
    system (24 roots) by closing under reflections, then return the set of
    singlet-indices in it."""
    S = sing[list(simples)]
    # generate the root system: start with simples, repeatedly reflect
    # (reflection of root r in simple root a: r - <r,a> a, since |a|^2=2)
    roots = {tuple(np.round(v, 9)) for v in S}
    # map from rounded tuple to singlet index
    idx_of = {}
    for i, v in enumerate(sing):
        idx_of[tuple(np.round(v, 9))] = i
    changed = True
    while changed:
        changed = False
        cur = list(roots)
        for v in cur:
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
    # family 1 passing A2 [0,3,5,6,28,31]
    members = [0, 3, 5, 6, 28, 31]
    a = b = None
    for i, j in itertools.combinations(members, 2):
        if abs(float(roots[i] @ roots[j]) + 1) < 1e-9:
            a, b = roots[i], roots[j]
            break
    cls = classify(roots, a, b)
    sing_idx = np.where(cls == '1')[0]
    sing = roots[sing_idx]
    print(f"singlets: {len(sing)}")
    G = sing @ sing.T
    # find D4 simple-root 4-tuples: central c, outers o1,o2,o3 with
    # <c,oi>=-1, <oi,oj>=0 for i!=j
    n = len(sing)
    # adjacency: -1 neighbours
    neg = [set(np.where(np.abs(G[i] + 1) < 1e-9)[0].tolist()) for i in range(n)]
    d4s = []
    for c in range(n):
        nbrs = sorted(neg[c])
        # choose 3 mutually orthogonal neighbours of c
        for trio in itertools.combinations(nbrs, 3):
            ok = True
            for x, y in itertools.combinations(trio, 2):
                if abs(G[x, y]) > 1e-9:
                    ok = False
                    break
            if not ok:
                continue
            simples = (c,) + trio
            d4 = d4_from_simples(sing, simples)
            if len(d4) == 24:
                d4s.append((simples, frozenset(d4)))
    # dedupe by the root set
    uniq = {}
    for simples, d4 in d4s:
        uniq.setdefault(d4, simples)
    print(f"D4 subsystems in singlets: {len(uniq)}")
    # score each: shell distribution of its 24 roots + of the leftover 48
    scored = []
    for d4, simples in uniq.items():
        d4 = set(d4)
        rest = set(range(n)) - d4
        # shell counts for the D4 roots (in global shell index)
        d4_shells = Counter(int(sh[sing_idx[i]]) for i in d4)
        rest_shells = Counter(int(sh[sing_idx[i]]) for i in rest)
        # how many shells does the D4 span? fewer = more concentrated
        scored.append((len(d4_shells), sorted(d4_shells.items()),
                       sorted(rest_shells.items()), simples))
    scored.sort(key=lambda t: t[0])
    print("\nD4s by number of shells spanned (fewest first), top 10:")
    for ns, ds, rs, simples in scored[:10]:
        print(f"  D4 spans {ns} shells: {ds}")
        print(f"     leftover 48 per shell: {rs}")
    print(f"\nTotal D4s: {len(scored)}; spanning-shell count distribution:",
          dict(sorted(Counter(s[0] for s in scored).items())))


if __name__ == '__main__':
    main()
