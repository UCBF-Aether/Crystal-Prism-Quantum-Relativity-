# Crew 5995C — frame fork: no-go from premises, minimal extra premise

**Grade: PARTIAL — underdetermination proven relative to the stated
premise inventory; minimal extra premise identified with clause-by-clause
necessity; quantitative distinguishing predictions tabled. Independence
is neither derivable nor impossible from premises in record. Ledger
untouched; SOLVED/STATUS not edited.** Preregistration `PREREG.md`
(bar (b) met, conditional on inventory — hence PARTIAL not SUCCESS).
Script `crew5995c.py`, log `run.log`, stdlib only, exact rational ranks.

Read: 5994A (conditional spin-2 theorem, countermodels), 5994B
(background 1 scalar, response channels 2–3, P-response A=0), 5994C
(alpha marginal, averaging/RG closed). Anchored observations
(GW170817, Cassini) treated as selectors, not premises.

## 1. The fork is exact, not verbal (script §1)

Composite strain e = sym ∂u for a plane wave (k∥z) has image of
dimension exactly 3 in the 6-component strain space (rank checked over
rationals), and that image intersects the 2-dim TT subspace only at 0
(joint rank 5 = 3+2). A TT wave literally cannot be written as
symmetrized displacement gradient at the same k — the static version is
Saint-Venant compatibility (curl curl e = 0). So composite GW = 3
acoustic branches (L,T,T, vector polarizations); independent massless
spin-2 = 2 TT helicities ±2. Disjoint polarization content, no
interpolation within either branch.

## 2. No-go: premises entail neither branch (script §4)

Premise inventory (from 5994A/B/C citations): GR bridge clock/ruler +
γ=κ_s + n=(1+κ_s s)(1+κ_t s); gauge bridge photon frame sector, 2 pol,
α_EM setting; thermo countable modes, c_s setting; FCC 2:1:1 sector
menu; E8 invariant tensors = 1 scalar, E9 nullity 1; constitutive
channels 2–3 with A free; per-sector emergent isotropy conditional
on a.

Two models satisfy all seven:
- **M_comp**: h = sym ∂u only, ξ = c_GW/c_EM = √(3/4) = 0.866025,
  3 acoustic branches, A generic.
- **M_ind**: same elastic medium *plus* an independent gauge spin-2
  frame sector, ξ = 1, 2 TT helicities, A = 0 sector separation.
  (M_ind can even be weakened — massive or disformal independent h —
  and still witness independence; the strong form is not needed.)

No premise asserts sector completeness ("no DOF beyond displacement"),
which is what ruling independence *out* would require; none asserts
independent frame dynamics, which deriving it would require. Therefore
premises ⊭ independence and premises ⊭ ¬independence: the fork is
underdetermined, and at least 1 bit of extra information is necessary.
Caveat, stated plainly: this no-go is relative to the inventory above.
An unstated completeness axiom in the wider record would flip it to
"impossible" — and would simultaneously make composite's ξ = 0.866 a
premise-level prediction already excluded by GW170817. Either way,
premises alone do not land on the observed branch.

## 3. Minimal extra premise (script §§3,5)

**P-frame-dyn**: (C1) h_μν is an independent dynamical field;
(C2) with reparameterization gauge invariance; (C3) IR Lorentz
invariance holds with no foliation (disformal α) coupling.

- Masslessness is not a fourth clause: gauge invariance forbids every
  mass term (script §3, variation nonzero for all Fierz–Pauli tunings
  b = 0, ½, 1) — C2 contains it.
- Interaction (5994A's P2) is not extra either: clock/ruler coupling to
  matter is already GR bridge steps 2–4.
- Each clause is necessary, by 5994A's countermodels: drop C1 →
  shear-phonon composite, ξ = 0.866025; drop C2 → massive spin-2,
  5 DOF, universality fails; drop C3 → disformal α = 1/3,
  ξ = 1.154701. Every proper subset of {C1,C2,C3} sits inside a
  drop-one countermodel class, so no proper subset suffices —
  minimality within this clause set.
- Jointly sufficient modulo imported Weinberg/Deser (5994A theorem):
  ξ = 1 exact, α = 0, κ = 2, pure TT.
- Honest note: equivalent one-sentence formulations exist ("IR frame
  sector is a single universal massless spin-2"), but they restate the
  conclusion; C1+C2+C3 is the minimal form whose clauses are each
  independently attackable. P-response A = 0 (5994B) is implied by
  sector separation under P-frame-dyn, not an additional premise.

## 4. Falsifiable distinguishing predictions (script §6)

| Observable | Independent (P-frame-dyn) | Composite |
|---|---|---|
| ξ−1 = c_GW/c_EM − 1 | 0 exact | −0.133975 — already excluded by GW170817 (\|ξ−1\|<1e-15) |
| GW polarizations | 2 TT, helicity ±2 only | 3 acoustic L,T,T (vector content) |
| Extra-pol amplitude | 0 exact | order-unity if phonon branch excited* |
| Vacuum birefringence dk | 0 exact | generic A≠0; γ−1 = 2A/7 (A=0.01 → κ=2.0029) |
| Lattice dispersion anisotropy | 0 at (ka)² order** | 0.0035(ka)² (ka=0.4 → 5.6e-4) |
| GW nonlinear self-coupling | fixed = universal κ | free 3rd-order elastic constants |

\* Excitation amplitude is model-dependent; polarization *content* is not.
\*\* Conditional on continuum frame sector; a lattice-frame variant reopens it.

Next decisive tests: (i) extra-polarization null-stream bounds
(detector networks, LISA, Einstein Telescope, Cosmic Explorer) — any
confirmed scalar/vector GW mode kills independent-massless;
(ii) birefringence or γ beyond Cassini precision — any dk≠0 or γ≠1
kills A=0 sector separation; (iii) ξ is already decisive against
composite, which is why the fork is observationally settled while
remaining premise-underdetermined.

## Honest labels

Derived/script-checked: rank/intersection exactness, ξ arithmetic,
mass-term gauge variation, clause-necessity table, prediction numbers.
Imported/anchored: Weinberg/Deser, GW170817, Cassini, FCC ratios.
Setting: P-frame-dyn (C1+C2+C3) — now proven minimal-in-clauses and
proven necessary in some form (≥1 bit), not derived. Upgrade path:
derive any one clause from architecture/statistical vacuum (C3 is
5994C's closed door for alpha alone, but C3+C1 jointly is the live
route), or find a completeness axiom in record and accept its
consequence. Do not reopen averaging/RG (5994C) or density-ratio
(5993C) routes.
