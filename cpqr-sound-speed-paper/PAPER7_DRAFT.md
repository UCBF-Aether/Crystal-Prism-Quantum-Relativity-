# PAPER 7 DRAFT — The Aether Sound Speed: Bounded, Not Measured

**Title:** The Aether Sound Speed: Bounded, Not Measured

**Author:** Cory Stephen Brent

## ABSTRACT

Papers 4–6 left the aether particle mass m open: the sound speed c_a, the healing length xi, and the interaction strength g are three unknowns bound by one relation, m = hbar/(c·xi). This paper closes the sound-speed question as far as current data allows — and the answer is a bound, not a measurement. The Lyman-alpha forest (eBOSS DR14) bounds the sound speed to c_a ≲ 14 km/s (95%), with no suppression detected (best fit c_a = 0, chi^2 = 9.97/19), and excludes the Paper 4 density-scaling estimate c_a ≈ 31 km/s at 5.2 sigma. The CMB damping tail, run as a direct test of c_a at recombination (z~1100), cannot measure it: at c_a = 14 km/s the suppression at l=2000 is -0.00000, zero to five decimals, and the tail's sensitivity is c_a ~ 1,500 km/s — 108x weaker than Lyman-alpha. The reason is the Jeans scale itself: k_J = 109 Mpc^-1 at recombination vs 6.6 Mpc^-1 at z=3, while the damping tail probes k ~ 0.15 Mpc^-1. The aether is too cold to leave a footprint in the CMB damping tail. The corrected degeneracy gives m·xi ≳ 4.22e-3 eV·m, with m < ~1 eV (CMB) and xi ≲ 3 kpc (SPARC). The mass problem is bounded but not solved. The next measurement is xi, g, or a new observable: the 21cm line, CMB spectral distortions, or gravitational-wave damping.

## 1. INTRODUCTION

Paper 4 replaced cold dark matter with a superfluid aether and passed the acoustic scale, the CMB driving test, and the full C_l spectrum (Paper 5). Paper 6 simulated the aether as a Bose-Einstein condensate and validated the Gross-Pitaevskii equation three ways. But Papers 4–6 left one number open: the aether particle mass m. The Gross-Pitaevskii equation takes m as an input, so it cannot derive it. What the simulation gives is the exact degeneracy, m = hbar/(c·xi), where c is the Bogoliubov sound speed and xi is the healing length (vortex core size). Three unknowns — m, c, xi (equivalently g) — bound by one relation. This paper asks the only question that can break the degeneracy with current data: can the sound speed c_a be measured? The answer, from two independent datasets, is no — but the bound it gives is precise, and the reason the second test fails is itself a prediction of the theory.

## 2. THE LYMAN-ALPHA BOUND — c_a ≲ 14 km/s

The Lyman-alpha forest measures the linear matter power spectrum at z~3, at wavenumbers up to k = 2.52 Mpc^-1 — close to the aether Jeans scale at that redshift. The data are the eBOSS DR14 Lyman-alpha-inferred linear P_m(k, z=0) (Chabanier, Millea & Palanque-Delabrouille 2019, MNRAS 489, 2247; 19 k-bins, k = 0.208–2.52 Mpc^-1). The model is CAMB linear P(k) (Planck 2018, Paper 5 setup) times the Paper 4 growth suppression R(k; c_a)^2, where R = T(k;c_a)/T_CDM(k) from the Paper 4 Test 1 growth integrator (aether as a fluid with sound speed c_a; baryons track the aether after recombination). The integrator is verified: T/T_CDM = 0.9973 at k=0.2 h/Mpc, c_a=30 km/s, against Paper 4's 0.997.

Result: best fit c_a = 0, chi^2 = 9.97/19 — NO suppression detected; the aether is consistent with pressureless CDM on these scales. The 95% upper bound is c_a ≲ 14 km/s (68%: ≲ 9 km/s), ~14x tighter than Paper 4's ≲ 190 km/s. The Paper 4 density-scaling estimate c_a ≈ 31 km/s (cluster first-sound 599 km/s scaled as sqrt(rho)) is EXCLUDED at Delta-chi^2 = 26.8 (~5.2 sigma). The scaling does not hold, or the cluster sound speed does not scale that way. This is Falsification #17.

A correction to the framing, stated before running: the Jeans scale is k_J = H·sqrt(3·Omega_m/2)/c_a, set by the SOUND SPEED — not 1/xi. The quantity 1/xi is the Bogoliubov quantum-pressure crossover (k ~ sqrt(2)/xi). The two scales are related through c_a and m but are NOT the same, and CPQR (an interacting BEC with free g) has a degree of freedom fuzzy dark matter lacks: in FDM the Jeans scale is set by m alone; in CPQR it is set by c_a = sqrt(g·n/m), while xi = hbar/sqrt(m·g·n) is set by g and rho_a. So Lyman-alpha constrains c_a — hence the PRODUCT m·xi — not xi alone. The quantum-pressure scale k_Q(m) = (16·pi·G·rho_a·m^2/hbar^2)^(1/4) and 1/xi are both far above 2.52 Mpc^-1 for every allowed (m, xi): the healing length itself is NOT what Lyman-alpha probes.

## 3. THE DAMPING-TAIL NULL — 108x WEAKER THAN LYMAN-ALPHA

The Lyman-alpha bound is at z~3. The CMB damping tail (l > 1000) is the highest-redshift, highest-precision measurement of the sound speed that exists — it would measure c_a at recombination (z~1100). If c_a is constant, both measurements should agree; if c_a is lower at recombination, g or m is energy-dependent. The test: run the Paper 4 growth machinery integrated to recombination (not z=0), giving R_rec(k; c_a) = T(k;c_a)/T_CDM(k) at z~1100, and compute C_l(c_a)/C_l(0) ~ R_rec(k = l/chi_*)^2, with chi_* = 13,871 Mpc (CAMB, Paper 5 setup). Pre-registered bar: a measurement needs |dC_l/C_l| >= 1% at l~2000 for some c_a <= 14 km/s.

Result: the suppression at l=2000 is ZERO for every allowed c_a. c_a = 14 km/s: -0.00000 (zero to five decimals). c_a = 31 km/s: -0.00001. c_a = 100 km/s: -0.004%. c_a = 300 km/s: -0.04%. c_a = 1000 km/s: -0.44%. c_a = 3000 km/s: -3.9%. c_a = 7700 km/s: -23%. The damping tail's sensitivity is c_a ~ 1,513 km/s for a 1% effect at l=2000 — 108x WEAKER than Lyman-alpha. This is Falsification #18: the damping tail as a c_a probe fails.

Why: the Jeans scale EVOLVES. k_J(a) = a·H(a)·sqrt(1.5·Omega_m(a))/c_a scales as a^(-1/2) in matter domination, so k_J is LARGER at high redshift: k_J(z=1100) = 109 Mpc^-1 vs k_J(z=3) = 6.6 Mpc^-1 for c_a = 14 km/s. The damping tail probes k = l/chi_* ~ 0.15 Mpc^-1 — 700x below the Jeans scale at recombination — while Lyman-alpha probes k up to 2.5 Mpc^-1, close to k_J at z~3. At k = 2.5 Mpc^-1, c_a = 14 km/s suppresses the power by 18% (why Lyman-alpha sees it); at k = 0.145 Mpc^-1 it suppresses it by 0.0000% (why the CMB doesn't). The low-redshift probe wins because the Jeans scale moves to smaller k as the universe expands.

What the damping tail does give: an independent high-redshift bound, c_a(z~1100) ≲ 1,500 km/s, so g(z=1100)/g(z=3) ≲ 11,700. A real bound, but too weak to test the redshift dependence at the level that matters — and it cannot even falsify the already-dead 31 km/s estimate, which would leave a 0.001% footprint, a thousand times below Planck's precision. The aether is too cold to leave a footprint in the CMB damping tail. That is consistent with the theory (pressureless CDM on CMB scales), not a failure of it. The TEST is falsified as a c_a probe, not the theory.

## 4. THE CORRECTED DEGENERACY

Paper 6 stated the degeneracy as m = hbar/(sqrt(2)·c·xi). That carries a sqrt(2) convention error, found by re-running the GPE at cosmological density. Paper 6's header defined xi = hbar/sqrt(2·m·g·n0), but the dimensionless Gross-Pitaevskii equation's length unit is l = hbar/sqrt(m·g·n0) (from hbar^2/(2·m·l^2·g·n0) = 1/2). The measured vortex core (1.012 length units) and sound speed (1.019) are in units of l. The consistent degeneracy, with xi = l (the vortex core scale — the same xi the SPARC fit uses), is m = hbar/(c·xi) — no sqrt(2). Every Paper 6 surface number shifts by sqrt(2). The corrected degeneracy is:

m = hbar / (c · xi),  i.e.  m·xi ≳ 4.22e-3 eV·m  (c_a ≲ 14 km/s).

The cosmological GPE run also proves the "same g" route is not a derivation: re-running the GPE at rho_a = 2.26e-27 kg/m^3 reproduces Paper 6's three tests EXACTLY (the GPE is scale-free; density enters only through the unit conversion, which needs m and g as inputs), and the "same g" case (g from the cluster, c_cl = 599 km/s) gives c_a = 599/sqrt(374.3) = 30.96 km/s — exactly the Paper 4 sqrt(rho) scaling that Lyman-alpha excluded. "Run the GPE with the same g" IS the scaling assumption in GPE clothing. It does not derive the sound speed.

## 5. THE CONSTRAINT SURFACE

The mass problem is now a precise, bounded, one-parameter family. The constraints are:

- m < ~1 eV (CMB — the aether must be superfluid at recombination; Paper 5).
- xi ≲ 3 kpc (SPARC — the core fit is a null; large cores disfavoured; Falsification #16).
- c_a ≲ 14 km/s (Lyman-alpha, 95%; Falsification #17).
- m·xi ≳ 4.22e-3 eV·m (the corrected degeneracy at the Lyman-alpha bound).

Constraint surface at c = 14 km/s (the Lyman-alpha bound): m[eV] = 4.22e-3 / xi[m]. If m = 0.81 eV/c^2 (the BEC crossover) then xi = 5.2 mm — millimetre-scale vortex cores. If xi = 1 kpc (a galactic vortex core) then m = 1.4e-22 eV/c^2 — the fuzzy-dark-matter scale. If xi = 1 m then m = 4.22e-3 eV/c^2 — the axion window. If xi = lambda_e (the electron Compton wavelength, 2.43e-12 m) then m = 1.7e9 eV/c^2 — 1.7 GeV, far above the BEC crossover and inconsistent with the CMB constraint: the Compton-wavelength hypothesis FAILS (Falsification #15, corrected). At the superseded Paper 4 estimate c = 31 km/s the surface was m[eV] = 1.91e-3/xi[m] (xi = 2.36 mm for m = 0.81 eV); that estimate is excluded at 5.2 sigma.

The interaction strength is likewise bounded, not measured: g ≲ 2.76e-37 J·m^3 for m = 1 eV, and g ≲ 1.81e-37 J·m^3 for m = 0.81 eV (from g = c^2·m^2/rho_a at c = 14 km/s). The SPARC core fit adds the weakest bound of all (xi ≲ 3 kpc, i.e. m ≳ 4.6e-23 eV) — the aether behaves as a point-like object on kiloparsec scales, a consistency check, not a failure.

## 6. WHAT WOULD BREAK THE DEGENERACY

Four routes, honestly graded:

(a) A DIRECT MEASUREMENT OF xi. The vortex core size is the thing to measure. The SPARC fit is a null (the core is sub-resolution at galaxy scales); a probe at the core's own scale — millimetres to kiloparsecs — is needed. No existing dataset reaches it.

(b) A DIRECT MEASUREMENT OF g. The interaction strength is a free parameter in the GPE. The cluster memory model gives tau = R/sigma, which depends on the aether's microphysics, but cluster geometry is messy and the precision is not there.

(c) A MICROSCOPIC DERIVATION OF g. A theory of the aether microphysics that derives g (or the scattering length a_s) from first principles would close the mass problem outright. This is the real frontier — and a decade-long theoretical program, not a data analysis.

(d) A NEW OBSERVABLE that depends on xi or g independently of c_a. Three candidates, all future: the 21cm line (SKA, HERA) — at high redshift the aether's Jeans scale sits at different wavenumbers and the 21cm power spectrum is a new, high-k, high-z probe; CMB spectral distortions (PIXIE) — the aether's dissipation could create mu-type or y-type distortions; gravitational waves (LISA) — the aether's viscosity would damp gravitational waves. None of these is a current dataset. All are frontiers, not results.

There is no existing dataset that can measure xi or g directly. The damping tail was a ghost. Lyman-alpha is saturated. The SPARC fit is null. The GPE is scale-free. Everything that can be done with the current data has been done.

## 7. CONCLUSION

The Lyman-alpha forest bounds the aether sound speed to c_a ≲ 14 km/s. The CMB damping tail is 108x weaker and cannot measure it. The mass degeneracy is m·xi ≳ 4.22e-3 eV·m. The mass problem is bounded but not solved. The next measurement is xi, g, or a new observable (21cm, spectral distortions).

CPQR is complete as an effective field theory: seven papers, eighteen falsifications, and a constraint surface that is precise. The theory has survived every test current data can run — galaxies, clusters, the CMB, Lyman-alpha — and has been honest about every failure of its own estimates. The beast has done everything it can do with the data it has. The next frontier requires a new telescope, or a new theory.

## REFERENCES

- Paper 1: Brent, C. S. (2026). Crystal Prism Quantum Relativity Beats NFW. Zenodo. DOI 10.5281/zenodo.24703230.
- Paper 2: Brent, C. S. (2026). Vortex Memory and Cluster Mergers. CPQR Paper 2.
- Paper 3: Brent, C. S. (2026). The Aether in Three Dimensions: A Validated Superfluid Hydrodynamics Simulation of the Bullet Cluster. CPQR Paper 3.
- Paper 4: Brent, C. S. (2026). The Aether at the Beginning: CPQR Cosmology. Zenodo. DOI 10.5281/zenodo.24723631.
- Paper 5: Brent, C. S. (2026). The Aether at Recombination: Full CMB Power Spectrum Validation. CPQR Paper 5.
- Paper 6: Brent, C. S. (2026). The Aether as a Bose-Einstein Condensate: Mapping the Microscopic Parameter Space. CPQR Paper 6.
- Chabanier, Millea & Palanque-Delabrouille (2019). MNRAS 489, 2247; arXiv:1905.08103 (eBOSS DR14 Lyman-alpha P(k)).
- Planck Collaboration (2020). A&A 641, A6 (Planck 2018 cosmological parameters).
- Gross, E. P. (1961). Structure of a quantized vortex in boson systems. Il Nuovo Cimento 20, 454.
- Pitaevskii, L. P. (1961). Vortex lines in an imperfect Bose gas. Sov. Phys. JETP 13, 451.

## REPRODUCIBILITY

All scripts are in the CPQR GitHub repository (UCBF-Aether/Crystal-Prism-Quantum-Relativity-, main). The Lyman-alpha script is `lyalpha_xi_2026-12-01.py` (+ `lyalpha_refine_2026-12-01.py`); the damping-tail script is `damping_tail_ca_2026-12-01.py`; the SPARC xi fit is `fit_xi_sparc_2026-12-01.py`; the GPE scripts are `gpe_aether_2026-12-01.jl` and `gpe_aether_cosmological_2026-12-01.jl` (Julia 1.11.3, FFTW). All print to the console and write no files.

## FALSIFICATION LEDGER (PAPER 7)

- F17 (density-scaling sound speed, from Lyman-alpha): the Paper 4 estimate c_a ≈ 31 km/s (cluster first-sound 599 km/s scaled as sqrt(rho)) is EXCLUDED at Delta-chi^2 = 26.8 (~5.2 sigma). The 95% bound is c_a ≲ 14 km/s. CLOSED (as a failure).
- F18 (CMB damping tail as a c_a probe): the damping tail cannot measure c_a — at c_a = 14 km/s the suppression at l=2000 is -0.00000; sensitivity c_a ~ 1,500 km/s, 108x weaker than Lyman-alpha. CLOSED (as a failure of the probe, not the theory).
- F9 (Compton-wavelength healing length, from Paper 6, corrected): xi = lambda_e gives m = 1.7 GeV, inconsistent with the CMB bound m < ~1 eV. CLOSED (as a failure).
- F16 (SPARC core fit, from the SPARC xi fit): the core fit is a null — best xi = 0.50 kpc improves the fit by 0.22 pp, below the pre-registered bar. Bound only: xi ≲ 3 kpc. CLOSED (as a null).
- F19 (xi ~ M_bar^(-1/4) prediction, from the SPARC xi(M_bar) fit): the vortex-saturation route alpha*V_flat ~ c_a predicts xi ~ M_bar^(-1/4), but the fit finds best beta = 0.00 (no mass dependence) and beta = -0.25 is worse than beta = 0 at every xi_0; the mass bins go the wrong way (high-mass bin prefers xi = 1.00 kpc, low-mass 0.50 kpc). CLOSED (as a failure of the proposed route, not the theory).

