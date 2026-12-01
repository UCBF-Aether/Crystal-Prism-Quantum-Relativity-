# PAPER 6 DRAFT — The Aether as a Bose-Einstein Condensate

**Title:** The Aether as a Bose-Einstein Condensate: Mapping the Microscopic Parameter Space

**Author:** Cory Stephen Brent

## ABSTRACT

Paper 5 left the aether particle mass m open: the BEC critical-temperature calculation gives a crossover (m* ~ 0.8 eV/c^2), not a derivation, because the aether's thermal history is unspecified and no equation in CPQR links m to the measured constants. This paper goes to the micro scale. The aether is simulated as a three-dimensional Bose-Einstein condensate governed by the Gross-Pitaevskii equation, solved by the split-step Fourier method on a 32^3 grid. The simulation is validated three ways: the uniform background is exactly stable; a vortex-antivortex pair carries exactly ±2π of circulation per core with a measured healing length of 1.012 healing lengths (analytic 1.000); and a plane-wave density modulation propagates at the Bogoliubov sound speed, measured 1.019 against an analytic 1.000. The Madelung transformation shows the Paper 3 hydrodynamics is the long-wavelength limit of this equation. The simulation does NOT derive m: the Gross-Pitaevskii equation takes m as an input. What it gives is the exact degeneracy, m = hbar/(c·xi), where c is the Bogoliubov sound speed and xi is the healing length (vortex core size). Given the cosmological density and the sound-speed constraint (c_a ≲ 14 km/s, Lyman-alpha 95%; the ~31 km/s density-scaling estimate is excluded at 5.2σ — Falsification #17), m is determined by xi — and xi is unmeasured. The mass problem is now a concrete, falsifiable target: measure the aether's vortex core size, or derive the interaction strength g from a microscopic theory. If m = 0.81 eV/c^2 (the BEC crossover) and c = 14 km/s (the Lyman-alpha bound), the vortex cores are millimetre-scale (xi = 5.2 mm). If the cores are kiloparsec-scale, m ~ 1.4e-22 eV/c^2 — the fuzzy-dark-matter scale. The core size sets the mass.

## 1. INTRODUCTION

Paper 5 closed the CMB (F2, F3) and derived a falsifiable a_0(z), but it left the aether particle mass m open. The BEC critical-temperature calculation gives a crossover — m* ~ 0.8 eV/c^2, the mass at which the critical temperature equals the photon temperature at recombination — not a derivation. Any m below ~0.8 eV is superfluid at recombination; any m above is normal. The calculation does not pin m down, it does not land near any known particle mass, and no equation in CPQR links m to alpha = 1.0441 or the G-factor 0.966535. This paper asks the question at the micro scale: if the aether is a superfluid, it is a Bose-Einstein condensate, and a condensate is governed by the Gross-Pitaevskii equation. Simulate it. Validate it. See what it gives — and what it does not.

## 2. THE GROSS-PITAEVSKII EQUATION

The aether wavefunction psi obeys i·hbar·dpsi/dt = (-hbar^2/2m·∇^2 + g·|psi|^2)·psi, where g = 4π·hbar^2·a_s/m is the interaction strength (a_s the s-wave scattering length) and n = |psi|^2 is the number density. In dimensionless units — length in units of the healing length xi = hbar/sqrt(m·g·n0), time in units of tau = hbar/(g·n0), psi in units of sqrt(n0) — the equation is i·dpsi/dt = (-1/2·∇^2 + (|psi|^2 - 1))·psi, with the uniform background psi = 1 as the ground state. The Madelung transformation (psi = sqrt(n)·exp(i·theta), velocity v = (hbar/m)·∇theta) turns this equation into the continuity equation plus an Euler equation with a quantum-pressure term — that is, the Paper 3 hydrodynamics is the long-wavelength limit of this equation. The quantum pressure vanishes at large scales, which is why the hydro works. The solver is the split-step Fourier method (spectrally accurate for the kinetic term): half-step nonlinear, full-step kinetic in Fourier space, half-step nonlinear. Grid 32^3, box 16 healing lengths, dt = 0.005. Script: `gpe_aether_2026-12-01.jl` (Julia 1.11.3, FFTW).

## 3. VALIDATION — THREE TESTS, THREE PASSES

(a) UNIFORM BACKGROUND. psi = 1 evolved for 2000 steps (t = 10): density min = max = mean = 1.000000, max |density - 1| = 0.0. Exactly stable. PASS. (b) VORTEX-ANTIVORTEX PAIR. A vortex at (+4, 0) and an antivortex at (-4, 0) — net zero circulation, so the phase is periodic on the box. Imaginary-time propagation converges the pair to the ground state (real-time relaxation does not converge the core — the dipole translates and the core breathes; measured xi 0.86 after 300 steps, 1.34 after 500 steps — so imaginary time is the correct method, and both wrong numbers are reported here). After imaginary-time relaxation: the core density is 0.0000 at the centre, recovering to 1 over ~2 healing lengths; the measured healing length (density = 1/2 radius) is xi = 1.012 against an analytic 1.000. The phase winding around each core is exactly ±2π (measured 6.283 and -6.283). PASS. (c) BOGOLIUBOV SOUND SPEED. A Gaussian bump is the wrong test — it wraps around the periodic box and the peak tracker finds the wrong pulse (measured 1.50 and 1.75, both artefacts, reported here). The robust test is a plane wave: a small sinusoidal density modulation (amplitude 0.05, one wavelength across the box), periodic by construction. The mode amplitude oscillates as cos(ωt); the first zero-crossing at t = 3.926 gives ω = 0.4001, k = 0.3927, so c = 1.019 against an analytic 1.000. PASS. All three tests pass. The solver is validated.

## 4. THE DEGENERACY — WHAT THE SIMULATION GIVES, AND WHAT IT DOES NOT

The Gross-Pitaevskii equation takes m as an input. It cannot derive m. What the simulation gives — validated by Sections 2-3 — is the exact degeneracy. The healing length is xi = hbar/(c·m), the sound speed is c = sqrt(g·n/m), and the mass density is rho_a = m·n. Eliminating g and n: m = hbar/(c·xi). Given rho_a (cosmology, 2.26e-27 kg/m^3) and c (constrained ≲14 km/s by Lyman-alpha; the ~31 km/s Paper 4 density-scaling estimate is excluded at 5.2σ — Falsification #17), m is determined by xi — and xi is UNMEASURED. The mass problem is now a concrete target: measure the aether's vortex core size, or derive the interaction strength g from a microscopic theory. Constraint surface (c = 14 km/s, the Lyman-alpha bound): m[eV] = 4.22e-3 / xi[m]. If m = 0.81 eV/c^2 (the BEC crossover) then xi = 5.2 mm — millimetre-scale vortex cores. If xi = 1 kpc (a galactic vortex core) then m = 1.4e-22 eV/c^2 — the fuzzy-dark-matter scale. If xi = 1 m then m = 4.22e-3 eV/c^2 — the axion window. If xi = lambda_e (the electron Compton wavelength, 2.43e-12 m) then m = 1.7e9 eV/c^2 — 1.7 GeV, far above the BEC crossover and inconsistent with the CMB constraint. At the superseded Paper 4 estimate c = 31 km/s the surface was m[eV] = 1.91e-3/xi[m] (xi = 2.36 mm for m = 0.81 eV); that estimate is excluded at 5.2σ by Lyman-alpha (Falsification #17). The Compton-wavelength hypothesis FAILS on the numbers. The core size sets the mass, and the core size is the thing to measure.

## 5. WHAT THIS PAPER ESTABLISHES, AND WHAT IT DOES NOT

ESTABLISHED: (a) The aether can be modelled as a Bose-Einstein condensate governed by the Gross-Pitaevskii equation, validated 3/3 (Section 3). (b) The Paper 3 hydrodynamics is the long-wavelength (Madelung) limit of that equation (Section 2). (c) The exact degeneracy m = hbar/(c·xi), with the full constraint surface (Section 4). (d) The electron-Compton-wavelength hypothesis for the healing length FAILS: it gives m = 1.7 GeV, inconsistent with the CMB bound m < ~1 eV. NOT ESTABLISHED: (a) The aether particle mass m — it is an input to the Gross-Pitaevskii equation, not an output. (b) The healing length xi — unmeasured. (c) The interaction strength g — a free parameter. (d) Any link between m and alpha, the G-factor, or the lepton masses — no equation exists. The mass problem is reframed, not closed.

## 6. CONCLUSION

The micro scale is the right place to look — and it gives a precise answer about what is missing. The aether as a Bose-Einstein condensate is a consistent quantum field theory, validated three ways, and its long-wavelength limit is exactly the hydrodynamics of Paper 3. But the simulation takes the mass as an input, so it cannot derive it. What it gives instead is the equation that would derive it: m = hbar/(c·xi). Two numbers stand between CPQR and the mass — the sound speed c (constrained, not measured) and the healing length xi (unmeasured). Measure either one independently and the mass follows. Until then, the mass problem is open, but it is open in a precise form: a one-parameter family, not a void. That is Paper 6. The next paper is the measurement.

## REFERENCES

- Paper 1: Brent, C. S. (2026). Crystal Prism Quantum Relativity Beats NFW. Zenodo. DOI 10.5281/zenodo.24703230.
- Paper 2: Brent, C. S. (2026). Vortex Memory and Cluster Mergers. CPQR Paper 2.
- Paper 3: Brent, C. S. (2026). The Aether in Three Dimensions: A Validated Superfluid Hydrodynamics Simulation of the Bullet Cluster. CPQR Paper 3.
- Paper 4: Brent, C. S. (2026). The Aether at the Beginning: CPQR Cosmology. Zenodo. DOI 10.5281/zenodo.24723631.
- Paper 5: Brent, C. S. (2026). The Aether at Recombination: Full CMB Power Spectrum Validation. CPQR Paper 5.
- Gross, E. P. (1961). Structure of a quantized vortex in boson systems. Il Nuovo Cimento 20, 454.
- Pitaevskii, L. P. (1961). Vortex lines in an imperfect Bose gas. Sov. Phys. JETP 13, 451.
- Madelung, E. (1927). Quantentheorie in hydrodynamischer Form. Z. Phys. 40, 322.

## FALSIFICATION LEDGER (PAPER 6)

- F9 (Compton-wavelength healing length): the aether's healing length equals the electron Compton wavelength (xi = lambda_e). FAIL — gives m = 1.7 GeV, inconsistent with the CMB bound m < ~1 eV (Section 4). CLOSED (as a failure).
- F17 (Paper 4 density-scaling sound speed): c_a ~ 31 km/s from the cluster first sound scaled as sqrt(rho). FAIL — Lyman-alpha (eBOSS DR14) gives c_a ≲ 14 km/s at 95%; the 31 km/s estimate is excluded at 5.2σ, Δχ² = 26.8 (Section 4). CLOSED (as a failure).
- F7 (superfluid transition, from Paper 5): the aether is a superfluid at recombination (z_crit > 1100). REFRAMED, still OPEN — now m = hbar/(c·xi); measuring xi or c closes it (Sections 4-5).

## REPRODUCIBILITY

All scripts are in the CPQR GitHub repository (UCBF-Aether/Crystal-Prism-Quantum-Relativity-, main). The GPE script is `gpe_aether_2026-12-01.jl` (Julia 1.11.3, FFTW 3.3.11). It runs all three validation tests and prints the constraint surface. It writes no files.
