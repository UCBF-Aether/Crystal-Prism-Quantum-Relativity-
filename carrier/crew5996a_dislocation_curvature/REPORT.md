# Crew 5996A — dislocation/defect curvature

**Grade: PARTIAL — independent curvature/torsion DOF derived exact,
escaping 5995B compatibility; propagating massless TT modes at c_EM
NOT derived. Defects supply a C1-like source DOF, not C2/C3 of
5995C's P-frame-dyn. Ledger untouched; SOLVED/STATUS not edited.**
Preregistration `PREREG.md` (partial bar met). Script `crew5996a.py`,
log `run.log`, stdlib only, rerun identical.

Read: 5995B (compatibility obstruction, defects named as upgrade
route (a)), 5995C (fork exact, P-frame-dyn C1+C2+C3 minimal).
Imported known science, credited, not CPQR mathematics:
Kröner/Kondo/Bilby incompatibility theory, Einstein–Cartan and
teleparallel (TEGR) torsion, Kleinert defect gauge theory.

## What defects genuinely give (script §§1–3)

1. **Torsion flux, exact.** Screw dislocation u_z = bθ/2π: Burgers
   circuit ∮∇u·dl = b (script §1, err 5e-12 numerical). Dislocation
   density α_ij = ε_ikl ∂_k β_lj (β = plastic distortion) is the
   torsion-like flux density, ∂_iα_ij = 0 (lines cannot end in the
   bulk). This DOF is independent of sym(∂u): it is precisely the
   part of distortion no single-valued displacement can produce.
2. **Curvature = incompatibility, exact identity.** η_ij =
   ε_ikmε_jln∂_k∂_l e_mn (curl curl e) equals the spatial linearized
   Einstein tensor of g = I+2e (script §2, random quadratic e,
   max|η−G| = 4.4e-16, sign by convention; η symmetric exact).
   Compatible strain gives η ≡ 0 — 5995B's Riemann ≡ 0 — while
   defect-carrying incompatible strain gives η ≠ 0. **The
   compatibility obstruction is genuinely escaped**: a defected
   crystal has independent curvature-like DOF, divergence-free like
   an Einstein tensor (Bianchi analogue ∂_iη_ij = 0).
3. **Static TT curvature patterns exist.** At fixed k∥z, e→η has
   rank exactly 3 (image η_xx, η_yy, η_xy; script §3, rational
   ranks), so TT amplitudes (η_xx−η_yy, η_xy) can be nonzero.
   But η(k) is algebraic in e(k) — it has no ω-pole of its own.
   Time dependence is slaved to phonon poles (ω = c_Lk, c_Tk) or
   defect-motion poles (§4). Curvature pattern ≠ propagating mode.

## Why TT propagation / masslessness / single cone fail

4. **Speed: defect waves ride at c_T, ξ = 0.866025.** Screw-line
   tension and mass-per-length both carry (μb²/4π)ln(R/r₀) vs
   (ρb²/4π)ln(R/r₀) (Kleinert), log cancels, v_line = c_T exactly
   (script §4, three log values). On the FCC menu that is
   c_T/c_EM = √(3/4) — the composite branch of 5995C, already
   excluded by GW170817, not M_ind. Edge lines change O(1)
   factors, not the sector speed.
5. **Polarization: wrong helicity.** Line displacement is a
   transverse 2-vector (helicity ±1 content). The dual gauge
   description (Kalb–Ramond 2-form) has DOF = C(2,2) = 1 in 4D,
   dual to a scalar (script §5); its gauge invariance protects
   that scalar's masslessness, not a spin-2. Einstein–Cartan
   torsion is algebraic/non-propagating. No route from defect
   kinematics to helicity ±2 was found; TT content appears only
   as static η pattern (§3), sourced, not radiated.
6. **Masslessness unprotected for the line mode.** Unpinned line
   translation is a Goldstone mode — massless, but vector, at
   c_T. Generic lattice (Peierls) pinning gaps it: ω_gap =
   0.07–0.70 c_T/a for U₀/(μb²) = 1e-4–1e-2 (script §6).
   Nothing in defect gauge invariance forbids the pinning term.
7. **Riemann vs torsion is a connection/action choice.**
   Dislocation = torsion flux (Burgers b); disclination = Riemann
   flux (Frank Ω, ∫R dA = Ω, script §7), but isolated
   disclination energy diverges ∝ μΩ²R², so they are suppressed
   and screen into dislocation pairs. Pure dislocation in the
   Weitzenböck connection has Riemann ≡ 0, torsion ≠ 0 by
   construction; Levi-Civita of g = I+2e has Riemann ~ η.
   Choosing the TEGR torsion-scalar action (= Einstein–Hilbert)
   does yield TT at c — but that coefficient tuning is exactly
   P-frame-dyn C1+C2+C3 imported, not the crystal's elastic
   energy. Defect existence does not select the action.

## Countermodels (all satisfy bridge premises + defects)

- **M_defect**: defected crystal, elastic action. η ≠ 0, torsion
  flux b, waves = phonons + line modes at c_T/c_L, helicity
  ±1/scalar-dual, ξ = 0.866025, extra polarizations.
- **M_pinned**: M_defect + Peierls pinning: defect mode gapped.
- **M_soup**: random defect soup: η correlations screened,
  curvature noise with no coherent TT pole (5995B §7 analogue).
- **M_TEGR**: torsion action tuned to EH: TT, ξ = 1 — premise
  imported, not derived; witnesses that the gap is action
  selection, not defect kinematics.

## Honest labels

Derived/script-checked: Burgers flux; η = linearized Einstein
tensor identity; rank-3 e→η image and static TT pattern;
v_line = c_T exact (log cancellation); 2-form DOF = 1; pinning
gap scaling; disclination ∫R dA = Ω. Imported/anchored:
Kröner/Kleinert/TEGR forms, FCC menu ξ, GW170817 selector.
Setting remaining: P-frame-dyn C2 (gauge spin-2 dynamics) + C3
(single cone) — defects neither supply nor shrink them; they
convert C1 from "independent h" to "independent curvature
source," which is real progress on kinematics and none on
dynamics. Prediction table of 5995C unchanged: defect branch
predicts ξ−1 = −0.133975 and extra polarizations, already
excluded; any confirmed scalar/vector GW mode would revive
defect/composite content and kill independent-massless.
Upgrade path: derive action selection (why torsion-scalar
coefficients take TEGR values from crystal energetics) — a
coefficient-tuning derivation, not more defect kinematics.
Do not reopen averaging/RG (5994C) or density-ratio (5993C).
