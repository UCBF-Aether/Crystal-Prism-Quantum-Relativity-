# Crew 5990A — Reduction bridge: CPQR medium -> weak-field GR

**Grade: PARTIAL — bridge built explicitly, conditional on named premises**
(per preregistered bars in `PREREG.md`). The medium picture reduces to the
PPN weak-field metric with gamma = 1 through a clean clock/ruler dictionary,
and all three numeric checks land on the known GR values. It is PARTIAL, not
SUCCESS, because two steps in the chain are contested inside our own record
(hydrostatic isotropy vs Crew 5988C; hybrid carrier premise P1, Crew 5988A),
and the potential profile is anchored, not derived. This is a
compatibility/reduction result: it shows CPQR *turns into* weak-field GR in
the right limit. It does not derive GR from architecture, and claiming
otherwise would be borrowing the answer — the exact failure Cory's
2026-12-26 direction asked us to avoid by labeling.

Script: `bridge_gr.py`, log `run.log`. SOLVED index and STATUS not edited.

## The reduction chain, step by step with labels

Notation: U = GM/r > 0, s = U/c^2. PPN target (isotropic, first order):
ds^2 = -(1 - 2U/c^2)c^2dt^2 + (1 + 2 gamma U/c^2)dx^2.

| # | Step | Label |
|---|---|---|
| 1 | Mass sources a 1/r potential profile Phi = -GM/r in the medium | **Anchored/imported** — Poisson-type coupling; elasticity alone gives r^-3/r^-2 strain (5987A), inflow derivation relocates coefficient (5988B). Not derived. |
| 2 | Clock sector: medium tick period stretches by (1 + s), kappa_t = 1, from energy/equivalence bookkeeping (quantum climbing DeltaU = GM/r) | **Anchored** — this is the measured redshift coefficient, not crystal-derived (5987A). |
| 3 | Therefore g00 = -(1 - 2s) to first order: proper time dtau = dt/(1+s) | **Derived** (given step 2) — pure dictionary, no GR import. |
| 4 | Ruler sector: body-force equilibrium sigma ~ rho GM/r, hydrostatic strain eps = sigma/K, cells per coordinate length x (1 + kappa_s s), kappa_s = rho c^2/K | **Derived given premises** — but hydrostatic/isotropic strain is **contested**: full anisotropic FCC response gave kappa_eff = 1.214, not 2 (5988C). Caveat sits exactly here. |
| 5 | FCC central-force ratios C11:C12:C44 = 2:1:1 exact, K/C11 = 2/3; sector menu kappa_s = 3/4, 1, 3/2 | **Derived** (exact bond sum, 5987A) given FCC premise. |
| 6 | Sector selection: bulk/phase K carries light (gauge polarization vs elastic displacement; transverse displacement occupied by GWs), so kappa_s = 1 | **Conditional** — elimination derived, but hybrid gauge-polarization + phase-tick carrier premise P1 is stated, not constructed (5988A). |
| 7 | Spatial conformal factor (1 + kappa_s s)^2 ~ 1 + 2 kappa_s s, hence **PPN gamma = kappa_s = 1** | **Derived** (given steps 4-6) — the dictionary identity this crew adds: gamma *is* the ruler-sector coefficient. Menu: gamma = 3/4, 1, 3/2 for C44, K, C11. |
| 8 | Refractive index n = (1+kappa_s s)(1+kappa_t s) ~ 1 + 2s | **Derived** (given above) — cells x tick, no double counting under P1. |
| 9 | Newtonian limit: slow-motion a = -grad Phi, Phi = -GM/r | **Anchored profile, derived form** — same equation as PPN geodesic limit; medium supplies interpretation (gradient of medium state), profile imported at step 1. |
| 10 | Flow route: inflow v^2 = 2GM/r + light at c rel. medium = Schwarzschild in Painleve-Gullstrand form exactly | **Imported equivalence** — known identity (river model), premise not CPQR-derived (5987B/5988B). Exact but circular as derivation; valid as bridge. |
| 11 | PPN beta / second order: linear medium fixes no s^2 coefficient | **Gap, stated** — perihelion advance beyond this bridge; GR exact isotropic n has s^2 coeff 7/4 (script sec. 6), medium linear premises do not determine it. |

## Numeric checks (script, anchored constants, nothing fitted)

- **Deflection:** theta = 2(1+gamma)GM/(bc^2); gamma = 1 gives Sun-limb
  **1.7496 arcsec**, integral vs closed form ratio 1.000000000000.
  Baselines: kappa = 1 (clock only) 0.8748" (-50%, missing ruler);
  gamma = 3/4 sector 1.5309" (-12.5%); gamma = 3/2 sector 2.1870" (+25%).
  Anchored comparison: Cassini gamma - 1 = (2.1 +/- 2.3)e-5 — the medium
  menu's off-entries are excluded by ~4 orders of magnitude, bulk/phase
  entry is the surviving one. (Literature value anchored, not re-derived.)
- **Redshift:** z = s, gamma-free. Sun surface z = 2.1206e-6 (635.7 m/s
  equiv.), Earth surface 6.9613e-10. Clock sector alone carries this;
  medium reading: tick stretch (1+s) divides emitted frequency.
- **Shapiro:** one-way excess Earth-Mars superior conjunction, grazing ray:
  gamma = 1 gives **123.61 microseconds**; gamma = 0 gives exactly half
  (61.80 us) — Shapiro is the cleanest clock+ruler discriminator, and the
  bridge passes it only with both sectors.
- **Newtonian:** g_earth = 9.8203 m/s^2, v_circ(1 AU) = 29.785 km/s from
  the anchored profile. Units audit passes (script sec. 7).

## What this bridge does and does not earn

Earns: CPQR medium language is *mathematically faithful* to weak-field GR —
same metric to first order, gamma = 1 as a named sector identity rather than
a coincidence, three classic tests reproduced with no fitted constants, and
every imported piece labeled at the step it enters. This is rung one of the
honest ladder (reduction/compatibility), done explicitly.

Does not earn: derivation of GR. The 1/r profile, kappa_t = 1, carrier
premise P1, and hydrostatic isotropy are anchored/conditional/contested,
and beta is unfixed. Upgrade paths, in order of leverage: (1) construct the
hybrid carrier (5988A) to make step 6 unconditional; (2) resolve the
5988C anisotropy tension — either a bond-derived photoelastic tensor that
restores kappa = 2 under full tensor response, or accept the isotropic
statement as coordinate/averaged and prove deflection robustness; (3) derive
the Poisson coupling/profile from medium premises (5988B upgrade); (4) fix
the s^2 coefficient for beta/perihelion. Each upgrade removes one labeled
import; none is hidden in the meantime.

Ledger untouched by this crew.
