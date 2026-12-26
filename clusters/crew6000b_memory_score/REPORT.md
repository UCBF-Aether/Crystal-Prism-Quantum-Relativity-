# Crew 6000B — Memory-lag model scored on merging clusters

**Grade: PARTIAL diagnostic / NOT SOLVED. Ledger untouched (84).**
Script `crew6000b.py`, `run.log`, preregistered tau grid in `PREREG.md`.

## Question
Does a single frozen memory/pinning time tau score merging-cluster lensing
offsets and amplitude better than the static vortex (Crew 5999B/C)?

## Sample and honesty flags
Amplitude: same 7 clusters/inputs as Crew 5999B. Offset: 6 clusters
(Abell 2744 excluded, complex multi-merger; Abell 520 retained as a
counterexample — lensing dark core sits on the gas, ~500 kpc from galaxies,
Mahdavi+2007/Jee+2012). Velocities/separations are literature
order-of-magnitude values, heterogeneous definitions (Bullet v=4500 km/s,
gas–lensing ~100 kpc; MACS J0025 v=2000, D~265 kpc from Bradac+2008 Table 2;
El Gordo v=1500–2500, SZ–DM 230 kpc, BCG–DM 60 kpc; Sausage v=2500 Molnar+2017;
Musket Ball TSC~1.1 Gyr, galaxy–DM +129/−47 kpc Dawson, v/D flagged approx).
Diagnostic, not precision. Offset % errors floor obs at 50 kpc (A520 obs=0);
raw kpc errors are the primary metric where A520 distorts the mean.

## Models (tau grid frozen in PREREG: 0,5,10,25,50,100 Myr)
- Static centroid: pred lens–gas = s·D, s=f_star/f_baryon.
- Centroid memory: s·D − s·v·tau (sign check).
- Galaxy pinning with lag: pred lens–gas = max(D − v·tau, 0).
- Amplitude: vortex asymptotic boost (5999B), ± exp(−t_since/tau) decay of
  the vortex excess, t_since≈D/v (underestimates true TSC, e.g. Musket Ball
  196 Myr proxy vs 1.1 Gyr published — decay scores are therefore generous).

## Results (median / mean / worst |pred−obs|/obs)
Offset, n=6:
- Static centroid: 86.2 / 83.1 / 91.2% (raw median 212 kpc) — 5999C theorem in numbers.
- Centroid memory tau=50: 92.4 / 86.1 / 100%; tau=100: 96.5 / 86.7 / 100%.
  **Sign is wrong**: remembering the baryon centroid lags it further gas-side.
- Galaxy pinning tau=0: median 13.1%, raw median 33 kpc (mean % distorted by A520).
  tau=5: 17.0%, raw 28 kpc. tau=10: 13.0%, raw 31 kpc. tau=25: 13.4%, raw 45 kpc.
  tau=50: 32.1%, raw 89 kpc. tau=100: 74.4%, raw 175 kpc.
- Excluding A520 (n=5): tau=0 → 10.4/10.5/26.1%; tau=10 → 9.9/16.1/46.0%;
  tau=50 → 32.0/40.4/100%; tau=100 → 74.0/71.2/100%.

Amplitude, n=7 no decay: 37.2 / 34.7 / 43.3% (reproduces 5999B exactly;
memory does not change amplitude). With decay (n=6): tau=100 Myr →
75.7/72.0/79.4%; tau=1000 Myr → 43.1/43.7/49.0%. **Decay only worsens
amplitude** — the vortex is already short, forgetting makes it shorter.

Harvey+2015 cross-check: mean dark-mass lag behind stars −5.8±8.2 kpc over
72 collisions. Pinning at tau=50 Myr predicts lag 102–230 kpc at
v=2000–4500 km/s, an order of magnitude above the observed mean.

## Verdict
The tau≈43–98 Myr memory lag named in Crew 5999C is **scored and excluded**
by this sample: offset scores degrade monotonically beyond tau~10 Myr, and
amplitude decay degrades amplitude at every tau. What scores well is
tau≈0 galaxy pinning (median ~10% excluding A520) — but that is the
galaxy-only coupling premise (5999C countermodel 2, α_star≳15, contradicts
gas-law r0/BTFR total baryons), not memory. A520 remains a counterexample to
pinning in the other direction (lensing on gas). No single frozen tau fixes
offset + amplitude; clusters remain NOT SOLVED, amplitude shortfall
37.2/34.7/43.3% unchanged. WALLABY dual-bar galaxy loss stands as in 5999B.
Upgrade: derived (not set) galaxy-coupling mechanism reconciled with galaxy
law, or uniform-aperture offset+profile sample; do not refit tau post hoc.
