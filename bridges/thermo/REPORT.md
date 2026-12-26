# Crew 5990C — Thermodynamics reduction bridge
Grade: BRIDGE CLOSED (reduction/compatibility), NOT a derivation of kB or hbar.
Ledger untouched; SOLVED/STATUS not edited.

## Explicit chain, every step labeled
1. CPQR v3.0 statistical vacuum = crystal/supersolid with countable modes
   (architecture premise; FCC ratios C11:C12:C44=2:1:1 already in record).
   [PREMISE]
2. Mode counting in 3D: DOS per acoustic branch g(w)=V w^2/(2 pi^2 c_s^3),
   3 branches. Pure geometry of a 3D medium. [DERIVED-form]
   Sector speed c_s = which elastic sector carries the wave [SETTING,
   Crew 5988A: bulk/phase for light; form below independent of value].
3. Entropy S = kB ln(Omega): counting states Omega from mode occupation.
   ln(Omega) dimensionless from architecture; kB converts to J/K.
   [DERIVED-form + kB SETTING/unit anchor, SI exact by definition]
4. Boltzmann weights: maximize S at fixed mean energy -> p ~ exp(-E/kT).
   Lagrange multiplier defines 1/T. [DERIVED-form, KNOWN-SCIENCE identity]
   Numeric: two-level p1/p0=e^-1=0.367879 at dE=kB T. PASS.
5. Temperature 1/T = dS/dE. Phonon gas S=(4/3)aVT^3, E=aVT^4 ->
   1/(dS/dE)=T exactly at T=1, 300 K. [DERIVED-form identity, verified]
6. Mode energy quantum E=hbar w, mean <E>=hbar w/(exp(hbar w/kT)-1).
   [hbar SETTING: architecture supplies modes/dispersion, not quantum of
   action]. Limits verified: hbar w/kT=0.01 -> <E>/kT=0.995 (equipartition,
   classical thermo recovered); =10 -> 0.000454 (freeze-out, third law).
7. Phonon spectrum integral: u = (pi^2/10)(kT)^4/(hbar c_s)^3 for 3 branches
   (photon 2 polarizations: pi^2/15, ratio exactly 1.5). Integral
   int x^3/(e^x-1)=pi^4/15 verified relerr 6.7e-14. [DERIVED-form]
   Consequences: P=u/3, w=1/3 (matches record: phonons w=1/3, SOLVED index
   2026-10-06); Cv=4aVT^3 Debye T^3 law. [KNOWN-SCIENCE recovered]
8. CMB anchor check (photon branch, c_s=c, T=2.725 K):
   u=4.1717e-14 J/m3, s=2.0412e-14 J/m3/K, n=410.5/cm3 — known values.
   [ANCHORED: T_CMB measured input, not derived]
9. Lattice cutoff: Debye T_D=hbar c_s kD/kB, kD=(6pi^2)^(1/3)/a.
   a=1e-10 m -> T_D=8.9e7 K; Planck a -> 5.5e32 K. Zero-point density
   ~hbar c/a^4 exceeds u_Lambda by 1e24 (atomic a) to 1e123 (Planck a):
   vacuum energy cancellation remains a SETTING, consistent with
   Crew 5989 dark-energy boundary. [SETTING: a, cancellation]

## Where settings enter (the honest boundary)
- kB: unit conversion ln(Omega)->J/K. Not derived; SI defines it exact.
- hbar: quantum of action setting mode energy. Not derived from staircase.
- c_s sector, lattice spacing a, T_CMB, zero-point cancellation: settings/anchors.
Architecture derives: mode counting, DOS w^2 form, entropy maximization ->
Boltzmann factor, T definition, Debye T^3, w=1/3, equipartition/freeze-out
limits. That is the reduction bridge: CPQR statistical vacuum turns into
standard thermodynamics in the many-mode limit, with exactly two named
constants (kB, hbar) imported at named steps.

Files: PREREG.md, bridge_thermo.py, run.log (stdlib only, rerun clean).
