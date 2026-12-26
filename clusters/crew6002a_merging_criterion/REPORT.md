# Crew 6002A — Merging criterion + sigma ratio derivation attempt

**Grade: PARTIAL / NOT SOLVED by preregistered bar. Ledger untouched (84).**
Script `crew6002a.py`, `run.log`, bar in `PREREG.md` written before running.
Inputs identical to 6001A (7 clusters amplitude, 6 offset).

## What was derived (scale arguments, two named ansätze)
Sigma ratio: identify each component's vortex width with its a0 radius,
sigma_comp = r_a,comp = sqrt(G M_comp/a0) — where baryonic acceleration
equals a0 and turn-on saturates. Then sigma_star/sigma_gas =
sqrt(fstar/fgas) = 0.26–0.50 across sample, no assumed R500 fractions.
Galaxy check: Mbar=5e10 Msun gives r_a=8.2 kpc vs gas-law r0=6.3 kpc
(worked example), ratio 0.77 — right scale, factor not derived.
Consequence: A_star/A_gas = sqrt(fgas/fstar) = 2.4–3.9, peak pinning
to galaxies from concentration, as in 6001A but now mass-derived.
Merging criterion: entrainment — vortex flow caps at Vf,tot, so
components merge only if v_rel < Vf,tot, coherence
C=exp(-(v_rel/Vf,tot)^2). Galaxies: v_rel~20, Vf~200, C=0.99 merged,
BTFR exact. Clusters: v=1500–4500 vs Vf=912–1571, C=0.000–0.097
unmerged. Amplitude interpolates merged<->unmerged by C.
Honest status: entrainment threshold and Gaussian coherence form are
ansätze motivated by the Vf cap, not derived from a vortex field
equation (none in hand); sigma=r_a identification likewise.

## Scores
Amplitude n=7: derived-coherence **median 24.7 / mean 24.0 / worst
31.1%**, all underpredicted. Full-unmerged limit reproduces 6001A
24.0/20.8/30.9. (Abell 2744 has no input velocity, C set 1 merged —
flagged; excluding that choice does not reach bar either.)
Offset peak n=6, derived sigmas: incl. A520 median 9.8 / **mean
174.2** / worst 990.8% (A520 pred 495 kpc vs obs 0); excl. A520
**8.1 / 10.9 / 24.0%**, comparable to 6001A assumed sigmas
(5.9/8.0/15.8) — derived ratio does the same work, slightly worse.
Sensitivity: sigma scale f=0.5–1.5 barely moves peaks; A520 fails at
every f because derived q is smallest there (0.258, strongest pinning,
opposite of its gas-side core). Coherence power p=1/2/4 changes C
values, not verdict.

## Bar verdict
Prereg SOLVED bar missed both legs: amplitude median 24.7% > 20%;
offset mean incl. A520 174.2% > 20%. Hence PARTIAL, not SOLVED.
Progress vs 6001A: sigma ratio and merging threshold now come from
CPQR scales (a0 radius, Vf cap) instead of assumed R500 fractions and
separation hand-wave; scores essentially preserved. Remaining gaps:
(1) field equation deriving entrainment/coherence form and sigma
prefactor; (2) amplitude still ~25% short systematically — needs
further unmerging/screening mechanism (6001B factor) not supplied;
(3) Abell 520 counterexample stands, derived scales make it sharper.
WALLABY dual-bar galaxy loss unchanged.
Upgrade: measured galaxy/ICM scale lengths + uniform lensing profiles,
blind rescore; derive coherence from vortex dynamics.
