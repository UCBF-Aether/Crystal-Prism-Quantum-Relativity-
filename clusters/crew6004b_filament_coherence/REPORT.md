# Crew 6004B — Filamentary coherence d=1 from merger flow-aligned domains

**Grade: PARTIAL / NOT SOLVED by preregistered bar. Ledger untouched (84).**
`PREREG.md` before run, `crew6004b.py`, `run.log`. Same 7 diagnostic clusters.
Read 6003A: d=1 needs transverse coherence L_perp >= R500 with axial cell
R_a0, i.e. transverse factor E >= q=R500/R_a0 = 2.15–4.67 on sample.

## What flow actually gives (script-checked)
- **Volume-preserving strain cannot change domain count.** Incompressible
  uniaxial strain reshapes cells (L_par=R_a0 e^s, L_perp=R_a0 e^{-s/2}) but
  uncapped N=q^3 exactly for any s; capped d_eff=3.00 in scan. Anisotropy
  alone never reaches d=1 — d=1 additionally needs the axial floor
  L_par>=R_a0 imposed, i.e. non-volume-preserving coherence growth.
- **Sign is phase-dependent and wrong when observed.** Post-pericenter
  (Bullet-like, observed phase) separation grows: axial stretch, transverse
  compression — filament *along* flow, transverse cells multiply. The
  needed transverse *sheet* forms only pre-pericenter (axial compression),
  and then axial cells multiply unless the floor is granted by hand.
  Taylor/shear dispersion likewise elongates coherence along flow: wrong sign.
- **Magnitude insufficient even granting axial floor.** Merger-trajectory
  sim (sep 2500→200→720 kpc, v=3000 km/s): transverse expansion at
  observation E=1.86 with zero relaxation (analytic sqrt(2500/720)),
  below q_min=2.15 for every sample cluster. E=3.38 (Bullet) would need
  sep_start/sep_obs>=11.4; E=4.67 needs >=21.8. With relaxation
  tau_rel=300/150/71/30 Myr, post-pericenter transverse compression drives
  E=0.85/0.79/0.84/0.93 — coherence *below* isotropic. tau=71 Myr is the
  V/a0 candidate (6000A); any tau_rel << merger time erases the sheet.
- **Scores** (axial floor granted, same E all clusters = flow upper bound,
  disclosed): E=1.86 no-relax median/mean/worst 12.0/18.8/54.8% — median
  comparable to d1 but mean/worst fail prereg bar; E=tau71 flow
  63.1/87.2/162.6%; exact d1 premise 12.4/11.5/15.4%; MOND×2 control
  6.4/7.5/12.1 still wins.
- **Shock sheet: right geometry, wrong component.** Shock front is a
  transverse sheet of extent ~R500, matching L_perp>=R500, but it lives in
  collisional gas; the screened component is collisionless stars/galaxies,
  unshocked. No premise couples stellar vortex coherence to gas shock
  planarity. Granting it is a new premise with a falsifiable prediction:
  relaxed shock-free clusters should revert toward d=2/3 amplitude.
- Galaxy leg unchanged: no merger flow, co-spatial merged, BTFR exact.

## Verdict / upgrade
Flow-aligned domains do **not** derive d=1: wrong sign post-pericenter,
insufficient magnitude pre-pericenter, volume preservation blocks count
reduction, relaxation erases sheets. 6003A named setting stands, sharpened
to: *transverse sheet coherence of the stellar component, E>=q, with axial
floor R_a0* — a setting, not a flow consequence. Remaining routes: derive
non-volume-preserving transverse coherence growth in the vortex field
equation itself, derive stellar–shock coupling, or test the relaxed-cluster
d-reversion prediction on a uniform sample vs MOND×2. WALLABY dual-bar
loss and A520 counterexample untouched.
