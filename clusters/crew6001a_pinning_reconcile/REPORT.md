# Crew 6001A — Galaxy pinning reconciled with gas law: two-component vortex

**Grade: PARTIAL (strong) / NOT SOLVED by preregistered bar. Ledger untouched (84).**
Script `crew6001a.py`, `run.log`, bar in `PREREG.md` written before running.

## Mechanism (derived structure, one named assumption)
Vortex cores merge when baryonic components are co-spatial/coherent
(separation << r0): one vortex, Vf^4 = G Mbar a0 with total baryons,
r0 gas-law geometry unchanged — galaxy BTFR/gas-law leg exact, added
error 0%. Unmerged counterfactual would inflate Vf by +9.5% to +18.9%
depending on star fraction, so merging in disks is required, not optional.
In cluster mergers galaxies separate from gas by D=100–500 kpc >> galaxy
r0, so vortices unmerge into two components (collisionless galaxies,
collisional gas): excess Vf^2 = sqrt(G a0)(sqrt(M_star)+sqrt(M_gas)).
No galaxy-only coupling: gas still sources its own vortex; pinning of the
lensing *peak* comes from concentration, A_comp ∝ sqrt(M_comp)/sigma_comp^2,
galaxy component compact (sigma_star=R500/5) vs diffuse ICM
(sigma_gas=R500/2, fixed global scaling in prereg — this ratio is the
named assumption/setting, not derived). Centroid fraction toward galaxies
is only 0.21–0.30, so 5999C centroid theorem is respected; peak ≠ centroid.

## Scores (inputs identical to 5999B/6000B, heterogeneous, diagnostic)
Amplitude n=7, median/mean/worst |pred−obs|/obs:
- Single vortex (5999B): 37.2 / 34.7 / 43.3%, all underpredicted.
- Two-component unmerged: **24.0 / 20.8 / 30.9%**, still all underpredicted
  (−3% to −31% signed). Excess ratio 1.22–1.34 from fractions alone, no fit.
Offset peak n=6:
- Incl. Abell 520: median 7.8%, mean 160.6%, worst 923.5% (raw median 24 kpc,
  worst 462 kpc — A520 lensing core on gas, model puts peak at galaxies).
- Excl. A520: **median 5.9 / mean 8.0 / worst 15.8%**, comparable to tau≈0
  pinning (6000B: 10.4/10.5/26.1%) without galaxy-only coupling.
Sensitivity: sigma ratio q=1 (equal widths) fails (median 73.4%, 5999C regime);
q=0.3–0.5 all give median ~8–11% excl. A520 distortion — peak mechanism is
robust to exact ratio, but ratio itself is assumed, and A520 needs either
compact gas core (small sigma_gas there) or another premise; not supplied.

## Bar verdict
Prereg SOLVED bar missed: amplitude median 24.0% > 20%; offset mean incl.
A520 160.6% > 20%. Galaxy leg passes exactly. Hence PARTIAL, not SOLVED.
Remaining gaps: (1) derive sigma_star/sigma_gas and merging criterion from
field equation, not scaling assumption; (2) amplitude still systematically
short ~24% median — further unmerging (per-galaxy vortices, sqrt(N) excess)
overshoots without screening/coherence limit, not derived here;
(3) Abell 520 counterexample stands. WALLABY dual-bar galaxy loss unchanged.
Upgrade: uniform-aperture lensing profiles with measured galaxy/ICM scale
lengths (replace assumed sigmas), then blind offset+amplitude rescore.
