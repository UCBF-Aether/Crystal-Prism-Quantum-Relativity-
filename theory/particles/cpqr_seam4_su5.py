#!/usr/bin/env python3
"""
cpqr_seam4_su5.py

Follow-up to cpqr_seam4_d5.py (distinguished SO(10) D5 found).

The hypercharge lives in an SU(5) that contains OUR colour A2 and a
weak SU(2) (an A1 inside the D4). SU(5) = A4, 20 roots: 6 (colour) +
2 (weak) + 12 (X/Y bosons). Find all A4 simple-root 4-tuples that
include the colour simples (a,b) and one D4 A1 root w, generate the
A4, and check 20 roots. For each A4, compute the hypercharge generator:
the Cartan direction in the A4 span orthogonal to the colour A2 and
to w. Report which w's admit an A4, and the resulting Y values on a
few reference fermions (to be matched to SM in the next step).
"""
import itertools
import numpy as np
from collections import Counter

exec(open('cpqr_seam4_our_strategy.py').read().split('\ndef main():')[0])
exec(open('cpqr_seam4_d4.py').read().split('\ndef main():')[0])


def gen_roots_from_simples(simples, all_roots):
    idx_of = {tuple(np.round(v, 9)): i for i, v in enumerate(all_roots)}
    roots = {tuple(np.round(v, 9)) for v in simples}
    changed = True
    while changed:
        changed = False
        for v in list(roots):
            vv = np.array(v)
            for s in simples:
                ip = float(vv @ s)
                if abs(ip) > 1e-9:
                    w = vv - ip * s
                    key = tuple(np.round(w, 9))
                    if key not in roots and key in idx_of:
                        roots.add(key)
                        changed = True
    return {idx_of[k] for k in roots}


def is_a4_chain(S):
    """S: 4 roots. True if their Gram matrix is an A4 chain up to order."""
    G = S @ S.T
    # find an ordering that is a chain: adjacent -1, else 0
    for perm in itertools.permutations(range(4)):
        ok = True
        for i in range(4):
            for j in range(4):
                want = 2 if i == j else (-1 if abs(i - j) == 1 else 0)
                if abs(G[perm[i], perm[j]] - want) > 1e-9:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return perm
    return None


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
    d4roots = sing[sorted(d4set)]
    # A1s in the D4: one representative per {+-r} pair (canonical: first
    # nonzero coordinate positive). Do NOT key on abs() -- distinct A1s
    # can share an abs pattern.
    reps = []
    seen = set()
    for v in d4roots:
        # canonical sign: first nonzero coordinate positive
        nz = next(i for i, c in enumerate(v) if abs(c) > 1e-9)
        cv = v if v[nz] > 0 else -v
        key = tuple(np.round(cv, 9))
        if key in seen:
            continue
        seen.add(key)
        reps.append(cv)
    print(f"D4 A1 representatives: {len(reps)}")
    # For each w, find x such that (a,b,w,x) is an A4 chain (some order)
    # and the generated A4 has 20 roots.
    results = {}
    for w in reps:
        for x in roots:
            S = np.array([a, b, w, x])
            if len({tuple(np.round(v, 9)) for v in S}) < 4:
                continue
            perm = is_a4_chain(S)
            if perm is None:
                continue
            gen = gen_roots_from_simples(S, roots)
            if len(gen) == 20:
                # record by the A1 (canonical w) and the A4 root set
                key = tuple(np.round(w, 9))
                results.setdefault(key, set()).add(frozenset(gen))
    print(f"weak-A1 candidates admitting an A4 (SU(5)): {len(results)}")
    for key, a4s in results.items():
        print(f"  w={np.round(np.array(key), 2)}: {len(a4s)} distinct A4 root sets")
    # For the first A4 of each w, compute the hypercharge direction:
    # Cartan vector in span(A4 simples) orthogonal to a, b, w.
    # Y is the vector y with <y,a>=<y,b>=<y,w>=0, y in span(simples).
    # Then report Y (up to scale) on the fermions is deferred; here just
    # report the count and the shell distribution of the A4 roots.
    for key, a4s in results.items():
        a4 = sorted(next(iter(a4s)))
        dist = sorted(Counter(int(sh[i]) for i in a4).items())
        print(f"  w A4 shells: {dist}")


if __name__ == '__main__':
    main()
