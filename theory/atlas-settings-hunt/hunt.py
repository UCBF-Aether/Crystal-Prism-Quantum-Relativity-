#!/usr/bin/env python3
"""Crew 6085 Atlas numbers hunt. Grammar/atoms/targets fixed in PREREG.md.
Dependency: numpy, mpmath. Deterministic seed 6085."""
import json, math, itertools
import numpy as np
from atoms import ATOMS, ENTROPY_H, TARGETS_DISCOVERY, TARGETS_HOLDOUT

rng = np.random.default_rng(6085)
VALS = np.array([a for a, _ in ATOMS], dtype=float)
LABELS = {a: l for a, l in ATOMS}
N = len(VALS)

# ratio table
RA, RB = np.meshgrid(VALS, VALS, indexing="ij")
RATIOS = (RA / RB).ravel()
RATIO_EXPR = [(int(a), int(b)) for a in VALS for b in VALS]
ORDER = np.argsort(RATIOS)
SR = RATIOS[ORDER]           # sorted ratios
SR_EXPR = [RATIO_EXPR[i] for i in ORDER]
AAB = (RA / (RA + RB)).ravel()  # a/(a+b)

CONSTS = {"pi": math.pi, "phi": (1 + math.sqrt(5)) / 2, "e": math.e,
          "sqrt2": math.sqrt(2), "sqrt3": math.sqrt(3), "ln2": math.log(2),
          "H": ENTROPY_H}
# T4 factors: at most two constant powers, exponents -2..2 excl 0
FACTORS = [(1.0, "", 0)]
names = ["pi", "phi", "e", "sqrt2", "sqrt3"]
for k in (1, 2):
    for combo in itertools.combinations(names, k):
        for exps in itertools.product((-2, -1, 1, 2), repeat=k):
            v = 1.0; s = ""
            for nm, ex in zip(combo, exps):
                v *= CONSTS[nm] ** ex
                s += f"*{nm}^{ex}"
            FACTORS.append((v, s, 2 * k))
FVALS = np.array([f[0] for f in FACTORS])


def best_in(values, target):
    i = int(np.argmin(np.abs(values - target)))
    return i, float(values[i])


def relerr(v, t):
    return abs(v - t) / abs(t)


def search(target, tiers=("T1", "T2", "T3", "T4")):
    out = {}
    if "T1" in tiers:
        i, v = best_in(RATIOS, target)
        a, b = RATIO_EXPR[i]
        out["T1"] = dict(expr=f"{a}/{b}", value=v, complexity=3,
                         trials=int(N * N))
    if "T2" in tiers:
        cands = []
        for nm, vals, cx in [("sqrt", np.sqrt(RATIOS), 4),
                             ("sq", RATIOS ** 2, 4),
                             ("1-", 1 - RATIOS, 4), ("1+", 1 + RATIOS, 4)]:
            i, v = best_in(vals, target)
            a, b = RATIO_EXPR[i]
            e = {"sqrt": f"sqrt({a}/{b})", "sq": f"({a}/{b})^2",
                 "1-": f"1-{a}/{b}", "1+": f"1+{a}/{b}"}[nm]
            cands.append((relerr(v, target), e, v, cx))
        i, v = best_in(AAB, target)
        a, b = RATIO_EXPR[i]
        cands.append((relerr(v, target), f"{a}/({a}+{b})", v, 5))
        cands.sort()
        _, e, v, cx = cands[0]
        out["T2"] = dict(expr=e, value=v, complexity=cx, trials=int(5 * N * N))
    if "T3" in tiers:
        cands = []
        # a +/- r
        for sgn, nm in [(1, "+"), (-1, "-")]:
            M = VALS[:, None] + sgn * RATIOS[None, :]
            i, v = best_in(M.ravel(), target)
            ai, ri = divmod(i, len(RATIOS))
            a = int(VALS[ai]); c, d = RATIO_EXPR[ri]
            cands.append((relerr(v, target), f"{a}{nm}{c}/{d}", v, 5))
        # r1*r2, r1+r2, r1-r2 via sorted-ratio lookup
        for mode in ("*", "+", "-"):
            if mode == "*":
                need = target / SR
            elif mode == "+":
                need = target - SR
            else:
                need = SR - target
            pos = np.searchsorted(SR, need)
            for p in (pos - 1, pos):
                ok = (p >= 0) & (p < len(SR))
                idx = np.where(ok)[0]
                if len(idx) == 0:
                    continue
                if mode == "*":
                    vals = SR[idx] * SR[p[idx]]
                elif mode == "+":
                    vals = SR[idx] + SR[p[idx]]
                else:
                    vals = SR[idx] - SR[p[idx]]
                j = int(np.argmin(np.abs(vals - target)))
                i1, i2 = idx[j], p[idx][j]
                a, b = SR_EXPR[i1]; c, d = SR_EXPR[i2]
                e = f"({a}/{b}){mode}({c}/{d})"
                cands.append((relerr(float(vals[j]), target), e,
                              float(vals[j]), 7))
        cands.sort()
        _, e, v, cx = cands[0]
        out["T3"] = dict(expr=e, value=v, complexity=cx,
                         trials=int(2 * N * N * N + 3 * (N * N) ** 2))
    if "T4" in tiers:
        cands = []
        M = RATIOS[:, None] * FVALS[None, :]
        i, v = best_in(M.ravel(), target)
        ri, fi = divmod(i, len(FACTORS))
        a, b = RATIO_EXPR[ri]
        cands.append((relerr(v, target), f"({a}/{b}){FACTORS[fi][1]}", v,
                      3 + FACTORS[fi][2]))
        M2 = np.sqrt(RATIOS)[:, None] * FVALS[None, :]
        i, v = best_in(M2.ravel(), target)
        ri, fi = divmod(i, len(FACTORS))
        a, b = RATIO_EXPR[ri]
        cands.append((relerr(v, target),
                      f"sqrt({a}/{b}){FACTORS[fi][1]}", v,
                      4 + FACTORS[fi][2]))
        for nm, cv in CONSTS.items():
            for sgn, s in [(1, "+"), (-1, "-")]:
                vals = VALS + sgn * cv
                i, v = best_in(vals, target)
                cands.append((relerr(v, target),
                              f"{int(VALS[i])}{s}{nm}", v, 4))
        cands.sort()
        _, e, v, cx = cands[0]
        out["T4"] = dict(expr=e, value=v, complexity=cx,
                         trials=int(2 * N * N * len(FACTORS)
                                    + 2 * N * len(CONSTS)))
    for tier, d in out.items():
        d["rel_err"] = relerr(d["value"], target)
    return out


def pslq_hits(targets):
    from mpmath import mp, mpf, pslq, pi as mpi, log, sqrt as msqrt
    mp.dps = 50
    basis_names = ["target", "1", "pi", "phi", "ln2", "sqrt2", "sqrt3", "H"]
    phi = (1 + msqrt(5)) / 2
    res = {}
    for name, t, cap, note in targets:
        vec = [mpf(str(t)), mpf(1), mpi, phi, log(2), msqrt(2), msqrt(3),
               mpf(str(ENTROPY_H))]
        rel = pslq(vec, maxcoeff=1000, maxsteps=10000)
        if rel is None:
            res[name] = None
            continue
        resid = abs(sum(mpf(int(c)) * v for c, v in zip(rel, vec)))
        res[name] = dict(coeffs=[int(c) for c in rel],
                         basis=basis_names,
                         max_coeff=int(max(abs(c) for c in rel)),
                         residual=float(resid))
    return res


def null_random_targets(n_each=400):
    targs = list(np.exp(rng.uniform(math.log(0.05), math.log(5000), n_each)))
    targs += list(rng.uniform(0.05, 2.0, n_each))
    rows = []
    for t in targs:
        r = search(float(t), tiers=("T1", "T2", "T3"))
        rows.append([float(t)] + [r[tier]["rel_err"]
                                  for tier in ("T1", "T2", "T3")])
    rows = np.array(rows)
    summary = {}
    for j, tier in enumerate(("T1", "T2", "T3"), start=1):
        v = rows[:, j]
        summary[tier] = dict(median=float(np.median(v)),
                             p01_err=float(np.percentile(v, 1)),
                             min=float(np.min(v)), n=len(v))
    return summary, rows


def matched_percentile(rows, target, err, tier):
    """Fraction of null targets within factor 3 in magnitude whose best
    error is <= err (lower = more surprising)."""
    j = ("T1", "T2", "T3").index(tier) + 1
    m = (rows[:, 0] >= target / 3) & (rows[:, 0] <= target * 3)
    if m.sum() < 30:
        m = np.ones(len(rows), dtype=bool)
    return float(np.mean(rows[m, j] <= err)), int(m.sum())


def null_random_atoms(n_sets=50):
    """Random integer atom sets, same count, log-uniform magnitudes."""
    global VALS, RATIOS, RATIO_EXPR, AAB, N
    # decade-matched: preserve count of atoms per decade of magnitude
    decades = np.floor(np.log10(VALS)).astype(int)
    N0 = len(VALS)
    real_targets = TARGETS_DISCOVERY + TARGETS_HOLDOUT
    best = {"T1": [], "T2": []}
    saved = (VALS, RATIOS, RATIO_EXPR, AAB, N)
    for _ in range(n_sets):
        fake = np.unique(np.round(
            10 ** (decades + rng.uniform(0, 1, N0))).astype(float))
        VALS = fake; N = len(fake)
        RA_, RB_ = np.meshgrid(VALS, VALS, indexing="ij")
        RATIOS = (RA_ / RB_).ravel()
        RATIO_EXPR = [(int(a), int(b)) for a in VALS for b in VALS]
        AAB = (RA_ / (RA_ + RB_)).ravel()
        for name, t, cap, note in real_targets:
            r = search(t, tiers=("T1", "T2"))
            for tier in best:
                best[tier].append(r[tier]["rel_err"])
    VALS, RATIOS, RATIO_EXPR, AAB, N = saved
    return {tier: dict(median=float(np.median(v)),
                       p01_err=float(np.percentile(v, 1)),
                       min=float(np.min(v)), n=len(v))
            for tier, v in best.items()}


def main():
    cert = {"seed": 6085, "n_atoms": int(N),
            "atoms": [int(a) for a in VALS],
            "discovery": {}, "holdout": {}}
    for group, targets in [("discovery", TARGETS_DISCOVERY),
                           ("holdout", TARGETS_HOLDOUT)]:
        for name, t, cap, note in targets:
            r = search(t)
            for tier, d in r.items():
                eff = max(d["rel_err"], cap)
                d["eff_rel_err"] = eff
                d["score_bits"] = -math.log2(eff) - 2 * d["complexity"]
            cert[group][name] = dict(target=t, cap=cap, note=note, tiers=r)
            print(name, {k: (v["expr"], f'{v["rel_err"]:.3e}')
                         for k, v in r.items()})
    print("PSLQ...")
    cert["pslq"] = pslq_hits(TARGETS_DISCOVERY + TARGETS_HOLDOUT)
    for k, v in cert["pslq"].items():
        print(" pslq", k, v)
    print("null random targets...")
    summary, rows = null_random_targets()
    cert["null_random_targets"] = summary
    print(summary)
    for group in ("discovery", "holdout"):
        for name, rec in cert[group].items():
            for tier in ("T1", "T2", "T3"):
                pct, nwin = matched_percentile(
                    rows, rec["target"], rec["tiers"][tier]["rel_err"], tier)
                rec["tiers"][tier]["null_matched_pct"] = pct
                rec["tiers"][tier]["null_window_n"] = nwin
            print(" matched", name,
                  {t: round(rec["tiers"][t]["null_matched_pct"], 3)
                   for t in ("T1", "T2", "T3")})
    print("null random atoms...")
    cert["null_random_atoms"] = null_random_atoms()
    print(cert["null_random_atoms"])
    with open("certificate.json", "w") as f:
        json.dump(cert, f, indent=1)
    print("wrote certificate.json")


if __name__ == "__main__":
    main()
