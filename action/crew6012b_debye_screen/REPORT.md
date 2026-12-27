# Crew 6012B — Environment Debye screening: Q2 Solar vs galaxy β

**Grade: PARTIAL (constructed candidate, robust window) / NOT SOLVED.
Ledger untouched (84).** `PREREG.md` frozen before run, `crew6012b.py`,
`run.log`. Read 6011B: μ_{π/2} β_eff=0.889, L_e=0.281, Q2 est
2.2e-26 ≈4.2× Park2026 2σ upper 5.2e-27; required EFE suppression
D≤0.236. Q2∝D linear scaling is an order estimate — exact BN Q2
recompute still owed. β unchanged by construction only if D multiplies
EFE coupling, not μ itself; action embedding not constructed.

## Candidates (script-checked)

**A. Acceleration threshold** D=1/(1+(g_int/g_D)^p). Earth
g_int/a0=5.68e7 vs galaxy disk 1.25, wide binary 0.57, cluster 0.80 —
7-dex separation. g_D=100a0, p=1: D_Earth=1.76e-6 (Q2→3.9e-32),
D_galaxy=0.988, D_wide=0.994, D_cluster=0.992. Window satisfying
Solar D<0.236 AND galaxy D>0.8: g_D/a0 ∈ (5, 1.76e7) at p=1 —
6.54 dex wide (5.43 dex p=0.5, 7.10 dex p=2). Robust, but g_D and p
are new settings (P-Debye); no bridge step fixes them. Note A is
nearly equivalent to a sharper μ in internal field — must show it is
not 6011B tradeoff relabeled; distinguishing feature: EFE coupling
screened while deep-galaxy μ/β untouched.

**B. Scale-ratio (Debye-domain) screening** D=min(1,(r/R_a0)^p),
R_a0=√(GM_enc/a0), r/R_a0 = subsystem size vs coherence domain.
No threshold: Earth r/R_a0=1.33e-4, galaxy disk 0.894, outer galaxy
and cluster ≥1 (capped), wide binary ≥1. p=1: D_Earth=1.33e-4
(Q2→2.9e-30), D_galaxy=0.894 (≥80% retention bar passes),
D_cluster=1. p=0.5: 0.0115/0.945; p=2: 1.76e-8/0.798 — all p∈[0.5,2]
pass Q2, galaxy retention borderline at p=2. Exponent p still a
setting; volume-fraction reading p=3 gives D_galaxy=0.71 (fails 80%
retention), flux/area readings p=1–2 pass. Derivation owed: why EFE
coupling averages over coherence domain with that power.

**C. Jeans–Debye enclosed density** λ=V/√(Gρ_enc), V=234 km/s:
fails Solar — λ/r=16.1 at Earth, D=0.996, Q2 unchanged. Wrong sign
of scale: enclosed-density Jeans length is large where screening is
needed. (Cluster D=0.082 would screen cluster EFE — opposite of
need.) Refuted as stated.

## Predictions / discriminators

- Wide binaries (g_int~0.57a0, r/R_a0>1): D≈1 both A and B — EFE
  unscreened there. Solar Q2 safety does NOT predict wide-binary
  EFE suppression; a null wide-binary EFE at μ_{π/2} L_e level kills
  this sector.
- Galaxy EFE retention 0.89–0.99: galaxy/cluster legs essentially
  unrescored (≤11% EFE change, inside current errors) — but formal
  rescore owed before any claim.
- Neptune D_A(g_D=100a0)=0.00158, D_B=0.00398: outer Solar System
  EFE also screened; no unscreened planet leg.

## Verdict / upgrade

PARTIAL. Environment screening can suppress Q2 by ≫4.2× while keeping
galaxy β, with a 6.5-dex robust window (A) or threshold-free scale
ratio (B) — but both carry named settings (g_D/p or p) and no action
term. Upgrade: derive D from a dynamical screening field in S
(6011C term address), fixing p/g_D from Debye integral of medium
modes (thermo step 9) rather than naming; exact BN Q2 recompute with
D; rescore galaxy/cluster EFE legs; wide-binary EFE as blind test.
Until then P-Debye is a priced premise, β=0.887 effective setting
and WALLABY loss stand.
