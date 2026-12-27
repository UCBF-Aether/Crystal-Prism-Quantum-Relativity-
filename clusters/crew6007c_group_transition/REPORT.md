# Crew 6007C — Group-scale vortex transition / mass threshold coherence
**Grade: PARTIAL / NOT SOLVED. Ledger untouched (84).**
`PREREG.md` (thresholds before scoring), `crew6007c.py`, `run.log` rerun identical.
Seen samples only (XXL20/X-COP10/holdout12) — diagnostic, not blind.

## Thresholds derived from CPQR scales
- **T1/T3 identical:** excess sqrt(a0/gbar) = R500/Ra0 = N_eff exactly.
  N=1 at M=1.34e18 Msun (fb=0.157) — no group threshold; N ∝ M^-1/6
  *grows* toward groups: N=7.15/4.87/4.06/3.32 at M14=0.1/1/3/10.
  Coherence-cell count alone gives smooth growth, no transition.
- **T2 Vf=V=234 km/s:** Mbar=2.17e11, M500~0.01-0.03e14 — galaxy scale,
  far below groups. Not the group/cluster break.
- **T4 galaxy separation = Ra0 (only candidate):** mean separation is
  mass-independent (~266 kpc for fs=0.01875, Mgal=1e11) while Ra0∝sqrt(M),
  so sep/Ra0 = 5.80/1.83/1.06/0.58 at M14=0.1/1/3/10, crossing at
  **M_trans ≈ 3.4e14 Msun** (sensitivity fs/Mgal grid in run.log,
  roughly 1-10e14 — ansatz inputs, not field-equation derived).
  Below it galaxies are separated by >Ra0 (unmerged, per-galaxy vortices);
  above, separations < Ra0 (merged coherent cells, 6002B regime).
  This matches the empirical bin break at ~3e14 but is not yet a derivation:
  fs, characteristic galaxy mass, and mean-separation definition are inputs.

## Mass-bin scores, median/mean/worst %
Frozen combined w=1: groups M14<1 (n=2) 73.1/73.1/101.5;
transition 1-3 (n=16) 28.9/28.6/42.0; clusters >3 (n=24) **7.3/7.9/17.9**
vs MOND×2 14.3/14.0/27.5. Signed median +73/+29/+4% — smooth
overprediction growth below ~3e14, no sharp step in data.
XXL signed error corr(logM)=-0.979, corr(fgas)=-0.575.
Reservoir variants: w_lens=0.31 transition 12.3/14.5/25.3, clusters
6.1/7.8/31.2; w=0 transition 6.2/8.2/19.0, clusters 6.3/8.6/38.3,
groups still 46.1 median (n=2). Removing reservoir fixes transition bin
but breaks holdout worst-case (CL-J1226) and loses to control on XXL
median — reservoir suppression must be mass/fgas-dependent, and any
such form fitted here would be tuning on seen XXL, not a derivation.

## Verdict / upgrade
Transition scale candidate M~3e14 from sep=Ra0, empirically consistent
bin break, but threshold inputs are ansätze and group bin n=2.
SOLVED bar missed. Upgrade: derive sep/coherence from galaxy luminosity
function + field equation, freeze reservoir suppression w(M,fgas) from
6006C profile kernel, blind-score direct-WL groups+clusters spanning
0.3-10e14 once. WALLABY loss unchanged.
