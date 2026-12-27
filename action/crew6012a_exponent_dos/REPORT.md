# Crew 6012A — Derive n=π/2 from DOS/free-energy integral

**Grade: PARTIAL (obstruction located) / NOT SOLVED by preregistered bar.
Ledger untouched (84).** PREREG.md before run; crew6012a.py + run.log,
fit convention validated against 6011B (μ1 β=0.57 vs 0.566, μ_{π/2}
β=0.89, k=1.27, rms 0.036 — matches).

## Routes tested (thermo bridge steps 2,6,7,9 cited)

1. **Power counting:** DOS in d dims g(ω)∝ω^{d−1}, u∝T^{d+1}, Cv∝T^d —
   exponents are integers set by dimension. Bridge values (3 branches,
   ω² DOS, T⁴, phonon/photon ratio 3/2) give candidate n=2,3,3/2
   (6011B: β=1.082/1.395/0.852), never π/2. π enters DOS/free-energy
   integrals only in coefficients: g(ω)=Vω²/(2π²c³) (step 2),
   ∫x³/(eˣ−1)=π⁴/15 (step 7, script 6.493939 exact).
2. **Positive averaging broadens, never sharpens:** mode/shell/angular
   averaging is a positive scale-mixture of μ1. Lognormal mixtures
   σ=0.25/0.5/1.0 give β=0.55/0.52/0.37 — all below μ1's 0.57, moving
   away from 0.887. Sharpness needed: d²lnμ/d(lnx)²=−n/4=−0.393 at x=1
   for n=π/2 vs −0.250 for μ1 (script exact). Sharpening requires
   cooperative/nonlinear mode coupling, which no bridge step supplies.
3. **π/2 does occur in a real integral — as a coefficient:**
   ∫₀^∞[1−k²/(k²+m²)]dk=(π/2)m exactly (script ratio 1.570796 at
   m=0.5,1,2). This is the mode-determinant/free-energy derivative:
   in 3D it generates the nonanalytic m³ term (deep-limit F∝y^{3/2},
   BTFR exponent 3/2 from dimension) with π in its coefficient, absorbed
   into a0's definition. Moving that π/2 from coefficient slot to
   exponent slot in μ_n is exactly the naming trick the task forbids;
   no bridge premise identifies the two slots.
4. **Logistic/Fermi reading:** μ_nⁿ=1/(1+x^{−n}) is a Fermi function with
   slope n=Δ/(kT). Bridge steps 4/6 fix the form exp(−E/kT), not Δ or T
   for the vortex sector; n=π/2 iff T is chosen accordingly — a setting.

## Verdict / upgrade

n=π/2 is **not derived**; P-exponent (6011B) stands as a named setting,
now with obstruction: DOS integrals put π in coefficients and integers
in exponents, positive averaging broadens. Upgrade requires a genuinely
cooperative crystal mechanism (nonlinear elasticity/mode coupling with
computed crossover function, β fit 0.887±0.02, no chosen ratio), or
accept n≈1.57 as setting beside β/r0. Q2/EFE failure at β-matching n
(6011B: ~4.2× Park 2σ upper) unchanged; WALLABY loss unchanged.
