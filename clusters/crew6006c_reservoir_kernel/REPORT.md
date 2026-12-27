# Crew 6006C — reservoir kernel from field equation + profile

**Grade: PARTIAL (kernel derived, w=1 refuted for exterior reading) /
NOT SOLVED. Ledger untouched (84).**
`PREREG.md` before run, `crew6006c.py`, `run.log` (rerun identical).
Reads 6005C (kernel unforced, w=1 assumed) and 6004C (reservoir leg).

## Derived: dynamical kernel is a step function, w_dyn(R500)=0
Field equation (6003A) div(mu(|gradPhi|/a0) gradPhi)=4pi G rho,
mu=x/(1+x). Spherical flux integral gives mu(g/a0) g = G M(<r)/r^2
exactly — shell theorem survives the nonlinearity. Script: adding an
exterior shell of 0.5/1/2x enclosed mass changes g(R500) by ratio
1.000000000000. So any spherically symmetric reservoir beyond R500
contributes **zero** to interior dynamics/excess at R500:
w_dyn(r) = M_res(<r)/M_res, a cumulative-enclosed profile, 0 at R500,
rising to 1 only beyond the reservoir edge (r^-2 reservoir to 2R500:
0/0.25/0.50/0.75/1.00 at 1/1.25/1.5/1.75/2 R500).
6004C's w=1 is therefore mathematically equivalent to the missing
baryons being **enclosed** — invisible baryons inside R500 — not
"beyond R500 still sourcing". That reinterpretation is a different
physical claim (WHIM inside aperture, missed by X-ray fgas) and needs
its own evidence; it cannot be borrowed from cosmic closure at R200.

## Lensing kernel: partial, profile-dependent
Projected cylinder mass does include exterior shell caps:
w_lens(shell Rs)=1-sqrt(1-(R500/Rs)^2) = 0.583/0.361/0.219/0.134/0.057
at Rs=1.1/1.3/1.6/2/3 R500. Extended reservoir R500..2R500:
w_lens=0.258 uniform, 0.315 r^-2, 0.314 beta(beta=2/3,rc=0.15R500),
0.349 r^-3 (to 1.6R500: 0.37-0.43). No profile gives w=1; w is set by
where the missing baryons actually sit — a measurable profile input,
not a field-equation output. Caveat: scored boost mixes lensing/
hydrostatic M500 with a dynamical excess formula, so neither pure
w_dyn=0 nor pure w_lens is strictly the scored quantity; that mixing
is itself an unresolved modelling setting.
Non-spherical reservoir: external-field effect only, O(g_ext/g)
correction with response (2+x)/(1+x)=1.25-1.77 at x=g/a0=3..0.3,
sign/geometry dependent — not a w=1 source term.

## Rescore seen 12 (combined a0(z)+ICL, diagnostic only)
fg_src=fg+w*max(0,0.157-fs-fg), median/mean/worst:
w=0 (field-eq dyn): screened 6.0/9.4/38.3, MONDx2 11.4/13.1/45.1, CL -38%.
w_lens~0.31 (beta/r^-2): 5.1/8.2/31.1 vs 10.1/11.0/31.9, CL -31%.
w=0.5: 5.1/7.6/27.0 vs 10.7/10.4/25.2. w=1 (6004C): 5.7/7.1/17.9
vs 11.2/10.5/17.5, CL -16%. Derived kernels keep median/mean strong
(a0(z) leg carries most) but worst-case/CL leg was bought by w=1;
bar worst<=25 fails for every derived w. Score cannot select w
(median flat 5.1-6.0 across w=0..1) — profile data must.

## Prediction / verdict
Exterior-reservoir reading predicts aperture growth: reservoir
contribution 0 at R500 dynamically, full beyond reservoir edge, so
boost at R200 > boost at R500 from this leg; flat aperture dependence
kills it, while interior-WHIM reading predicts no such growth but
requires missing baryons inside R500 detectable in principle
(SZ/absorption/dispersion). Kernel form derived (step/cumulative +
projection formula); w value remains profile setting, w=1 exterior
reading disproven relative to field equation. Upgrade: measured
gas profile to R200 per cluster -> w_lens computed not assumed,
aperture-resolved boost R500 vs R200 blind score, separate lensing
vs hydrostatic M500 legs.
