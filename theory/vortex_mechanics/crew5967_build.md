# Crew 5967 — WHOLE-UNIVERSE THERMODYNAMICS: does cosmic phase/temperature/entropy gradient set L / breaking magnitude?
Date 2026-12-23. Prereg crew5967_prereg.md (bars before compute;
novelty grep there: whole-universe-thermodynamics / cosmic-
temperature-gradient / entropy-gradient / thermal-amplitude /
de-Sitter-temperature / horizon-entropy-per 0/0 in CPQR-SOLVED.md
and STATUS.md; freeze-out/Kibble/equipartition prior other-target).
Scripts crew5967_check.py + crew5967_verify.py (independent: dex
route, T_f from s directly, S/voxel closed form 3a^3/(4 l_P^2 R_H))
both exit 0, verify PASS (rel err <3e-15), check rerun identical.
Summary crew5967_summary.json, logs crew5967_check.log /
crew5967_verify.log. Ledger/STATUS untouched. Closed 5918-5965
not repeated; prior V0 horizon thermodynamics (186/414/415) and
de Sitter bounds not repeated — target here is drive L only.
Model tested (prereg): equipartition s=q_rms, L=sqrt(6k_BT/(alpha
E0)), E0=746.3 MeV, bracket L in [0.7348,1.2247], s in [0.3,0.5].

## Verdict: PARTIAL (sharp exclusion + exact degeneracy) — NOT SOLVED for L
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged. Cosmic thermodynamics does not set L:

1. Present-day temperatures miss by dex at alpha=1. T_CMB=2.7255 K:
   kT/E0=3.15e-13, L=1.37e-6, 5.73 dex below bracket; alpha would
   need to be 1.3-3.5e-12 (vs 5960 alpha bracket 0.54-1.5).
   de Sitter/Gibbons-Hawking T_dS=2.66e-30 K (H0=67.4 input):
   L=1.36e-21, 20.73 dex below. Unruh(a0) T=4.23e-31 K:
   L=5.41e-22, 21.13 dex below. No present cosmic temperature is
   anywhere near the Kapitza/enrichment window.
2. Frozen-at-transition is exactly degenerate, not a derivation.
   L in bracket at alpha=1 needs T_f=7.79e11-2.17e12 K
   (67.2-186.6 MeV, T_f=0.09-0.25 E0/k_B) — a QCD-era-looking
   epoch, but T_f is proportional to alpha exactly: one equation,
   two unknowns, any L>0 by choosing T_f/alpha. No CPQR equation
   on disk fixes this T_f: ledger/STATUS critical-temperature
   hits are the BEC T_c (mass-dependent, masses are settings,
   "cannot be derived", superfluid check 2026-12-01), a different
   transition. At T_f=E0/k_B itself, L=sqrt6=2.449, outside even
   the Floquet window. Kibble-Zurek at T_f (nu=0.63,z=2,g*=10.75
   external inputs): xi_f/a=1.6-2.8e5 — a defect spacing, no
   equation linking it to L or s.
3. Gradients miss the breaking magnitude. CMB dipole dT/T=
   1.23e-3 is 2.39 dex below s=0.3; anisotropy 1e-5 is 4.48 dex
   below; entropy gradient per voxel a/R_H=1.0e-41. 1-bit sign
   bias p=0.75/0.9/0.99 needs DeltaF/k_BT=1.10/2.20/4.60, i.e.
   epsilon=DeltaF/E0 of 3.5e-13/6.9e-13/1.4e-12 at T_CMB (a
   present-day thermal bias is essentially free and therefore
   sets nothing) vs 0.099/0.198/0.414 at T_f,lo (epoch choice
   again). The sign bit remains an input, as known.
4. Horizon entropy per voxel is O(0.05), not O(1) in the window.
   S_hor/k_B=2.27e122, N_vox=4.18e123, x=S/(k_B N_vox)=0.0541
   (de Sitter radius: 0.0448). Menu functions x, sqrt(x)=0.233,
   -ln x=2.916, 1/sqrt(x)=4.298 — NONE lands in L bracket
   [0.7348,1.2247], and no equation links x to L anyway. Nearest
   honest statement: horizon entropy is ~1/18 k_B per voxel.

## Honest scope
Whole-universe thermodynamics either (a) evaluated today, misses
L by 5.7-21 dex, or (b) frozen at a transition, trades alpha for
T_f one-for-one — the same unfixed input wearing a temperature.
It does not break the 1-bit boundary or set breaking magnitude
without an epoch/epsilon choice. Next pass would need a CPQR
equation fixing a transition temperature independently of the
mass settings, or a non-thermal drive-energy source per voxel.
No SOLVED-grade claim; nothing added to ledger.
