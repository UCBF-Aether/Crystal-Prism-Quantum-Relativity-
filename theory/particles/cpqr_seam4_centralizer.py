#!/usr/bin/env python3
"""
cpqr_seam4_centralizer.py

Follow-up to cpqr_seam4_our_strategy.py (colour solved in our basis:
8 A2s in 2 families pass shell-grouping exactly).

Next steps:
  1. Two families: gluons at r=0.7435 vs r=1.203. Are they the same
     colour embedding up to symmetry, or genuinely different? (A5 preserves
     shell radii, so different gluon shells => NOT conjugate under A5.)
  2. Centralizer of a passing A2: the 72 colour singlets. What root system
     do they form? E6 (72 roots) would be the standard A2 centralizer;
     F4 x U(1) (48 roots) would be Lisi's G2-type colour. Identify via
     the Dynkin diagram of the singlets.
  3. Where do the singlets sit in the shells? (Do the 72 singlets group
     into electroweak/gravity-sized chunks per shell?)
"""
import itertools
import numpy as np
from collections import Counter, defaultdict

exec(open('cpqr_seam4_our_strategy.py').read().split('def main')[0])


def dynkin_components(roots):
    """Connected components of the graph where roots join if <r,s> = -1.
    Returns list of (size, adjacency) per component."""
    n = len(roots)
    gram = roots @ roots.T
    adj = defaultdict(set)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(gram[i, j] + 1) < 1e-9:
                adj[i].add(j)
                adj[j].add(i)
    seen = set()
    comps = []
    for i in range(n):
        if i in seen:
            continue
        stack = [i]
        comp = set()
        while stack:
            u = stack.pop()
            if u in comp:
                continue
            comp.add(u)
            seen.add(u)
            stack.extend(adj[u] - comp)
        comps.append(sorted(comp))
    return comps, adj


def diagram_type(comp, adj, roots):
    """Crude type id for a component: number of nodes, max degree, and
    whether it is a simple chain / has a branch point."""
    degs = {u: len([v for v in adj[u] if v in set(comp)]) for u in comp}
    branches = [u for u, d in degs.items() if d >= 3]
    return len(comp), max(degs.values()), len(branches)


def main():
    roots = standard_e8_roots()
    sh, radii, r = shell_index(roots)
    a2s = find_a2_subsystems(roots)
    passing = []
    for members, (i, j, k) in a2s.items():
        a, b = roots[i], roots[j]
        cls = classify(roots, a, b)
        bad = 0
        for s in range(len(radii)):
            c3 = int(np.sum((sh == s) & (cls == '3')))
            c3b = int(np.sum((sh == s) & (cls == '3b')))
            bad += (c3 % 3 != 0) + (c3b % 3 != 0)
        adj_shells = len(set(sh[cls == 'adj'].tolist()))
        if bad == 0 and adj_shells == 1:
            passing.append((sorted(members), i, j))
    print(f"passing A2s: {len(passing)}")
    # representatives: one from each gluon-shell family
    reps = {}
    for members, i, j in passing:
        a, b = roots[i], roots[j]
        cls = classify(roots, a, b)
        gshell = round(float(radii[int(sh[cls == 'adj'][0])]), 4)
        reps.setdefault(gshell, (members, i, j))
    for gshell, (members, i, j) in sorted(reps.items()):
        a, b = roots[i], roots[j]
        cls = classify(roots, a, b)
        sing = roots[cls == '1']
        print(f"\n=== family gluons at r={gshell}  A2 roots={members} ===")
        print(f"singlets: {len(sing)}")
        comps, adj = dynkin_components(sing)
        print(f"centralizer components: {len(comps)}")
        for comp in comps:
            n, maxd, nb = diagram_type(comp, adj, sing)
            print(f"   component: {n} roots, max degree {maxd}, "
                  f"branch points {nb}")
        # singlet counts per shell
        print("   singlets per shell:")
        for s in range(len(radii)):
            c = int(np.sum((sh == s) & (cls == '1')))
            if c:
                print(f"     r={round(float(radii[s]),4)}: {c}")
        # gluon roots themselves
        print("   gluon roots (adjoint):")
        for g in roots[cls == 'adj']:
            print(f"     {np.array2string(g, precision=1, suppress_small=True)}"
                  f"  r={round(float(np.linalg.norm(np.array([(g[0]+PHI*g[4])/D,(g[1]+PHI*g[5])/D,(g[2]+PHI*g[6])/D]))),4)}")
    # Are the two families' A2s conjugate under the FULL Weyl group?
    # Cheap invariant: the multiset of inner products of the A2 roots with
    # all 240 roots is the same for every A2 (all A2s are Weyl-conjugate in
    # E8), so instead report the gluon-shell radii as the distinguishing
    # invariant relative to our projection.
    print("\nGluon-shell radii across passing A2s:",
          sorted(set(round(float(radii[int(sh[classify(roots, roots[i], roots[j]) == 'adj'][0])]), 4)
                      for _, i, j in passing)))


if __name__ == '__main__':
    main()
