#!/usr/bin/env python3
"""
cpqr_seam4_y.py

Hypercharge via the left-right formula Y = 2*T3_R + (B-L), i.e.
  Y(f) = <f, w_R> + B-L(f),
where w_R is the SU(2)_R root (one A1 in the electroweak D2) and
B-L(f) = +1/3 (colour 3), -1/3 (colour 3-bar), -1/+1 (leptons).

The two D2s of the clean D2xD2 split each have two A1s, giving 4
candidates for w_R. For each, compute Y on the quarks (B-L unambiguous
there) and test the SM pattern per generation:
  Q_L: Y=1/3 (x6 per generation), u_R: 4/3 (x3), d_R: -2/3 (x3)
in colour 3, and the conjugate negatives in colour 3-bar.
A candidate passes if, per generation, those Y values appear with at
least the SM multiplicities among the quarks of that generation.
"""
import itertools
import json
import numpy as np
from collections import Counter, defaultdict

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
    d4 = sorted(d4set)
    d4roots = sing[d4]
    m = len(d4)
    Gd = d4roots @ d4roots.T

    def neg_idx(v):
        for k in range(m):
            if np.allclose(d4roots[k], -v):
                return k
        return None

    d2s = {}
    for p in range(m):
        for q in range(p + 1, m):
            if abs(Gd[p, q]) > 1e-9:
                continue
            np_ = neg_idx(d4roots[p])
            nq_ = neg_idx(d4roots[q])
            if np_ is None or nq_ is None:
                continue
            d2 = frozenset([p, q, np_, nq_])
            if len(d2) == 4:
                d2s[d2] = (p, q)
    clean = None
    for A, B in itertools.combinations(sorted(d2s.keys()), 2):
        if A & B:
            continue
        if any(abs(Gd[x, y]) > 1e-9 for x in A for y in B):
            continue
        rest = set(range(m)) - set(A) - set(B)
        if len(rest) != 16:
            continue
        if not all(any(abs(Gd[k, x]) > 1e-9 for x in A) and
                   any(abs(Gd[k, y]) > 1e-9 for y in B) for k in rest):
            continue
        shA = set(int(sh[sing_idx[d4[i]]]) for i in A)
        shB = set(int(sh[sing_idx[d4[i]]]) for i in B)
        if len(shA) == 1 and len(shB) == 1 and shA != shB:
            clean = (A, B)
            break
    A, B = clean

    def d2_simples(D):
        for p, q in itertools.combinations(sorted(D), 2):
            if abs(Gd[p, q]) < 1e-9:
                return [d4roots[p], d4roots[q]]
        return None

    sA = d2_simples(A)
    sB = d2_simples(B)
    print(f"D2a (r=0.8507) A1 roots: {[np.round(v,1).tolist() for v in sA]}")
    print(f"D2b (r=1.203) A1 roots: {[np.round(v,1).tolist() for v in sB]}")
    # generations from the label table
    tab = json.load(open('cpqr_seam4_labels.json'))
    gen_of = {i: tab[i]['generation'] for i in range(240)}
    # B-L for quarks (unambiguous)
    def bl(idx):
        if cls[idx] == '3':
            return 1.0 / 3.0
        if cls[idx] == '3b':
            return -1.0 / 3.0
        return None
    candidates = [('D2a-A1_1', sA[0]), ('D2a-A1_2', sA[1]),
                  ('D2b-A1_1', sB[0]), ('D2b-A1_2', sB[1])]
    for name, wR in candidates:
        # Y on quarks
        per_gen = defaultdict(Counter)
        for idx in range(240):
            if cls[idx] not in ('3', '3b'):
                continue
            g = gen_of[idx]
            if g is None:
                continue  # xPhi (no generation) -- skip for SM test
            yv = round(float(roots[idx] @ wR) + bl(idx), 4)
            per_gen[(g, cls[idx])][yv] += 1
        # test per generation
        ok_all = True
        detail = {}
        for g in ('8a', '8b', '8c'):
            q = per_gen[(g, '3')]
            qb = per_gen[(g, '3b')]
            ok = (q.get(round(1 / 3, 4), 0) >= 6 and q.get(round(4 / 3, 4), 0) >= 3
                  and q.get(round(-2 / 3, 4), 0) >= 3
                  and qb.get(round(-1 / 3, 4), 0) >= 6
                  and qb.get(round(-4 / 3, 4), 0) >= 3
                  and qb.get(round(2 / 3, 4), 0) >= 3)
            ok_all = ok_all and ok
            detail[g] = (dict(sorted(q.items())), dict(sorted(qb.items())), ok)
        print(f"\n{name} w_R={np.round(wR,1).tolist()}: SM quark pattern "
              f"{'PASS' if ok_all else 'no'}")
        for g in ('8a', '8b', '8c'):
            q, qb, ok = detail[g]
            print(f"  gen {g} ok={ok}: 3 -> {q} ; 3b -> {qb}")


if __name__ == '__main__':
    main()
