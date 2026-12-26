# Crew 5997B — TEGR coefficients from E8 architecture counts?

**Grade: PARTIAL — exact coefficient-space structure and sign
obstruction derived; architecture counts do NOT select TEGR ratios.
Census hits are numerology-grade. Ledger untouched; SOLVED/STATUS
not edited.** Preregistration `PREREG.md`: SUCCESS bar (counts force
ratios, census beats controls decisively) NOT met, stated plainly;
PARTIAL bar met. Script `crew5997b.py`, `run.log`, stdlib only,
seeded, rerun identical.

Read: 5996A (TEGR tuning = P-frame-dyn imported; upgrade = derive
coefficient selection), 5994B (symmetry counts channels in, values
free), 5995A (P-identification J missing), 5995C (C1+C2+C3 minimal).
Imported known science, credited: TEGR torsion scalar, New General
Relativity 3-parameter family (Hayashi–Shirafuji).

## Exact structure (script §§1–2, rational arithmetic)

Torsion (24 components) decomposes under Lorentz into irreps
**16 (tensor t) + 4 (vector v) + 4 (axial s)**, projectors verified
exact (trace/cyclic zero, mutual orthogonality, norms
|V|²=(2/3)|v|², |A|²=|s|²/6). The three quadratic invariants obey
I1 = |t|² + (2/3)|v|² + |s|²/6 and
I2 = |t|²/2 + |v|²/3 − |s|²/6, verified exact on random integer
torsion (I1=496, I2=190 both ways).

General coefficient triple (α,β,γ) maps to irrep weights
w_t = α+β/2, w_v = 2α/3+β/3+γ, w_s = α/6−β/6, determinant 1/4 ≠ 0:
**coefficient space is exactly 3-dimensional, one free coefficient
per channel.** TEGR (α,β,γ)=(1/4,1/2,−1), ratios (1,2,−4), is one
point in it, with irrep weights

  (w_t, w_v, w_s) = (1/2, −2/3, −1/24) ∝ **(12, −16, −1)**,

ratios w_v/w_t = −4/3, w_s/w_t = −1/12. Sign pattern (+,−,−):
the TEGR quadratic form is **indefinite** at any overall sign/scale.

## Why counts cannot select it (script §§3–4, 6)

1. **Sign obstruction, exact.** Architecture counts are nonnegative;
   any coefficient built as a nonnegative function of counts
   (∝ dim, 1/dim, √dim, equal-per-channel — all tabulated, errors
   −119% to −4900% on the negative weights) gives (+,+,+), never
   (+,−,−). Signs would have to be supplied by hand — that is the
   setting, relocated.
2. **Elastic indefiniteness obstruction.** A stable crystal's
   elastic energy is positive definite on its channels. The TEGR
   form (12,−16,−1) is indefinite, so no crystal energetics on the
   same variables equals it at any scale. FCC menu permutations
   (2,1,1) vs ratios (2,−4): sign and magnitude both fail, all
   three assignments. (Euclidean channel algebra; Lorentzian
   conventions flip axial/vector norm signs together with the
   action sign and do not remove the mixed pattern relative to
   a positive-definite elastic form.)
3. **Category (5994B, again).** Symmetry fixes the *number* of free
   coefficients — Lorentz 3 torsion channels, E8 Weyl 2 channels on
   Sym²(8), cubic 3 — never their values. Worse, E8 Weyl acts on
   the internal 8 while torsion indices are spacetime 4; even
   posing the identification needs 5995A's P-identification J,
   still a setting. Channel-count coincidence (cubic 3 = torsion 3)
   carries no coefficient information.

## Census with random controls (script §5)

Sourced architecture list (25 counts: staircase/E8/E6/E7/D5/A4
dims and roots, shells, positions 136/137, channels, FCC
neighbours/slip/Burgers, torsion irreps, generations, spacetime):
hits all four magnitude targets {2, 4, 4/3, 1/12} and the
(12,16,1) triple pattern. Random controls (20,000 seeded sets of
25 integers from 1..248): per-target hit rates 0.72 / 0.46 / 0.46 /
0.18; all-four 0.038; triple pattern 0.014.

Honest reading: the architecture list is dense in small integers
(1,2,3,4,6,8,12,16,24 are basic dims/ranks/neighbours), which
forces small-rational ratio hits by construction; the (12,16,1)
"hit" additionally needs a post-hoc channel assignment (which
count is which weight, chosen from 25·24·23 ordered triples) and
hand-supplied signs (−,−) that no count provides. That is
numerology by the preregistered bar, rejected. No count-ratio
route was found that is stated before fitting and survives controls.

## Countermodels / what does select TEGR

Every (α,β,γ) ≠ TEGR point satisfies all architecture counts and
channel counts identically — counts are literally unchanged across
the 3-parameter family, so they cannot distinguish its points.
In known science the TEGR point is selected by a *consistency
principle* — local Lorentz invariance / no extra propagating modes
beyond the graviton in the NGR family — which is exactly
P-frame-dyn C2+C3 (5995C) in torsion language, not a count.
Architecture would have to supply that gauge principle (or an
indefinite-sign dynamics, which elastic energetics forbids);
counts, invariants, and channel numbers do not.

**Bottom line:** coefficient ratios (1,2,−4) / weights (12,−16,−1)
are exact and now on record with their channel structure, but they
remain a setting relative to architecture counts. Upgrade path is
unchanged from 5996A/5995C: derive the gauge/consistency principle
(C2+C3), not more counting. Do not reopen averaging/RG (5994C) or
density-ratio (5993C).
