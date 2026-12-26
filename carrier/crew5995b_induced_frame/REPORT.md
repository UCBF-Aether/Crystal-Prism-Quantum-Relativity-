# Crew 5995B — Frame dynamics from statistical vacuum (Sakharov induced gravity)

**Grade: PARTIAL — induced Einstein–Hilbert form and coefficient relation
derived conditional on named premises; independent frame dynamics NOT
derived from countable modes alone. Ledger untouched, SOLVED/STATUS not
edited.** Script `crew5995b.py`, log `run.log`, stdlib only, rerun clean.

Bridges/record cited: thermo bridge 5990C steps 1–2 (countable modes,
sector speed c_s a SETTING), step 9 (zero-point/CC setting); 5994A
(spin-2 conditional theorem, gaps P1 frame dynamics + P3 emergent LI);
5994C (alpha marginal, free vacuum gamma=0). Sakharov/heat-kernel is
imported known science, credited, not CPQR mathematics.

## What induction actually gives

Integrating out N_eff scalar-equivalent bosonic modes coupled covariantly
to a background metric g gives (heat-kernel a1 = R/6 per real scalar)

  W[g] ⊃ ∫√-g [ N_eff Λ⁴/(64π²) + N_eff Λ² R/(192π²) + O(log Λ R²) ]

Matching the R coefficient to 1/(16πG): **1/G = N_eff Λ²/(12π)**.
Script §1 numbers: N_eff = 3 (thermo acoustic branches) → Λ = 3.54 M_P,
a_cut = 4.6e-36 m; Λ = M_P exactly at N_eff = 12π ≈ 37.7; architecture
counts 72/137/240/248 would give Λ = 0.72/0.52/0.40/0.39 M_P — listed as
census only, no mode identification derived, picking one to land
sub-Planckian would be numerology. Genuine positives: bosonic countable
modes give the **correct sign** (fermion-dominated N_eff < 0 would flip
gravity), and the magnitude needs no exotic species count — order tens
of scalar-equivalents at a Planck cutoff. But if the cutoff sat at the
5991C bound a = 1e-26 m, matching G would need N_eff = 1.4e19 (script
§2): induction does not derive a; it trades G for (N_eff, a), both
settings (seam 2). Coefficient relation derived; coefficient value
anchored, not derived.

## Why this does not close 5994A gap P1

1. **Compatibility obstruction (script §5, exact).** If h is composite
   strain h_ij = ∂_i u_j + ∂_j u_i of displacement modes, its linearized
   Riemann tensor vanishes identically (random cubic u: max |R| =
   2.2e-16). Composite strain carries no curvature and no GW. Sakharov
   induction assumes h is an independent background variable that *can*
   curve; promoting it to a dynamical field with its own variation is
   precisely the independent-frame premise, relocated, not derived.
2. **Common-coupling circularity (script §6).** Thermo modes carry
   sector speeds (c_s setting, step 2). Modes coupled to sector cones
   induce sector metrics with coefficients split by (c_bulk/c_shear)² =
   4/3, cone split +15.47% intact. One induced frame requires all modes
   coupled covariantly to one metric — the single-cone/universality
   premise (5994A P3) assumed at the start.
3. **Masslessness not protected by counting (script §4).** With exact
   emergent diffeomorphism invariance, no m²h² term is allowed and the
   induced EH quadratic action is massless spin-2 (2 DOF, 5994A). But
   CPQR's lattice/foliation breaks diffeomorphism invariance; generic
   breaking gives m_g² ~ εΛ², and the anchored LIGO bound
   m_g < 1.27e-23 eV forces ε < 8.6e-104. Masslessness is derived only
   conditional on exact emergent LI — 5994C already showed the free
   statistical vacuum supplies no flow toward it (gamma = 0).
4. **CC term (script §3).** The same induction gives ρ_ind/ρ_obs =
   6.0e122 (N_eff=3) to 7.4e120 (N_eff=240), the thermo step-9 setting
   restated. Any cancellation mechanism must cancel this without
   cancelling the R coefficient — unsupplied.
5. **Fluctuation noise ≠ propagator (script §7).** Mode-counting
   fluctuations δh ~ 1/√N are white noise with no 1/k² pole; coherent
   spin-2 propagation comes only from the induced kinetic term acting
   on an independent h, per point 1.

## Countermodels (all satisfy bridge premises)

- Pure elasticity: h = strain, Riemann ≡ 0, GW = shear phonon, +15.47%
  (5993C R2). Induction never starts because h is not independent.
- Sector-coupled modes: two induced metrics, α = 1/3 countermodel of
  5994A/5994C unchanged.
- Species cancellation: N_eff ≈ 0 (boson/fermion balance) → no induced
  EH term at all; N_eff < 0 → wrong-sign gravity. CPQR bosonic modes
  avoid this only if no compensating sector exists — unproven.
- Massive induced frame: foliation breaking ε ~ 1 → m_g ~ Λ, excluded
  by observation, not by premises.

## Honest labels

Derived (script-checked): coefficient relation 1/G = N_effΛ²/(12π) and
its table; N_eff = 1.4e19 at a = 1e-26 m; ρ_ind/ρ_obs ~ 1e121–1e123;
ε < 8.6e-104 mass-tuning bound; strain Riemann ≡ 0; sector coefficient
split 4/3; δh ~ 1/√N scaling. Imported/anchored: Sakharov/heat-kernel
form, M_P, LIGO m_g bound, V0/ρ_obs, FCC ratios, a-bound. Settings
remaining: independent h (P1), common covariant coupling / emergent LI
(P3), N_eff, a, CC cancellation. Advance over 5994A: the fork is now
quantitative — *if* P1+P3 hold, countable bosonic modes induce the right
sign and order of G with N_eff ~ 38 at Planck cutoff, and masslessness
follows; induction itself supplies neither premise.

Upgrade path: derive (a) why frame perturbation escapes strain
compatibility (defects/dislocations in the crystal are the natural
candidate — incompatible strain is exactly dislocation density), or
(b) a CC/mass cancellation that preserves the R coefficient. Route (a)
is new and concrete: a crystal with topological defects has independent
curvature-like DOF. Do not reopen averaging/RG (5994C) or density-ratio
(5993C) routes.
