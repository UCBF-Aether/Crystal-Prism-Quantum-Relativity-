# Crew 6011C — Action assembled from the bridges, term by term

**Grade: PARTIAL (constructed candidate) / NOT SOLVED. Ledger untouched (84).**
`PREREG.md` written before checks; `crew6011c.py` stdlib only, **21/21 checks
pass**, rerun identical. Read in full: bridges README + GR 5990A + gauge
5990B + thermo 5990C, with 6009A/C action candidates and 6010A/B/C debts
incorporated. Known-form honesty: Einstein-Hilbert, Yang-Mills/Higgs/fermion,
disformal scalar-tensor/khronometric tick, and AQUAL-type scalar are known
forms. CPQR content is the identification of sectors (frame/tick/vortex/
staircase content), the bridge mapping, and the settings boundary — not new
variational mathematics, and not derivation of coefficient values.

## The assembled action (one IR action; UV/dictionary layers are not terms)

Fields: frame metric `g`, tick scalar `theta` (unit timelike `U` from
`grad theta`), vortex scalar `Phi` (`phi=Phi/c^2`), SM gauge/fermion/Higgs
fields. Matter and gauge fields couple **once**, to the disformal physical
metric of 6010A:

```
tilde g_munu = exp(-2 alpha phi) g_munu - 2 sinh(2 alpha phi) U_mu U_nu

S = (c^4/16piG*) ∫d4x sqrt(-g) (R - 2Lambda)                    (1) frame
  + S_tick[theta,g]                                             (2) tick
  - ∫d4x sqrt(-g) (a0^2/(8piG c^2)) F(h^munu d_mu Phi d_nu Phi/(s a0)^2)
                                                                (3) vortex
  + ∫d4x sqrt(-tilde g) [ -1/4 Σ_i F_i^2                        (4) gauge
                          + Σ_psi psibar i gamma·D psi          (5) fermions
                          + |D H|^2 - λ(|H|^2-v^2/2)^2          (6) Higgs
                          - Σ_y y psibar H psi ]                (7) Yukawa
h^munu = g^munu + U^mu U^nu,  F(y)=y-2√y+2ln(1+√y),  F'(y)=mu(√y), mu(x)=x/(1+x)
Thermodynamics: Z = Tr exp(-beta H) of the modes of (1)-(7). Not a term.
```

`Phi` is auxiliary/elliptic (`h^00=0` in the tick frame, 6010A), DOF
tensor 2 + tick 1 + Phi 0 + photon 2 (script audit); pure-TT remains
conditional on the tick sector (`P-degenerate`/P-frame-dyn/P-LI settings).
`S_tick` is **not constructed**: 6010A proved the tradeoff (below) and priced
the missing piece as **P-screen-E**. This assembly therefore has an explicit
hole at term (2), stated rather than papered over.

## Term-by-term bridge mapping (28 steps, one primary slot each)

### GR bridge 5990A -> weak-field limit of (1)+(2)+(3) via tilde g
| Step | Slot in S | Label carried |
|---|---|---|
| 1. 1/r potential profile | Scalar flux of (1)+(3), sourced by matter through tilde g coupling — no separate `-rho_b Phi` term | Anchored profile; junction is the 6010A tradeoff |
| 2. Clock kappa_t=1 | tilde g_00 expansion / tick theta dictionary | Anchored redshift coefficient |
| 3. g00=-(1-2s) | Derived expansion of tilde g | Derived given step 2 |
| 4. Ruler kappa_s=rho c^2/K | tilde g_ij spatial expansion | Derived given premises; anisotropy tension (5988C) carried |
| 5. FCC ratios, kappa_s menu 3/4,1,3/2 | UV origin of sector menu — **not an elastic term in S** | Derived given FCC premise |
| 6. Bulk/phase sector selection | Carrier dictionary for photon in term (4) + P-tick premise | Conditional (hybrid carrier) |
| 7. gamma=kappa_s=1 | Identity in tilde g expansion; script: gamma=1, kappa=2 | Derived given 4-6 |
| 8. n=(1+kappa_s s)(1+kappa_t s) | Dictionary product of the same tilde g — clock and ruler are **not separate Lagrangians** | Derived given above |
| 9. Newtonian limit | Geodesics of tilde g + Phi equation from (3) | Anchored profile, derived form |
| 10. Painleve-Gullstrand flow | Dictionary reading only, **no term** | Imported equivalence |
| 11. PPN beta | Outside S at this order; 6010A condition k=0 underived | Gap, stated |

Script reproduces the bridge numerics from this slot: Sun-limb deflection
**1.7496 arcsec**, solar redshift **2.1206e-6**, Shapiro **123.61 us**,
kappa menu 7/4, 2, 5/2 exact. (First script run failed deflection/redshift
on a wrong solar-radius constant and the F' check on a missing 1/x factor;
both caught by the audit and fixed — recorded, not hidden.)

### Gauge bridge 5990B -> content and structure of (4)-(7)
| Step | Slot in S | Label carried |
|---|---|---|
| 1. E8 248=240+8 | UV origin selecting IR content — **no E8 kinetic term beside (4)** | Derived exact |
| 2. 248=(78,1)+(1,8)+(27,3)+(27bar,3bar) | UV origin: three 27s -> three generations in (5) | Derived branching (known Lie theory) |
| 3. 78=45+1+16+16bar, 27=16+10+1 | UV origin; exotic 10+1 masses are a setting in (5)/(7) | Derived dims; mass mechanism setting |
| 4. SO(10) 16 -> SM generation, Y ratios | Representations in (4)+(5); script TrY=TrY^3=0 exact | Derived given embedding; Y normalization anchored |
| 5. Q=T3+Y | Charges in (4)/(5); script u/d/nu/e = 2/3,-1/3,0,-1 exact | Derived arithmetic |
| 6. 12 generators, sin^2θW=3/8 unification | Gauge group of (4); script 8+3+1=12 | Count derived; 3/8 anchored, running setting |
| 7. EW breaking, photon unbroken | (6) Higgs VEV (setting) + U(1) part of (4); 2 polarizations | Anchored mechanism |
| 8. QED limit, alpha value | Coefficient of U(1) part of (4) only; carrier impedance Z is a dictionary reading of the **same** term, not a second Maxwell term | Form standard; **alpha SETTING** (chain unchanged at alpha^-1=137.036/100/200, script) |

### Thermo bridge 5990C -> partition function, never a term
| Step | Slot | Label carried |
|---|---|---|
| 1. Statistical vacuum, countable modes | UV/mode origin of (1)-(7) fluctuations | Premise |
| 2. DOS g(w)∝w^2, 3 branches | Mode counting in Z | Derived form; c_s sector setting |
| 3. S=kB ln Omega | Z coarse-graining | Form derived; kB setting/unit anchor |
| 4. Boltzmann weights | Z maximization | Derived form, known identity |
| 5. 1/T=dS/dE | Z identity | Derived form |
| 6. E=hbar w, Planck mean | Quantum modes of S in Z | hbar setting |
| 7. u=(pi^2/10)(kT)^4/(hbar c_s)^3, P=u/3, Debye T^3 | Z integral; script integral pi^4/15 and 3-branch/photon ratio 1.5 exact | Derived form |
| 8. CMB anchor u=4.1717e-14 J/m3 | Photon branch of Z; script reproduces | Anchored T_CMB |
| 9. Lattice cutoff, zero-point vs Lambda | **Lambda appears once, in (1)**; zero-point cancellation is a named setting — no ZPE term added beside Lambda | Setting (a, cancellation) |

Phonons are fluctuations of fields already in S; adding a phonon field would
double-count them. Same for crystal elasticity (UV origin of frame/tick/
sector ratios, C44 scale 44 orders above the vortex coefficient, 6009C):
EH term (1) is its IR form under P-frame-dyn/P-LI, so both are never in S
together.

## No-double-count audit (script-enforced)
All 28 bridge steps map to exactly one primary slot; the 7 action terms are
unique; eight named duplicate traps are excluded by construction: elastic UV
beside EH, E8 Yang-Mills beside SM kinetic, carrier Maxwell beside U(1),
`-rho_b Phi` beside tilde g coupling, phonon field beside fluctuations,
zero-point term beside Lambda, clock+ruler as separate Lagrangians, and
explicit a0(z)/reservoir/d=1/beta terms (environment/time insertions would
break Noether energy, 6009B — cluster sector and shipped beta/r0 profile stay
outside S as named candidates/settings until made dynamical).

## Vortex leg and the debts this assembly does not hide
Variation of (3) gives `div(mu(|grad Phi|/(s a0)) grad Phi)=4piG alpha rho`
(6010A normalization); script verifies F'(y)=mu(x)=x/(1+x) and BTFR
asymptote Vf=61.0/108.5/192.9 km/s at 1e9/1e10/1e11 Msun. But:
- **6010A tradeoff stands:** G_N=G*+alpha^2 G, BTFR forces s=alpha^-3,
  transition at a0/alpha^2; G_N=G, G*=G, transition at a0 have no solution
  in this ansatz (script). Alpha=1 replaces the EH scalar exactly but
  forces G*=0. Missing piece priced: P-screen-E tick stress screening the
  Einstein scalar flux (1-alpha^2)GM -> 0 at fixed tensor G*=G, inside
  preferred-frame bounds. Term (2) is that hole.
- **6010B/C profile debts stand:** action mu1 has a Solar-System tail
  excluded at ~16 sigma and beta_eff=0.566, not shipped beta=0.887; the
  shipped vortex profile screens phenomenologically but is not in S.
  EFE implied by (3) is unscored; shipped law has no EFE term.
- **Coefficients are settings at named addresses:** G*, Lambda/V0, alpha
  split s, a0, gauge couplings/alpha, v, lambda, Yukawas/masses, hbar, kB,
  P-frame-dyn/P-LI/P-tick/P-degenerate, phi0 normalization for xi=1
  (|alpha phi0| ≲ 5e-16, 6010A). Architecture derives structure, branching,
  ratios, and forms — not these values. Settings Theorem boundary unchanged;
  any coefficient derived inside S falsifies it at that term.
- WALLABY dual-bar loss unchanged. Predictions pure-TT/dk=0/kappa=2 remain
  conditional as frozen in the prediction packet.

## Verdict / upgrade
Earns: one written action in which every bridge step has exactly one
address — GR as weak-field limit, gauge as content/structure, thermo as
partition function, carrier as dictionary, crystal/E8 as UV origin — with
duplicate terms audited out by script and every setting labeled at its term.
Does not earn: derivation of coefficients, constructed S_tick/P-screen-E,
PPN beta, Solar-safe profile/beta from F, cluster sector in S. Grade PARTIAL
constructed candidate, ledger 84. Upgrade in leverage order: (1) construct
S_tick and compute its scalar flux + preferred-frame parameters, or a
degenerate cuscuton/DHOST completion replacing the ansatz; (2) derive a
sharper F (beta/screening) from medium dynamics or accept beta/r0 as
effective settings beside S; (3) second-order scalar solution for beta;
(4) make a0(z)/coherence/reservoir dynamical fields with conservation shown,
then they may enter S.

Files: PREREG.md, crew6011c.py, run.log (21/21 PASS, rerun identical).
