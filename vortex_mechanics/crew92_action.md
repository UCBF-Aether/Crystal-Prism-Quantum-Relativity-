# Crew 92 — the parametrized action for the aether field (Dec 6, 2026)

**Status: SOLVED** (see §7 for the verdict and what it does NOT do).
Scripts: `crew92_action.py` (parts 1–3, 5–6), `crew92_reduction.py` (part 4),
`crew92_lambda.py` (part 3, the Λ recipe). Outputs: `crew92_reduction.csv`,
`crew92_solutions.npz`, `crew92_lambda.csv`. All numbers below are printed by
those scripts; nothing here is asserted without a script behind it.

## 0. What this is

A parametrized action (Lagrangian) for the aether field Φ whose Euler–Lagrange
equation IS the adopted field operator (Crew 6 u812, as implemented in
`crew25_field.py`), and whose galaxy-limit observable map IS the frozen vortex
law. It is a **parametrization, not a derivation**: every number that matters
enters as a measured input, stated as such (§1). It derives nothing new,
changes no score, leaves the 2/7 open, and buys no new predictions (§7).
Its value is the bridge the prereg names: a real T_μν makes the
aether-strain-energy-replaces-Λ computation a computation instead of an
assertion (§3).

## 1. The action, in full

The action is

    S = ∫ d⁴x √−g [ ℒ_Φ + ℒ_c ]

with, in the galactic rest frame,

    ℒ_Φ = − κ/(8πG·p) · a0^(2−p) · Z^(p/2),
    Z   = |∇Φ|² − (∂_tΦ)²/V² + ε²,
    ℒ_c = − Φ·J.

Every term defined:

| Symbol | Definition | Value / form | Status |
|---|---|---|---|
| Φ | aether scalar potential; Φ = a0·Rd·u, u the solver's dimensionless field | — | field |
| κ | capacity prefactor: the aether sector's energy-scale calibration. It cancels from the E–L equation and scales T_μν. | 0.8614 (f=1); 0.4307 (f=0.5) | MEASURED (Crew 49) |
| G | Newton's constant | 6.67430e-11 SI; 4.3009172706e-6 kpc(km/s)²/Msun | measured |
| a0 | critical acceleration (cosmic) | 1.043442e-10 m/s² = 3219 (km/s)²/kpc | MEASURED (E8, Nov 19). Note: 3219 is the rounded value the solvers use (exact 3219.73); the 2.2e-4 difference is irrelevant at this precision. |
| p | switch exponent, prescribed per galaxy: p(R) = 2 + 1/(1+exp(−(ln x − ln R0d)/W)), x = R/Rd, R0d = r0_gas/Rd, W = 0.48 | 2 → 3, logistic in ln R | W = 0.48 MEASURED; p(R) is the adopted operator's profile, prescribed, not derived |
| V | lattice constitutive velocity scale (the "speed of sound" of the aether) | 234 km/s | MEASURED (Cory's call, Dec 6) |
| Z | kinetic invariant; ε² is the solver's regulator (ε = 1e-3 × 90th percentile of \|∇u\|) | — | regulator, not physics |
| J | baryonic coupling: J = −(κ·a0/(8πG·Rd))·S(x) | S(x) = −4πρ(x)·w1(x), ρ(x) = e^(−x)/(4πx), w1(x) = v_d(x)/max v_d, v_d² = y²[I0(y)K0(y) − I1(y)K1(y)], y = x/2 (Freeman exponential-disk rotation shape) | prescribed source of the adopted operator |
| r0_gas | frozen Gas Law: log10(r0) = −0.015 + 0.682·log10(RHI) + 0.157·log10(Rdisk) − 0.318·gasfrac | — | FROZEN (Dec 3), untouched |
| τ | damping time | τ = V/a0 = 71.06 Myr (SI) / 71.08 Myr (astro) | MEASURED |
| k | D9 fixed-point constant | 1/2 | ASSUMED (Crew 22) |
| c_L | Lindemann fraction | 0.841 | MEASURED (8.4× the physical 0.10; §5f) |
| +0.052 dex | D9 form's calibration offset | — | MEASURED (Crew 56: +0.039 profile factor + 0.012 baseline − 0.006 D9 weight + 0.007 residual) |

The Euler–Lagrange equation (static radial; derived by sympy in
`crew92_action.py` part 1, difference from the target operator exactly 0) is

    ∇·( a0^(2−p) · |∇Φ|^(p−2) · ∇Φ ) = (8πG/κ)·J.

With Φ = a0·Rd·u and R = Rd·x this is

    ∇_x·( σ ∇_x u ) = −S(x),   σ = (|∇_x u|² + ε²)^((p−2)/2),

which is `crew25_field.solve_spherical_var` — the adopted operator, exactly.

**Sign subtlety, verified numerically (Dec 6).** The solver's discrete
operator is −∇·(σ∇u): the matrix equation A·u = b with b = S(x)·vol means
∇·(σ∇u) = −S(x) = +4πρ(x)·w1(x) > 0. (Decisive test: for u = r²/6,
A·u/vol ≈ −1, i.e. the matrix implements −∇².) The outer boundary condition
is Dirichlet u = 0 at RMAX — the `diag += σ·A/dr` term is a ghost-cell
coupling with ghost value 0, not a zero-flux condition (A·1 has only the
last row nonzero). Consequently J > 0 and Φ = a0·Rd·u < 0, so Φ·J < 0.
The observable a = |∇u| is unaffected by the sign.

**Observable map (the galaxy limit).** The field's observable is

    Vv = Vf · sqrt( (a·Robs) / Vf2 ),
    Vf = (G·Mbar·a0)^(1/4)  (BTFR),
    Vf2 = median(a·Rphys) over the annulus Rc ∈ [8·R0d, 12·R0d] (u ∈ [8,12]),
    Vpred = sqrt(Vbar² + Vv²),

with the saturation guard a = Vf2/Robs beyond the grid (Vv = Vf exactly).
The vortex law Vv = Vf·(1 − exp(−(R/r0)^0.9)) is the action's PRESCRIBED
calibration profile: it is an input, not derived from the action. The field
Vv and the formula Vv_law are DIFFERENT functions (measured: they differ by
a median 6.47% of Vf on SPARC; §4). The action carries both.

**Normalization diagnostic.** N = Vf²/(a0·Vf2) measures how the annulus
normalization compares to Vf²/a0. Over SPARC it is median 1.52, range
0.31–6.42 — it is a diagnostic of the normalization, not a prediction, and
the map is self-consistent regardless of N (Vv = Vf at the annulus by
construction).

## 2. The energy-momentum tensor T_μν

Metric variation (sympy, `crew92_action.py` part 2; T_rr and T_tt checked
against the hand formula, difference exactly 0):

    T_μν = g_μν (ℒ_Φ − Φ·J)
         + (κ/(8πG)) · a0^(2−p) · Z^((p−2)/2) · ∂_μΦ ∂_νΦ.

Static spherical (Z = |∇Φ|², Φ′ = dΦ/dR):

    ρ   = −T⁰₀ = (κ/(8πG·p)) · a0^(2−p)|∇Φ|^p + Φ·J,
    p_r =  Tʳ_r = (κ/(8πG))·(1 − 1/p) · a0^(2−p)|∇Φ|^p − Φ·J,
    p_t =  T^θ_θ = −(κ/(8πG·p)) · a0^(2−p)|∇Φ|^p − Φ·J.

ρ contains Φ·J, which shifts by c·J under the gauge Φ → Φ + c. The
GAUGE-INVARIANT strain density is the gradient part only:

    ρ_strain = (κ/(8πG·p)) · a0^(2−p)|∇Φ|^p  (> 0, positive-definite).

The Λ recipe (§3) uses ρ_strain, never ρ_total. The coupling term Φ·J < 0
(J > 0, Φ < 0), so it lowers ρ. Integrated over a galaxy the total aether
energy is NEGATIVE — binding energy (§5d). The strain part alone is the
positive, gauge-invariant energy.

## 3. Strain-energy density and its map to an effective Λ

Recipe (`crew92_lambda.py`; anyone can run it — it loads
`crew92_solutions.npz` or re-solves):

1. Solve the action's E–L equation per galaxy (§1).
2. ρ_strain(R) = (κ/(8πG·p(R)))·a0^(2−p(R))·|∇Φ|^p(R), |∇Φ| = a0·a(R).
   In astro units this is an energy density, Msun(km/s)²/kpc³.
3. E_strain(R_cut) = ∫₀^Rcut ρ_strain·4πR²dR on the grid, plus the analytic
   p=3 log tail beyond the grid edge (ρ ~ 1/R³ there):
   tail = 4π·ρ_edge·R_edge³·ln(R_cut/R_edge).
4. Cosmic mean: ⟨ρc²⟩ = n_gal·⟨E_strain⟩, n_gal = φ* = 0.01·h³ Mpc⁻³
   (Schechter L* density, h = 0.674 → 0.00306 Mpc⁻³, cell 327 Mpc³).
   SPARC is not volume-limited; median and mean are both reported.
5. Λ_eff = 8πG⟨ρ⟩/c², compared with Λ_obs from Planck 2018
   (H0 = 67.4 km/s/Mpc, Ω_Λ = 0.685): Λ_obs = 1.091e-52 m⁻²,
   ρ_Λc² = 5.253e-10 J/m³.
6. Background strain: the uniform |∇Φ|_bg that would carry ρ_Λ in the
   p=3 regime: |∇Φ|_bg = (24πG·a0·ρ_Λc²/κ)^(1/3).
7. Equation of state of the strain part: w_strain = (p−3)/3 exactly
   (w = 0 at p=3, w = −1/3 at p=2). The strain energy does NOT have a
   vacuum equation of state. The Λ map is an ENERGY-DENSITY comparison
   only, not a full Λ.

Numbers (script-printed, 168 SPARC galaxies):

| Quantity | Value |
|---|---|
| E_strain(1 Mpc) per galaxy | median 1.838e13, mean 1.235e14 Msun(km/s)²; range [1.21e10, 5.73e15] |
| E_strain(c/H0) per galaxy | median 4.885e13, mean 4.006e14 Msun(km/s)² |
| E_strain(100 kpc) per galaxy | median 9.873e12 Msun(km/s)² |
| E_strain(1 Mpc)/c² over Mbar | median 2.623e-08 (mass-equivalent fraction of the baryonic mass) |
| energy-weighted w_strain (grid) | median −0.042 |
| ρ_strain at 100 kpc | median 7.993e5 Msun(km/s)²/kpc³ |
| uniform background \|∇Φ\| for ρ_Λ (p=3) | 6.842e-10 m/s² = 6.56 × a0 |
| Λ_eff/Λ_obs, R_cut = 1 Mpc | 7.25e-12 (median E), 4.87e-11 (mean E) |
| Λ_eff/Λ_obs, R_cut = c/H0 | 1.93e-11 (median E), 1.58e-10 (mean E) |

Reading: the galactic vortex strain energy is ~10 orders of magnitude below
Λ_obs even integrating the 1/R³ tail out to the Hubble radius (the log
divergence buys only a factor ~3 from 1 Mpc to c/H0). A uniform background
strain of ~6.6×a0 would be needed to carry ρ_Λ — an energy-scale
characterization, not a force field, and the microphysics of such a uniform
strain is unstated. The strain part's equation of state (w ≈ 0 in the outer
regime) is dust-like, not vacuum-like: this map does not produce w = −1.

## 4. Galaxy-limit reduction check

`crew92_reduction.py` — fresh E–L solves for all 168 SPARC galaxies in the
saved Crew 85 V0 diag, locked numbers recomputed with no refitting.
**Result: PASSED.** (`crew92_reduction.csv`, `crew92_solutions.npz`.)

| Check | Result | Locked |
|---|---|---|
| (1) fresh E–L solves vs saved Vpred | max \|Vpred_fresh − Vpred_diag\| = 2.13e-09 km/s over all points; max \|Vpred_law diff\| = 0 | < 1e-6 km/s |
| (2) field median % (n=168) | 10.98 | 10.98 |
| (2) Gas-law median % (n=168, catalog Vf) | 10.95 | 10.95 |
| (2) field pooled RMSE | 23.56 km/s | 23.56 |
| (2) Gas pooled RMSE | 26.15 km/s | 26.15 |
| (2) field per-galaxy RMSE median | 12.65 km/s | 12.65 |
| (3) gaslaw pure median (score_benchmark) | 11.13 | 11.13 |
| (3) zeroknob pure median | 11.33 | 11.33 |
| (3) mond_cosmic pure median | 11.54 | 11.54 |
| (3b) control (I1 + catalog Mbar + CK) median / MOM | 11.35 / 18.47 | 11.35 / 18.47 |
| (4) BTFR: diag Vf_BTFR vs (G·Mbar·a0)^(1/4) | max rel diff 0.000e+00 | exact |
| (5) zero-knob fiducial (Mbar=1e10, Rd=1) | 3.8326 kpc | 3.833 |
| (5) L11 prefactor at c_L=0.841 | 1.0438 | 1.0437 needed for 4.0 kpc |
| (5) fitted norm = fiducial × prefactor | 4.0005 kpc | 4.0 |
| (6) field Vv vs formula Vv_law | median \|Δ\|/Vf = 0.0647, mean 0.0703, p90 0.1410 | measured difference, quantified |

Notes on (3b): the Crew 52 control is r0 = (G·I1·V/(CK·a0^1.5))^(2/7)
with I1 = 2·Mbar_cat·Rdisk and CK = (4π/7)·k, k = 1/2 — the CK factor
divides a0^1.5 INSIDE (fiducial norm 3.953 kpc, not 3.833). The
catalog-Mbar zero-knob form WITHOUT the CK factor scores 11.66/18.54
(the Crew 14 control-convention number); the CK factor is what makes
11.35/18.47. MOM here is the mean of per-galaxy medians.

Reading of the reduction, stated precisely: (a) the E–L equation ≡ the
adopted operator (exact); fresh solves reproduce the saved Vpred;
(b) BTFR exact; (c) the vortex law is the action's PRESCRIBED calibration
profile (input, NOT derived) — the field Vv and the formula Vv_law are
different functions, and the check verifies BOTH locked scoreboards from
the same inputs with no refitting while quantifying the difference;
(d) the zero-knob form is reproduced exactly (fiducial 3.833 kpc); the
4.0 kpc fitted norm differs by the measured factor 1.0437 = the
c_L = 0.841 calibration (stated, not derived).

## 5. Conservation laws + stability

`crew92_action.py` part 5, all script-checked.

**(a) Conservation.** Static ⇒ T^0i = 0 exactly. The aether sector alone
is not conserved — it cannot be, because p(R) and J(R) are prescribed
backgrounds. The exact statement, checked numerically on NGC3198:

    (∇·T)^r = dp_r/dR + (2/R)(p_r − p_t) = +(∂ℒ/∂R)_expl,
    (∂ℒ/∂R)_expl = ℒ_Φ·[−1/p + (1/2)ln(Z/a0²)]·(dp/dR) − Φ·(dJ/dR).

Numerical check: max|divT − (∂ℒ/∂R)_expl| / max|.| = **3.502e-05**
(interior annulus 1 kpc < R < 125 kpc). The explicit x-dependence
(p(R), J(R) prescribed) is exactly the non-conservation of the aether
sector alone; it vanishes only if the background is promoted to dynamical
fields (§6). Sign note: the textbook identity carries a minus sign for the
CANONICAL tensor; this action's static part is negative-definite, so the
Hilbert tensor used here is minus the canonical one and the identity flips
sign. (With the minus sign the discrepancy is exactly 2.000 — the two
sides are equal and opposite.)

**(b) No ghost.** Time-kinetic coefficient (sympy):
d²ℒ/d(Φ̇)² at Φ̇=0 = κ·a0^(2−p)·Z^((p−2)/2)/(8πG·V²) > 0
(numeric at p=2.5: 6.259e-07 > 0). Positive kinetic energy — no ghost.

**(c) No gradient instability; no superluminality.** For ℒ = f(Z),
2Z0·f′′/f′ = p − 2 (sympy), so the characteristic speeds are transverse V
and longitudinal V√(p−1):

| p | c_parallel | c_transverse |
|---|---|---|
| 2.0 | 234 km/s | 234 km/s |
| 2.5 | 287 km/s | 234 km/s |
| 3.0 | 331 km/s | 234 km/s |

All real (no gradient instability) and ≪ c = 299792 km/s. The "max speed"
is V√(p−1), not V. The ε-regularization keeps the coefficients finite at
Z → 0; the continuum limit is degenerate at the centre for p > 2 without
it (honest caveat, §6).

**(d) Hamiltonian / total energy.** NGC3198: ∫ρ_strain dV = +2.297e13
Msun(km/s)² (> 0, positive-definite); ∫ρ_total dV = −4.193e13
Msun(km/s)² (< 0). The aether sector's total energy is NEGATIVE — binding
energy, as expected for a gravitationally bound configuration; min ρ_total
on the grid is −5.314e11. Only the strain part is positive-definite.

**(e) Damping.** Rate 1/τ = a0/V = 1.407e-08 /yr; damping length
V²/a0 = 17.01 kpc.

**(f) Lindemann check (L11 strain form, Crew 57 algebra reproduced).**
u_disp(R) = 2·(G·I1/R³)·τ/ω(R), ω² = 4πa0/(3R), fiducial Mbar=1e10,
Rd=1: u/R at the zero-knob r0 = 3.833 kpc is 0.9772 = 2√(3/(4π))
exactly; the radius where u/R = 0.841 (measured c_L) is 4.001 kpc (the
fitted norm); the radius where u/R = 0.10 (physical Lindemann) is
7.351 kpc (Crew 57's number). So c_L = 0.841 is a MEASURED calibration,
8.4× the physical Lindemann fraction — the lattice at the turn-on is
strained 8.4× beyond any physical crystal's melting point, if c_L = 0.10
meant anything physical here. It does not; it is a calibration.

## 6. What this action does NOT do

- It derives NOTHING new. Every number that matters (V, the 0.9 switch, k,
  the capacity prefactor, τ, c_L, the +0.052 dex offset) enters as a
  MEASURED input, stated as such.
- It changes NO score. The galaxy limit is the adopted operator and the
  frozen Gas Law / zero-knob, reproduced exactly.
- It leaves the 2/7 OPEN. No derivation of the exponent, the norm, or the
  prefactor is in this action.
- It buys NO new predictions. It is a parametrization, not a mechanism:
  p(R), w1(x), S(x) are prescribed per galaxy.
- It is NOT diffeomorphism-invariant as a fundamental action: it is an
  effective action in the galactic rest frame, with p(R) and the source
  prescribed, not dynamical. The aether sector alone is not conserved (§5a);
  conservation is restored only if the background is promoted to dynamical
  fields, which this action does not do.
- It does NOT derive w = −1. The strain part has w = (p−3)/3 (0 at p=3,
  −1/3 at p=2): the Λ map is an energy-density comparison only, not a full Λ.
- The total aether energy is gauge-dependent through Φ·J and is NEGATIVE
  (binding energy); only the strain part is positive-definite and
  gauge-invariant.
- The field is degenerate at ∇Φ = 0 without the ε regulator (p > 2); the
  continuum limit at the centre needs it.
- The background-strain Λ reading needs a uniform strain whose
  microphysics is unstated; the galactic strain energy is ~1e-11 of Λ_obs
  (median, 1 Mpc) to ~1e-10 (mean, c/H0).
- It does NOT touch the frozen Gas Law or the zero-knob solver.

## 7. Verdict

**SOLVED.** The action (§1) + T_μν (§2) + Λ recipe (§3) + reduction check
(§4) are all delivered; the reduction reproduces the locked numbers
exactly; the Λ computation runs by script with printed numbers. Stated
plainly, as the prereg requires: it derives nothing new, changes no score,
leaves the 2/7 open, and buys no new predictions. Its value is the bridge:
a real T_μν makes aether-strain-energy-replaces-Λ computable instead of
asserted — and the computation says the galactic strain energy is ~10
orders of magnitude too small to be Λ, with a dust-like equation of state
rather than a vacuum one. That is a measurement of the idea, not a
vindication of it.
