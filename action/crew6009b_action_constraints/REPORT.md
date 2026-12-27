# Crew 6009B — Action-principle constraints: Noether, DOF, ghosts, stability

**Grade: PARTIAL — constraint set derived/script-checked; action not
uniquely forced. Ledger untouched (84).** `PREREG.md`, `crew6009b.py`,
`run.log` (stdlib only, rerun identical, ALL CHECKS PASS).
Imported known science credited: Noether theorems, Lovelock, Weinberg/
Deser, Ostrogradsky, Fierz–Pauli, anomaly cancellation, AQUAL form.
CPQR inputs: carrier 5991A, spin-2 frame 5994A, TEGR 5997A, P-LI
5998, vortex field equation 6003A, cluster stack 6004C–6008B.

## Candidate template the constraints apply to

    S = S_frame[g or e] + S_gauge/matter[psi,A,H; g]
      + S_tick[theta; g] + S_vortex[Phi or metric sector; g, matter]
      + S_boundary

This is a template, not a derived action. Every coefficient in it
(G, Lambda/V0, a0, impedance Z/alpha, masses/Yukawas, theta and
coherence premises) is a named setting unless separately derived —
an action principle organizes settings, it does not erase them.

## 1. Noether symmetries and conservation

**Gauge (Noether second theorem => identities/constraints, not free
charges):**
- Diffeomorphism invariance => Bianchi identity => total
  ∇_μ T^{μν} = 0 for all dynamical sectors together. Individual
  sectors may exchange energy-momentum; only the total is conserved.
  Universal coupling to one metric is the consistent option
  (Weinberg/Deser, 5994A); species-dependent couplings give
  ∇T_i ≠ 0, fifth forces, equivalence-principle violation.
- U(1) gauge invariance => ∂_μ J^μ = 0 identically required
  (script S3: k_μ F^{μν} k_ν = 0 by antisymmetry); a photon mass
  term A² is forbidden, m_γ = 0 exact (5991A).
- Internal gauge SU(3)×SU(2)×U(1): quantum consistency requires
  anomaly cancellation. Script S1, exact rationals, one generation:
  ΣY = ΣY³ = SU(3)²U(1) = SU(2)²U(1) = 0. (Also 4 SU(2) doublets,
  even, so no Witten global anomaly.) Any CPQR gauge sector that
  changes charges/representations must re-pass these sums.
- Local Lorentz invariance of a tetrad action selects the TEGR ray
  (5997A/5998); generic torsion coefficients break it and add modes.

**Global (Noether first theorem => currents, on shell):**
- Theta shift θ→θ+const, if S_tick depends only on ∂θ: conserved
  tick current J^μ = P_X ∂^μθ on shell (script S9: divergence zero
  iff ω=|k| for canonical wave). A potential V(θ) or explicit
  θ-dependence breaks it; the tick then exchanges with matter.
- Electric charge exact (gauge). Baryon/lepton number only
  accidental in the renormalizable SM sector — do not claim exact.
- Crystal lattice: continuous translation/rotation are broken to
  discrete lattice/cubic symmetry at the microscopic level. Momentum
  is conserved only modulo a reciprocal-lattice vector (Umklapp);
  continuous Noether currents and Lorentz invariance are emergent/IR
  statements and must be derived or named as P-LI (5998), never
  assumed from the lattice. Script S4 quantifies the breaking:
  elastic speeds are direction-dependent ([100] 1.00/1.00/1.41,
  [110] 0.71/1.00/1.58, [111] 0.82/0.82/1.63 in ρ=1 units) versus
  tick c_ph = 1.155 — no single cone in the elastic sector.
- Cosmology has no global timelike Killing vector: local
  ∇_μ T^{μν}=0 is the law, not global energy conservation.
  **Explicit dependence is forbidden as a free move:** inserting
  a0(z), reservoir weight w(environment), or cell-count N_eff by
  hand makes the Lagrangian explicitly time/environment dependent
  and breaks Noether energy (script S10: dH/dt = −∂L/∂t ≠ 0).
  Each must be promoted to a dynamical field (with its own DOF,
  kinetic sign, and exchange current) or a specified nonlocal
  kernel whose conservation is checked. This is the action-level
  statement of the 6005C/6006C underdetermination.

**Background-field trap:** if θ (foliation) is held fixed and not
transformed under diffeomorphisms, conservation fails by exactly
∇_μ T^{μν}_{non-θ} = −E_θ ∇^νθ, E_θ = δS/δθ. Either θ is a
dynamical scalar (Stückelberg-restored diffeo invariance, +1 DOF),
or it is a background that breaks diffeo/Lorentz invariance and
must be bounded as such, or it is pure gauge/constraint with the
constraint derived. 5991A P-clock is exactly this fork.

## 2. Degrees of freedom (script S2)

| sector | physical DOF | note |
|---|---|---|
| frame h_μν, diffeo gauge | 10−4−4 = 2 | TT ±2 (5994A) |
| photon | 4−1−1 = 2 | A0 null kinetic = Gauss constraint (S3) |
| gluons | 16 | 8×2 |
| W/Z (broken phase) | 9 | 3×3; total bosonic known+frame = 30 either phase |
| Higgs | 1 | |
| elastic displacement u_i | 3 | acoustic branches — **not** spin-2; replacing frame with elasticity changes GW content and cone (0.866 ratio S4, GW170817-excluded) |
| dynamical θ | +1 scalar | fifth force / extra polarization if coupled |
| nondynamical θ | 0 | background trap above |
| static vortex Φ | 0 propagating | auxiliary/constraint, instantaneous — preferred slicing, causality debt |
| dynamical Φ | +1 scalar | needs screening/suppressed coupling, own cone |
| massive spin-2, FP-tuned | 5 | mass term h_μνh^μν − h² coefficient exactly 1 |
| generic massive spin-2 | 6 | sixth mode is a ghost |

Double-counting is forbidden: h as composite sym(∂u) **or**
independent frame field, not both (5995 fork). Likewise Φ as part
of the metric **or** independent scalar, not both. Prediction
packet (pure TT, dk=0) constrains any extra scalar/vector coupling
to matter/radiation; decoupled or screened extras survive only by
named premise.

## 3. Ghosts (wrong-sign kinetic / negative residue)

- **Ostrogradsky:** nondegenerate higher derivatives add a DOF with
  negative residue. Script S7: 1/(z−εz²) = 1/z − 1/(z−1/ε),
  residues +1/−1. Hence R + αR² + βR_μνR^μν generically adds a
  scalar plus a massive spin-2 ghost; exceptions must be degenerate
  by construction (Gauss–Bonnet is topological in 4D; Lovelock:
  EH+Λ is the unique second-order metric theory in 4D — imported).
  Crystal strain-gradient terms are higher-derivative in tetrad
  language and inherit this audit (5997A).
- **Frame:** EH kinetic sign is indefinite (conformal mode) but
  constraints remove it — healthy only with full diffeo gauge
  invariance. Break the gauge symmetry (mass, generic torsion,
  fixed background) and the conformal/scalar ghost must be re-audited.
  Script S8: TEGR spatial sectors (+1, −1/2, −1) indefinite, outside
  the elastic stability cone; TEGR is healthy only as EH-equivalent
  (constraints + boundary term), never as positive crystal energy.
- **Gauge:** ε_m > 0 and μ_m > 0 (S3); wrong sign either way is a
  ghost/tachyon. Product ε_mμ_m = ρ/K fixes speed, ratio Z is the
  α-side setting (5991A/5992C).
- **Scalar θ/Φ, P(X), X = −½(∂θ)²:** no ghost requires
  P_X + 2X P_XX > 0; no gradient instability P_X > 0;
  c_s² = P_X/(P_X+2X P_XX). Script S6: P=X OK (c_s²=1),
  P=−X ghost, P=X+X² OK (c_s²=3/7 at X=1), P=X−X²/4 ghost.
  c_s²>1 is superluminal — allowed only by surrendering the
  single-cone/P-LI prediction, explicitly.
- **Matter:** Hermitian local action, spin-statistics, positive
  residues; Yukawa/Higgs potential bounded below (quartic > 0),
  Hessian at the minimum ≥ 0 (tachyonic mass² at origin is fine,
  at the vacuum is not).

## 4. Stability and causality

- **Elastic (Born):** K>0, (C11−C12)/2>0, C44>0. FCC menu passes:
  K=4/3, E_g=1/2, T_2g=1, Zener 2 (S4). Stability does not give
  isotropy or the tick cone — stable ≠ Lorentz invariant.
- **Vortex/AQUAL static sector:** with μ(x)=x/(1+x), x=|∇Φ|/a0,
  action density −(a0²/8πG)F(|∇Φ|²/a0²) − ρΦ,
  F(u)=u−2√u+2ln(1+√u), F′=μ (S5 verified). Gradient Hessian
  eigenvalues μ>0 (transverse) and μ+xμ′(x)>0 (longitudinal) for
  all x>0: elliptic, no static gradient instability. Two debts:
  (i) eigenvalues →0 as x→0 (deep-MOND F∼(2/3)u^{3/2}) — vacuum is
  strongly coupled, linearization singular; (ii) static Φ is
  instantaneous action-at-a-distance until embedded relativistically.
- **Cones:** every sector's principal symbol must lie inside or on
  the frame cone, or the split is a prediction bounded by
  GW170817/Cassini (ξ, γ). Sector speeds are settings until the
  single-cone premise (P-frame-dyn/P-LI) is derived.
- **Vacuum:** potential bounded below in all field directions;
  Λ/V0 is a setting (5989); relaxation/strain routes to V0 must
  show the minimum is stable, not just the value.
- **Well-posed variation:** boundary terms required (GHY for EH,
  TEGR boundary term); initial data must satisfy Hamiltonian,
  momentum, and Gauss constraints — an action whose constraints
  are inconsistent propagates ghosts regardless of Lagrangian signs.
- **EFT honesty:** nonrenormalizable operators are allowed only
  with a named cutoff (lattice a is a setting/bound, seam 2 open);
  higher-dimension terms must not reintroduce Ostrogradsky modes
  below that cutoff.

## Verdict / upgrade

Constraints are necessary, not sufficient: EH+SM+canonical scalar
passes every check above, and so do countermodels (elastic-only,
disformal α≠0, dynamical-θ, generic torsion) that CPQR observation
already excludes or bounds. So the action is **not uniquely forced**
— PARTIAL, ledger 84. What this crew adds: a checklist any proposed
CPQR action must pass in public — (1) diffeo+gauge invariance or
named breaking with bounds, (2) anomaly sums zero, (3) DOF table
with no double counting, (4) kinetic/Hessian signs sector by sector,
(5) cones inside frame cone, (6) every coefficient labeled derived/
anchored/setting, (7) a0(z)/reservoir/coherence promoted to fields
or kernels with conservation shown. Upgrade: write the full
candidate action (sibling crews), run this checklist on it term by
term, and derive — not posit — θ's status and Φ's relativistic
embedding.
