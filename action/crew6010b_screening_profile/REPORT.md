# Crew 6010B — Scalar screening, fifth force, EFE, Solar System, action-profile rescore

**Grade: PARTIAL / NOT SOLVED — Solar-System bar FAILED. Ledger untouched (84).**
`PREREG.md` before run; `crew6010b.py` + `run.log`, rerun identical.
Input: 6009A/C action vortex sector, F(y)=y−2√y+2ln(1+√y),
μ(x)=x/(1+x), x=g/a0, cosmic a0=1.043442e-10 m/s².
Known-form honesty: this is AQUAL with the "simple" interpolating
function. Blanchet & Novak (2011) Q2, Hees et al. (2014) / Park et al.
(2026) Cassini bounds, Desmond/Hees/Famaey (2024) RAR–Q2 tension, and
Cassini γ (Bertotti et al. 2003) are imported known science, credited.
CPQR content tested: whether *our chosen F* screens, and what the
action profile scores on galaxies vs the shipped β/r0 law.

## 1. Solar System: no screening — δg → a0 at every planet (bar FAILED)

μ tail 1−μ ~ 1/x is too shallow. Spherical solution g=gN+a0
asymptotically: anomalous inward acceleration δg = a0 =
1.043e-10 m/s² at Mercury through Neptune (script table), fractional
2.6e-9 (Mercury) to 1.6e-5 (Neptune). Near-circular perihelion
estimate δϖ ~ −(δg/gN)·n: −1.42″/cy Mercury, −2.28 Earth, −5.20
Jupiter, −7.05 Saturn, −12.5 Neptune (order estimate; spherical, no
EFE, no ephemeris refit absorption — labeled as such).
External-field quadrupole: Blanchet & Novak μ1(y)=y/(1+y) is exactly
our μ; their Q2=3.8e-26 s⁻² at a0=1.2e-10, ge=1.9e-10. Scaling
Q2∝a0^{3/2} to CPQR cosmic a0 (q2(η) variation not recomputed —
order estimate): **Q2 ~ 3.1e-26 s⁻²**, vs Park et al. 2026
Q2=(1.6±1.8)e-27 s⁻²: **16σ excess, 5.9× the 2σ upper bound**;
vs Hees 2014 (3±3)e-27: 9σ. Local a0 is worse (3.5e-26, 19σ).
BN table: μ2 2.2e-26, μexp 3.0e-26, μTeVeS 4.1e-26 all fail;
only μ20 (2.1e-27) passes. **The action as written is excluded in
the Solar System under the AQUAL reading** (Φ = metric potential).
This is the known simple-μ exclusion, now with CPQR's name on it
because 6009 chose that F.

## 2. Shipped vortex profile screens; action profile does not

Point-mass Sun diagnostic, r0=R_a0=7539 AU assumed (gas law N/A),
β=0.887: δg=Vv²/R = 5.0e-14 (Mercury), 1.0e-13 (Earth),
3.7e-13 (Jupiter), 1.0e-12 m/s² (Uranus) — δg/a0 ~ 5e-4–1e-2,
~1000× below the action profile at Earth. Turn-on Vv∝R^β gives
δg∝R^{2β−1}→0 inward: the shipped law has screening built into its
shape. The action's F does not reproduce that shape (6009A profile
gap, max ~7% in galaxies, factor ~1000 in Solar δg). Caveat: r0 for
the Sun is assumed, not derived; gas-law r0 is a galaxy relation.

## 3. Fifth-force reading: Cassini γ kills unscreened coupling

If Φ is instead an extra scalar on GR (scalar-tensor reading),
γ−1=−2α²/(1+α²); Cassini γ−1=(2.1±2.3)e-5 gives α<0.0034
(1σ bound) / α<0.0058 (approx 2σ). Galaxy boost O(1) needs α~1
unscreened there, so environment screening must suppress coupling
by **>3e4×** between galaxy outskirts and the Solar System.
No chameleon/symmetron potential or density-dependent coupling is
in the 6009 action. Either reading fails without new structure:
AQUAL reading → Q2/perihelion; scalar-tensor reading → γ.

## 4. External field effect: action implies it, shipped law lacks it

AQUAL linearization about ge: μe=xe/(1+xe), Le=1/(1+xe),
G_eff≈G/μe, anisotropy stretch √(1+Le). At Sun xe=ge/a0=1.82
(cosmic): μe=0.645, Le=0.355, G_eff/G=1.55, stretch 1.16 — the
source of Q2. At xe=0.1/0.5/1: G_eff/G=11/3/2, stretch
1.38/1.29/1.22; internal dynamics Newtonianize when ge≫g_int
(satellite/dwarf suppression prediction). Shipped vortex law has
**no EFE term** (r0 gas law + BTFR only): action and shipped law
disagree on environment dependence. Named inconsistency; EFE
galaxy scoring not done here (known EFE evidence is contested in
the literature; not claimed either way).

## 5. Galaxy rescore: action profile passes galaxy bar, loses mean

Pure mode, 0 knobs, benchmark protocol, CF4 distances (adopted;
catalog-distance run differed and was corrected to protocol before
reporting — law unchanged). Median/mean %:

| set | gaslaw β=.9 shipped | zeroknob | action μ1 cosmic (=mond_cosmic) | action local a0 | RAR |
|---|---|---|---|---|---|
| SPARC 171 | 11.92/18.30 | 11.08/18.24 | 11.83/19.21 | 11.90/19.77 | 11.75/19.99 |
| OOS 1700 | 16.10/25.50 | 15.63/25.76 | 16.23/26.85 | 16.55/27.41 | 16.53/27.49 |
| Apertif 333 | 13.81/28.06 | 13.62/28.20 | 13.79/29.32 | 13.98/30.04 | 14.15/30.32 |
| WALLABY 188 | 16.15/25.88 | 16.33/25.57 | 15.41/24.33 | 14.90/24.28 | 14.36/24.28 |

Action median within 1.0 pp of gaslaw on SPARC (−0.09) and OOS
(+0.13): galaxy bar PASS. Mean worse everywhere except WALLABY.
WALLABY: action beats gaslaw there — pooled-win/WALLABY-loss
statement for the *shipped* law is unchanged; do not swap laws
per-set. Caveat: algebraic simple-ν relation scored, not full
AQUAL disk PDE (curl correction unscored; Desmond+ AQUAL RAR
correction is known to shift fits).

## 6. Sharpness tradeoff: Solar-safe μ costs galaxy median

μn(y)=y/(1+y^n)^{1/n}, cosmic a0, pure median/mean:
SPARC n=1 11.83/19.21, n=2 12.20/18.71, n=5 13.06/19.44,
n=10 13.58/19.56, n=20 13.58/19.58. OOS n=1 16.23/26.85 →
n=20 18.57/26.31. WALLABY n=1 15.41/24.33 → n=20 18.74/26.20.
Solar-safe sharpness (n~20, only BN entry passing Park) costs
+1.75 pp SPARC, +2.34 OOS, +3.33 WALLABY median vs n=1 — the
Desmond+ RAR–Q2 tension reproduced in CPQR numbers. Mean
sometimes improves (n=2), median always worsens.

## Verdict / upgrade

PARTIAL, ledger 84. Earns: exact quantification of the action's
Solar-System failure, screening contrast with shipped profile,
γ-coupling bound, EFE numbers, action-profile galaxy scores, and
sharpness cost — all script-checked. Does not earn: screening.
Upgrade routes, in leverage order: (1) derive F from shipped
β turn-on (effective μ depends on R/r0, not g/a0 alone — breaks
AQUAL universality, needs its own field equation + Q2 recompute);
(2) sharper F (μn n≫1) with galaxy cost accepted and β/r0
re-derived, not refit silently; (3) density screening
(chameleon/symmetron) as named new sector with >3e4 suppression
shown, galaxy/cluster legs rescored; (4) EFE-suppression premise
(entrainment-type) named as setting with Q2 recomputed.
Until one lands, honest statement: shipped vortex law screens
phenomenologically; 6009 action profile does not.
