#!/usr/bin/env python3
"""
cpqr_seam4_hypercharge.py

Follow-up to cpqr_seam4_su5.py (all 12 D4 A1s admit an SU(5) with our
colour A2 -- A4 existence does NOT pick the weak SU(2)).

Discriminator: hypercharge. For each candidate (w, SU(5)=A4), the
hypercharge generator Y is the Cartan vector in span(A4 simples)
orthogonal to the colour simples (a,b) and to w. Y(f) = <f, Y> for a
fermion root f. SM pattern (Q = T3 + Y/2), per generation:
  colour-3, weak-doublet (Q_L):        Y = +1/3   (one value)
  colour-3, weak-singlet:               Y = +4/3 (u_R) and -2/3 (d_R)
  colour-1, weak-doublet (L_L):         Y = -1     (one value)
  colour-1, weak-singlet:               Y = -2 (e_R) and 0 (nu_R)
Test: normalise so the colour-3 weak-doublet Y is 1/3; then the
colour-3 weak-singlets must be exactly {4/3, -2/3}, the colour-1
weak-doublet must be -1, and the colour-1 weak-singlets must contain
-2 and 0. Report every (w, A4) that passes, and the best near-misses.
"""
import itertools
import numpy as np
from collections import Counter, defaultdict

exec(open('cpqr_seam4_our_strategy.py').read().split('\ndef main():')[0])
exec(open('cpqr_seam4_d4.py').read().split('\ndef main():')[0])
exec(open('cpqr_seam4_su5.py').read().split('\ndef main():')[0])


def null_vector(M):
    """One unit vector in the null space of M (rows = constraints)."""
    _, _, Vt = np.linalg.svd(M)
    return Vt[-1]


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
    # 12 A1 representatives (canonical sign)
    reps = []
    seen = set()
    for v in d4roots:
        nz = next(i for i, cc in enumerate(v) if abs(cc) > 1e-9)
        cv = v if v[nz] > 0 else -v
        key = tuple(np.round(cv, 9))
        if key in seen:
            continue
        seen.add(key)
        reps.append(cv)
    # fermion roots: quarks (3), antiquarks (3b), leptons (1, not D4 bosons)
    # use the label table roles via cls + D4 membership
    d4set_idx = set(int(sing_idx[i]) for i in d4set)
    fermions = []
    for idx, root in enumerate(roots):
        if cls[idx] == 'adj':
            continue
        if cls[idx] == '1' and idx in d4set_idx:
            continue  # D4 boson, not a fermion
        fermions.append(idx)
    print(f"fermion roots: {len(fermions)}")
    passes = []
    near = []
    for w in reps:
        # find A4s containing a,b,w (reuse su5 logic: try x)
        a4_list = []
        for x in roots:
            S = np.array([a, b, w, x])
            if len({tuple(np.round(v, 9)) for v in S}) < 4:
                continue
            if is_a4_chain(S) is None:
                continue
            gen = gen_roots_from_simples(S, roots)
            if len(gen) == 20:
                a4_list.append((S, frozenset(gen)))
        # dedupe A4s by root set
        uniq = {}
        for S, g in a4_list:
            uniq.setdefault(g, S)
        for g, S in uniq.items():
            # Y: in span(S), orthogonal to a, b, w
            # parametrize Y = S^T c; constraints (a,b,w) . Y = 0
            M = np.array([a, b, w]) @ S.T  # 3x4
            c = null_vector(M)
            Y = S.T @ c
            Y = Y / np.linalg.norm(Y)
            # Y values on fermions, grouped by (colour, weak label)
            groups = defaultdict(set)
            for idx in fermions:
                f = roots[idx]
                wl = int(round(float(f @ w)))
                yv = float(f @ Y)
                groups[(cls[idx], wl)].add(round(yv, 6))
            # normalise: colour-3 weak-doublet value -> 1/3
            qd = groups.get(('3', 1), set()) | groups.get(('3', -1), set())
            # weak doublet: wl = +-1 (both members same Y). Use wl=+1 group.
            qvals = groups.get(('3', 1), set())
            if len(qvals) != 1:
                near.append((w, 'Q doublet not single-valued', {k: sorted(v) for k, v in groups.items()}))
                continue
            qy = next(iter(qvals))
            if abs(qy) < 1e-9:
                continue
            scale = (1.0 / 3.0) / qy
            norm = {}
            for k, vs in groups.items():
                norm[k] = sorted(round(v * scale, 4) for v in vs)
            # checks
            ok = True
            msgs = []
            # colour-3 weak-singlet must be {4/3, -2/3}
            qs = norm.get(('3', 0), [])
            if sorted(qs) != [-0.6667, 1.3333]:
                ok = False
                msgs.append(f"quark singlets {qs} != [-2/3, 4/3]")
            # colour-1 weak-doublet must be {-1}
            ld = norm.get(('1', 1), [])
            if ld != [-1.0]:
                ok = False
                msgs.append(f"lepton doublet {ld} != [-1]")
            # colour-1 weak-singlet must contain -2 and 0
            ls = norm.get(('1', 0), [])
            if -2.0 not in ls or 0.0 not in ls:
                ok = False
                msgs.append(f"lepton singlets {ls} lack -2 or 0")
            # antiquarks mirror: 3b doublet -1/3, singlets {-4/3, 2/3}
            ad = norm.get(('3b', 1), [])
            if ad != [-0.3333]:
                ok = False
                msgs.append(f"antiquark doublet {ad} != [-1/3]")
            aqs = norm.get(('3b', 0), [])
            if sorted(aqs) != [-1.3333, 0.6667]:
                ok = False
                msgs.append(f"antiquark singlets {aqs} != [-4/3, 2/3]")
            if ok:
                passes.append((w, S, norm))
            else:
                near.append((w, '; '.join(msgs), norm))
    print(f"\nSU(5) candidates passing the SM hypercharge pattern: {len(passes)}")
    for w, S, norm in passes:
        print(f"  PASS w={np.round(w, 2)}")
        for k in sorted(norm):
            print(f"    {k}: {norm[k]}")
    print(f"\nnear-misses: {len(near)} (showing first 3)")
    for w, msg, norm in near[:3]:
        print(f"  w={np.round(w, 2)}: {msg}")
        for k in sorted(norm):
            print(f"    {k}: {norm[k]}")


if __name__ == '__main__':
    main()
