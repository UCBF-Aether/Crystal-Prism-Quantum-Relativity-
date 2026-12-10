#!/usr/bin/env python3
"""
cpqr_seam4_our_strategy.py

Cory 2026-12-09 19:59: "maybe our version can solve it using his strategy"

Lisi's STRATEGY (not his coordinates): decompose E8 under a subgroup and
read the particle multiplets off the decomposition. The coordinate
alignment (his quantum numbers -> our standard basis) is blocked on the
metric (residual 0.727, scale-invariant). But our version can run the
strategy in our own basis, where our 240 roots are exact:

  * Our E8 roots are known exactly in the standard basis.
  * Lisi's colour SU(3) is an A2 root subsystem (6 roots, all length^2=2,
    so it DOES live inside our roots -- unlike F4/G2 short roots, which
    have length^2=1 and 2/3 and are weights, not roots).
  * For any A2, every E8 root gets a colour weight (a,b) =
    (<r,alpha>, <r,beta>), classifying it as singlet / 3 / 3-bar / adjoint.
  * NECESSARY condition for shells to group by colour multiplets: the
    number of colour-3 roots (and of 3-bar roots) in EACH shell must be a
    multiple of 3 -- a whole 3 contributes its 3 roots to one shell.

Test: enumerate every A2 subsystem of our E8, and check the divisibility
condition. If some A2 passes cleanly, it is a candidate colour SU(3)
identified by OUR shells (not by importing Lisi's coordinates). If none
passes, the shells do not group by colour for any A2, and Lisi's strategy
does not transfer that way.
"""
import itertools
import numpy as np
from fractions import Fraction

PHI = (1 + np.sqrt(5)) / 2
D = np.sqrt(2 + PHI)


def standard_e8_roots():
    """240 standard E8 roots: 112 D8 + 128 spinors."""
    roots = []
    # D8: (+-1,+-1,0,0,0,0,0,0) all perms
    for i, j in itertools.combinations(range(8), 2):
        for si in (1, -1):
            for sj in (1, -1):
                v = np.zeros(8)
                v[i] = si
                v[j] = sj
                roots.append(v)
    # spinors: (+-1/2,...) even # of minus signs
    for signs in itertools.product((1, -1), repeat=8):
        if sum(1 for s in signs if s < 0) % 2 == 0:
            roots.append(np.array(signs, dtype=float) / 2)
    return np.array(roots)


def shell_index(roots):
    """Icosahedral projection (Nov 19): (x0+phi x4, x1+phi x5, x2+phi x6)/d.
    Returns shell index per root (0..10) and the radii."""
    proj = np.column_stack([
        (roots[:, 0] + PHI * roots[:, 4]) / D,
        (roots[:, 1] + PHI * roots[:, 5]) / D,
        (roots[:, 2] + PHI * roots[:, 6]) / D,
    ])
    r = np.linalg.norm(proj, axis=1)
    radii = sorted(set(np.round(r, 10)))
    idx = np.array([radii.index(round(v, 10)) for v in r])
    return idx, radii, r


def find_a2_subsystems(roots):
    """All unique A2 subsystems: 6 roots {+-a, +-b, +-(a+b)} with
    <a,b> = -1, |a|^2 = |b|^2 = 2. Dedupe by frozenset of root indices."""
    n = len(roots)
    gram = roots @ roots.T
    seen = {}
    for i in range(n):
        # j with <i,j> = -1
        js = np.where(np.abs(gram[i] + 1) < 1e-9)[0]
        for j in js:
            if j <= i:
                continue
            a, b = roots[i], roots[j]
            s = a + b
            # find index of s (and -s) among roots
            k = None
            for kk in range(n):
                if np.allclose(roots[kk], s):
                    k = kk
                    break
            if k is None:
                continue
            # negatives: the unique roots equal to -a, -b, -s
            neg = []
            for v in (-a, -b, -s):
                idxs = np.where(np.max(np.abs(roots - v), axis=1) < 1e-9)[0]
                neg.append(int(idxs[0]))
            members = frozenset([i, int(j), k] + neg)
            if len(members) != 6:
                continue
            seen[members] = (i, int(j), k)
    return seen


def classify(roots, a, b):
    """Colour weight (a_w, b_w) = (<r,a>, <r,b>) for each root.
    3: {(1,0),(-1,1),(0,-1)} ; 3-bar: {(-1,0),(1,-1),(0,1)} ;
    adjoint: {(2,-1),(-1,2),(1,1),(-2,1),(1,-2),(-1,-1)} ; (0,0): singlet."""
    w = np.column_stack([roots @ a, roots @ b])
    w = np.round(w).astype(int)
    w3 = {(1, 0), (-1, 1), (0, -1)}
    w3b = {(-1, 0), (1, -1), (0, 1)}
    wadj = {(2, -1), (-1, 2), (1, 1), (-2, 1), (1, -2), (-1, -1)}
    cls = []
    for (x, y) in w:
        t = (int(x), int(y))
        if t == (0, 0):
            cls.append('1')
        elif t in w3:
            cls.append('3')
        elif t in w3b:
            cls.append('3b')
        elif t in wadj:
            cls.append('adj')
        else:
            cls.append('other')
    return np.array(cls)


def main():
    roots = standard_e8_roots()
    assert len(roots) == 240, len(roots)
    assert np.allclose(np.sum(roots ** 2, axis=1), 2.0)
    sh, radii, r = shell_index(roots)
    print(f"roots: {len(roots)}  shells: {len(radii)}")
    print("shell radii / mult:", [(round(float(x), 4), int(np.sum(sh == i)))
                                  for i, x in enumerate(radii)])
    a2s = find_a2_subsystems(roots)
    print(f"\nunique A2 subsystems: {len(a2s)}")
    # score each A2: does every shell have #3 and #3b divisible by 3?
    # and are the 6 adjoint roots in a single shell?
    results = []
    for members, (i, j, k) in a2s.items():
        a, b = roots[i], roots[j]
        cls = classify(roots, a, b)
        n3 = int(np.sum(cls == '3'))
        n3b = int(np.sum(cls == '3b'))
        nadj = int(np.sum(cls == 'adj'))
        nother = int(np.sum(cls == 'other'))
        # per-shell divisibility
        bad = 0
        worst = 0
        for s in range(len(radii)):
            c3 = int(np.sum((sh == s) & (cls == '3')))
            c3b = int(np.sum((sh == s) & (cls == '3b')))
            bad += (c3 % 3 != 0) + (c3b % 3 != 0)
            worst = max(worst, c3 % 3, c3b % 3)
        adj_shells = len(set(sh[cls == 'adj'].tolist()))
        results.append(dict(members=sorted(members), bad=bad, worst=worst,
                            n3=n3, n3b=n3b, nadj=nadj, nother=nother,
                            adj_shells=adj_shells))
    # distribution of the divisibility-failure count
    from collections import Counter
    print("bad-shell count distribution (0 = passes divisibility):",
          dict(sorted(Counter(r['bad'] for r in results).items())))
    print("adjoint-roots-in-one-shell distribution:",
          dict(sorted(Counter(r['adj_shells'] for r in results).items())))
    print("n3 / n3b / nadj / nother across A2s:",
          set((r['n3'], r['n3b'], r['nadj'], r['nother']) for r in results))
    best = sorted(results, key=lambda d: (d['bad'], d['adj_shells']))[:5]
    print("\nbest A2s (fewest bad shells, then fewest adjoint shells):")
    for d in best:
        print(f"  bad={d['bad']} adj_shells={d['adj_shells']} "
              f"n3={d['n3']} n3b={d['n3b']} nadj={d['nadj']} other={d['nother']} "
              f"roots={d['members']}")
    n_pass = sum(1 for d in results if d['bad'] == 0)
    print(f"\nA2s passing divisibility (bad=0): {n_pass} / {len(results)}")
    n_pass1 = sum(1 for d in results if d['bad'] == 0 and d['adj_shells'] == 1)
    print(f"A2s passing divisibility AND adjoint-in-one-shell: {n_pass1}")


if __name__ == '__main__':
    main()
