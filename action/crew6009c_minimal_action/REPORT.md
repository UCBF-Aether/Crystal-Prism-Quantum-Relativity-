# Crew 6009C — Minimal action for CPQR from the bridges

**Grade: PARTIAL (constructed candidate) / NOT SOLVED. Ledger untouched (84).**
Script `crew6009c.py`, `run.log`: **ALL PASS 27/27** dimensional/coefficient
checks. This crew writes the smallest action that contains every bridge
(GR 5990A, gauge 5990B, thermo 5990C, carrier 5991A, vortex field equation
6003A) with each coefficient labeled. It does not derive the coefficients
from architecture — by the Settings Theorem record, most are settings, and
the action makes that boundary explicit term by term. Known-form honesty:
the pieces are Einstein–Hilbert, Yang–Mills/Higgs/fermion, Maxwell-in-medium,
and AQUAL-type scalar forms. CPQR content is the sector identification
(frame/tick/bulk-phase), the staircase origin of the gauge/matter content,
and the vortex scalar as medium state — not new variational mathematics.

## The minimal action (IR effective layer)

Fields: frame metric `g_munu` (independent dynamical frame, P-frame-dyn),
gauge fields `A` for SU(3)xSU(2)xU(1) (staircase branching, 5990B),
fermions `psi` (three 27s -> three 16s), Higgs `H`, vortex scalar `Phi`
(medium potential state), baryonic density `rho_b`.

```
S = ∫ d^4x sqrt(-g) [ (c^4/16πG)(R − 2Λ)                       (1) frame/GR
                    − (1/4) Σ_i F_i^{aμν} F^a_{i μν}            (2) gauge
                    + Σ_ψ ψbar iγ^μ D_μ ψ                        (3) fermions
                    + |D_μ H|^2 − λ(|H|^2 − v^2/2)^2            (4) Higgs
                    − Σ_y y ψbar H ψ ]                           (5) Yukawa
  + ∫ d^3x dt [ −(a0^2/8πG) F(|∇Φ|^2/a0^2) − ρ_b Φ ]           (6) vortex
  + S_matter[ρ_b, Φ]        (baryons move in Φ; weak-field limit)
```
with `F(y) = y − 2√y + 2 ln(1+√y)`, so `F'(y) = μ(√y)`, `μ(x)=x/(1+x)`
(script-verified to <2.3e-7). Variation of (6) gives exactly the 6003A field
equation `div(μ(|∇Φ|/a0)∇Φ) = 4πGρ_b`; deep limit `g=√(g_N a0)`,
`Vf^4 = G Mbar a0` (script: 61.0/108.5/192.9 km/s at 1e9/1e10/1e11 Msun).
Photon sector is the U(1) part of (2) read through the carrier dictionary
5991A: `L=(ε_m/2)[E^2 − c_ph^2 B^2] − A_μJ^μ`, `c_ph^2=K/ρ`, impedance
`Z=√(μ_m/ε_m)` free (α-side). Thermodynamics is **not** a term: it is the
coarse-grained partition function of the mode content of (1)–(6),
`Z=Tr exp(−βH)`, giving 5990C's phonon `u=(π^2/10)(kT)^4/(ħc_s)^3`,
`P=u/3`, `w=1/3` (script CMB anchor u=4.1717e-14 J/m3, 3-branch/photon=1.5).

## Two layers, no double counting (the structural point)

- **UV origin layer (not added to S):** crystal elastic energy
  `(1/2)C_ijkl ε_ij ε_kl`, FCC ratios C11:C12:C44=2:1:1, C44=4.6205e34 Pa.
  This is where frame, tick, and sector menu come from. Adding it *and*
  Einstein–Hilbert as independent fundamental terms would double-count
  gravity; EH is its IR effective form under P-frame-dyn/P-LI (5994–5998).
  Script scale audit: C44/(a0^2/G)=2.8e44 — UV stiffness vs IR vortex
  coefficient `a0^2/8πG=6.49e-12 J/m3` (cosmic a0) are 44 orders apart;
  no term in S bridges that ratio, it is a named gap, same family as the
  zero-point/Λ gap in 5990C/5989.
- **IR layer S above:** what scores galaxies/clusters/light bending.
  Vortex scalar Φ is not an extra Newtonian potential added on top of GR:
  in the weak-field galaxy regime Φ *is* the potential baryons move in
  (AQUAL reading), while (1) carries tensor/frame dynamics, light cone,
  and cosmology. A fully covariant merger of (1)+(6) (TeVeS-style physical
  metric coupling) is **not** constructed here — that is the main open
  structural piece, and P-frame-dyn/P-LI remain named settings inside it.

## Coefficient audit (every number labeled)

| Term | Coefficient | Value/form | Label |
|---|---|---|---|
| (1) EH | c^4/16πG | 2.4077e42 J/m | G SETTING (c unit anchor) |
| (1) Λ | c^4Λ/16πG, Λ=8πGV0/c^4 | Λ=1.0909e-52 /m2 from V0=5.253229e-10 Pa | V0 SETTING (5989) |
| (1) frame dynamics | independent h, LI ray | — | P-frame-dyn/P-LI SETTING (5995/5998) |
| (2) gauge kinetic | 1/4 per group, couplings in D_μ | g1,g2,g3 at scale | structure DERIVED (5990B branching 248=78+8+81+81, 27=16+10+1, 12 generators); coupling VALUES SETTINGS; sin²θW=3/8 unification ANCHORED |
| (2) photon impedance | Z=√(μ_m/ε_m), ε_mμ_m=ρ/K | Z=376.73 Ω at measured α | P-Z = α SETTING (5992C); product fixed by P-tick |
| (2) carrier speed | c_ph^2=K/ρ, K=4/3 C44 | κ_s menu 3/4,1,3/2; bulk κ=2, γ=1 | ratios DERIVED given FCC; sector selection + P-tick/P-clock CONDITIONAL (5991A/5992A); Sun limb ≈1.75" consequence |
| (3) fermions | kinetic 1 | 3 generations from (27,3) | content DERIVED-branching; exotic 10+1 masses SETTING |
| (4) Higgs | λ, v | v≈246 GeV anchored | both SETTINGS (breaking scale) |
| (5) Yukawa | y_f | fermion masses | SETTINGS (mass pattern open) |
| (6) vortex | a0^2/8πG | 6.49e-12 J/m3 | a0 SETTING (cosmic 1.043442e-10 m/s2); F form chosen so μ=x/(1+x) — μ shape ANCHORED to scored law, not architecture-derived |
| (6) turn-on | β=0.887, r0 gas law | scored galaxy law | NOT in S: AQUAL Φ gives asymptotic BTFR, not β/r0 profile shape — empirical sector, named gap |
| thermo | kB, ħ in Z=Tr e^{−βH} | SI exact kB | kB/ħ SETTINGS/unit anchors (5990C); DOS/entropy form DERIVED |
| cluster sector | d=1 coherence, a0(z)=a0E(z), reservoir w | 6002–6008 | NOT in S: named settings/candidates on top of (6), unchanged |

Dimensional audit (script): all SI terms = kg m^-1 s^-2 (EH, Λ, εE², B²/μ,
εc²B², a0²/G, ρΦ, Cε², (kT)^4/(ħc)^3, ρv²), y dimensionless, ε₀μ₀c²
dimensionless; natural-unit terms all mass^4 (gauge, fermion, Higgs,
Yukawa, EH, vortex). 27/27 PASS. Two script dimension-vector errors
(ε₀, μ₀/B) were caught by the checks and fixed before final run — the
audit doing its job, recorded here rather than hidden.

## What this earns / does not earn

Earns: CPQR now has one written action whose every bridge is a limit or
sector of it — weak-field GR (γ=κ_s=1, κ=2), SM gauge content/charges,
QED photon with α as impedance setting, thermodynamics as coarse-graining,
galaxy vortex law as scalar variation with exact BTFR. A critic can now
attack a specific term/coefficient instead of a pile of bridges, and each
setting sits at a named place in S, which is the Settings Theorem made
variational.

Does not earn: derivation of any coefficient value from architecture
(G, Λ/V0, α, g_i, v, λ, y_f, a0, ħ, kB all settings/anchors); covariant
(1)+(6) merger; β/r0 profile; cluster d=1/a0(z)/reservoir; UV→IR ratio
2.8e44. Grade stays PARTIAL constructed candidate, ledger 84.

Upgrade path, in leverage order: (1) covariant physical-metric coupling
for Φ (close double-counting question formally); (2) derive F/μ shape or
β/r0 from medium dynamics so galaxy profile is in S, not beside it;
(3) derive P-frame-dyn/P-LI or accept as the action's named postulate;
(4) any coefficient derived inside S falsifies the settings boundary at
that term — the executable door, now with an address.
