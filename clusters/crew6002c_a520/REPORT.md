# Crew 6002C — Abell 520 counterexample: mechanism/test, uniform profiles, blind rescore diagnostic

**Grade: PARTIAL (mechanism candidate identified) / NOT SOLVED. Ledger untouched (84).**
Script `crew6002c.py`, `run.log`, bar in `PREREG.md` written before running.
Frozen 6001A model/inputs, no refitting.

## Literature state (disputed detection)
Mahdavi+2007: dark core coincident with X-ray peak, largely devoid of
galaxies, integrated fgas≈0.15. Jee+2012 HST/WFPC2: dark core >10σ.
Jee+2014 ACS: confirms substantial dark mass between two luminous
subclusters, very little light, M/L=813±78. Clowe+2012 ACS+Magellan: no
dark core, mass after gas subtraction follows galaxy luminosity.
Sources: https://iopscience.iop.org/article/10.1088/0004-637X/747/2/96/pdf
and https://arxiv.org/html/1209.2143v1

## Uniform-profile rescore (diagnostic execution)
Same sigma fractions for all 6 offset clusters (sigma_gas=R500/2,
sigma_star=R500/5), identical inputs to 5999B/6001A:
pred peaks Bullet 94, MACS 248, El Gordo 266, Musket 284, A520 462,
Sausage 376 kpc.
- Incl. A520, Jee branch (obs 0): median/mean/worst 7.8/160.6/923.2%.
- Excl. A520: 5.9/8.1/15.8%.
- Incl. A520, Clowe branch (obs=D=500): 6.8/8.0/15.8% — model passes
  offset bar if Clowe is right; counterexample exists only on Jee branch.

## T1 compact-gas mechanism
Peak flips to gas (pred<50 kpc) only if sigma_gas ≲300 kpc (analytic
amplitude flip <598 kpc; full peak <50 needs ~300). Plausible X-ray core
scale, but applying compact gas only to A520 is per-cluster tuning unless
measured uniformly; uniform absolute sigma scan shows sg=200/ss=150 flips
A520 (pred 2) but breaks all others (median 48.1%). T1 alone: not a mechanism.

## T2 three-component geometry mechanism (candidate)
Jee geometry is not 1D two-component: dark peak lies between two luminous
subclusters. Two galaxy clumps (each fs/2) flanking central gas, frozen
sigmas, no new parameter: global peak at gas center x=0 for clump
separations 300–600 kpc, center/clump kappa ratio 1.07–1.10; fails at
800+ kpc (0.96, 0.81). Sensitivity q=sigma_star/sigma_gas 0.4–1.0 keeps
central peak; q≤0.3 breaks it. Discriminator vs Bullet is observed
morphology (flanking clumps vs single subcluster), not fractions: Bullet
fractions in same 3-comp geometry also peak centrally (ratio 1.11), so
morphology must be a measured blind input, never chosen per outcome.
Amplitude/M/L of central peak not scored here; separation assumed from
scan, not measured uniformly. Hence candidate, not solved.

## Blind rescore plan (frozen, hash ae96808d…af07)
1. Freeze model+bar hash (done, in run.log).
2. One pipeline extracts uniform inputs for all clusters: M500, fgas,
   fstar, R500, measured sigma_gas (X-ray profile), sigma_star (galaxy
   luminosity profile), component morphology (positions of galaxy clumps
   and gas peak) — extractor blind to lensing peak position.
3. Rescore once: offset median≤15% AND mean≤20% incl. A520 (Jee branch),
   amplitude as 6001A bar. No per-cluster sigma/morphology tuning.
4. A520 graded on both Jee/Clowe branches until detection dispute settles
   with independent data.

## Verdict
Counterexample softened, not removed: correct 3-component morphology can
put the peak on the gas with frozen parameters, and Clowe branch passes
outright. But morphology/separation/sigmas are not yet uniform measured
inputs, central-peak amplitude unscored, q≤0.3 kills it. PARTIAL.
Upgrade: execute blind plan above with measured profiles.
