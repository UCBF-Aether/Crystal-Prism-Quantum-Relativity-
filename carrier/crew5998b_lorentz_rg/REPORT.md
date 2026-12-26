# Crew 5998B — Lorentz invariance from statistical-vacuum RG

**Grade: PARTIAL — exact operator/fixed-point structure and conditional
suppression bounds derived; exact LI NOT derived, and proven underivable
by RG flow alone at finite scale. gamma/y/kappa/s remain settings.
Ledger untouched; SOLVED/STATUS not edited.** Preregistration
`PREREG.md`: SUCCESS bar NOT met, PARTIAL bar met. Script
`crew5998b.py`, `run.log`, stdlib only, rerun identical.

Read: 5994C (alpha marginal, gamma=0 free vacuum, averaging closed),
5997B (TEGR ray selected by LI consistency, not counts). Imported known
science, credited: SME operator dimensions, RG flow/uniqueness, loop
factors. alpha = disformal cone splitting, target < 2.22e-15 anchored
GW170817, alpha_UV = 1/3 naive crystal.

## Operator dimensions (script §1)

LV operators: d=3 relevant, **d=4 marginal** (cone splitting alpha,
SME c_μν, gravity s_μν / TEGR ε⊥), d≥5 irrelevant with suppression
(E/M)^(d−4) — e.g. d=6 at 1 MeV, a=1e-26 m: 2.57e-27 (5994C R1
anisotropy). d=4 suppression is exactly 1 at every E and M.
Sharpening over 5994C: cubic symmetry forbids d=4 spatial *anisotropy*
(only c_xx=c_yy=c_zz survives), so anisotropy source s=0 at d=4 — but
sector-vs-sector speed difference is itself a d=4 cubic singlet. No
premise symmetry forbids it. That is why within-sector LI emerges and
single-cone does not.

## Flow, fixed point, required gamma (script §§2–4, 6–7)

dalpha/dl = −gamma·alpha + s, l = ln(M/E). Suppression 1/3 → 2.22e-15
needs 32.64 e-folds; lever Planck→GW-100Hz is 93.2, so
**gamma_min = 0.350** sustained (a=1e-26 m cutoff: 0.448; Planck→MeV:
0.642). Free harmonic statistical vacuum: gamma = 0 exactly,
alpha_IR = 1/3. Perturbative gamma ~ N g²/(16π²): g=1 gives
gamma=0.0063, alpha_IR=0.185; even g=3 gives 1.6e-3. gamma≥0.35 needs
g ≥ 7.43/√N (N=72: g≥0.88; N=240: g≥0.48) — possible only with large
multiplicity × strong coupling, neither supplied by premises, sign
included.

Fixed point alpha* = s/gamma (stable iff gamma>0). Passing needs
s < 7.8e-16 at gamma=0.35. **Exact alpha*=0 requires s=0 exactly — a
symmetry statement, not an RG output** (cubic gives it for anisotropy,
not for cone splitting). LI-fixed-point language is identical:
alpha(E)=alpha_UV (E/M)^y needs LV operator dimension Δ=4+y,
y>0.350; Gaussian FP has y=0 exactly. Multi-sector mixing
dalpha/dl = −kappa·L·alpha (L = coupling-graph Laplacian; common shift
= LI zero mode) needs kappa ≥ 0.175 sustained; kappa=0 is the decoupled
premise countermodel, kappa<0 (splitting grows in IR) also satisfies
every premise. Thermalisation intuition favours kappa>0; it is not a
derivation and known LV models run both ways.

## Exact LI impossible by RG alone (script §5) — new exact point

If s=0, alpha=0 is a solution of the beta ODE; by uniqueness of ODE
solutions, alpha(l₀)≠0 cannot reach 0 at any finite l, only approach
as E→0. If s≠0, 0 is not a fixed point at all. **Therefore RG flow can
bound alpha but can never derive exact alpha=0 at finite energy.**
Exact local Lorentz invariance must enter as symmetry / FP structure /
alpha_UV=0 — i.e. P-frame-dyn C2+C3 itself, not an RG consequence.
Same for TEGR ε⊥ (§8): d=4 marginal, identical flow; RG at best shrinks
distance to a ray that must already be the fixed point. Circular.

## Countermodels (script §9, all satisfy bridge premises)

M1 free vacuum gamma=0, alpha=1/3 forever. M2 weak coupling
alpha_IR≈0.19. M3 repulsive mixing, alpha grows O(1). M4 source
s=1e-12 → alpha*=2.9e-12, fails bound. M5 strong FP y=1, s=0 →
alpha_IR=1.1e-41 passes, but y and s posited. Premises do not
distinguish M1–M5.

## Honest labels / upgrade path

Derived: d=4 marginality + cubic-singlet sharpening, gamma_min/y_min/
kappa_min/s bounds, loop-coupling requirements, fixed-point structure,
finite-scale exact-LI impossibility. Anchored: GW170817 target, FCC
alpha_UV, a-bound. Settings proven: gamma (equivalently y, kappa) and
s. Do not reopen generic RG without a derived beta function: the only
live route is deriving an interacting LI fixed point (y>0.35, s=0) or
kappa>0.175 with sign, from architecture/statistical vacuum dynamics
beyond harmonic modes — or deriving the gauge principle directly
(5995C C2+C3). RG suppression, even if achieved, yields a bound, never
exact LI.
