# Crew 6010A — Covariant completion: scalar vs EH scalar mode

**Grade: PARTIAL / NOT SOLVED by preregistered bar. Ledger untouched
(84).** `PREREG.md` written before checks; `crew6010a.py` (sympy) +
`run.log`, ALL CHECKS PASS, rerun identical. Bar 1 (PPN gamma/kappa)
passes exactly; bar 2 (no double counting with tensor G_*=G) FAILS
for the declared ansatz — the script derives the exact tradeoff and
the extra screening the tick sector would have to supply. That
obstruction, stated precisely, is this crew's result. This crew does
not edit SOLVED/STATUS.

Known-form honesty: disformal scalar-tensor / TeVeS-type physical
metric and khronometric tick are imported known science. CPQR content
is the identification tick=theta, vortex=Phi, and the settings
boundary — not new variational mathematics.

## Candidate completion tested

Fields: Einstein/frame metric g (coefficient G_*), tick scalar theta
defining unit timelike U_mu = -N grad_mu theta (khronon), vortex
scalar Phi with spatial-projected kinetic term, matter/EM coupled
only to the disformal physical metric

    tilde g_munu = exp(-2 alpha phi) g_munu
                   - 2 sinh(2 alpha phi) U_mu U_nu,   phi = Phi/c^2
    S = (c^4/16piG_*) int sqrt(-g) (R-2Lambda)
        + S_tick[theta,g]
        - int sqrt(-g) (a0^2/8piG c^2) F(h^{mu nu} d_mu Phi d_nu Phi/(s a0)^2)
        + S_matter[psi, tilde g] + S_gauge[tilde g],
    h^{mu nu} = g^{mu nu} + U^mu U^nu,  F'(y)=mu(sqrt(y)), mu(x)=x/(1+x).

alpha is the scalar/Einstein split parameter; s is the scalar
transition-scale parameter. Quasistatic scalar equation normalized
as in 6009A: div(mu(|grad Phi|/(s a0)) grad Phi) = 4 pi G alpha rho.
Phi has no time derivative in the theta frame (h^{00}=0 there,
script-checked projector h^{mu nu}U_nu=0): Phi is auxiliary/elliptic,
the would-be replacement for the EH scalar constraint mode, not a
propagating scalar. DOF: tensor 2 + theta khronon 1 + Phi 0 = 3
gravitational; a cuscuton-degenerate theta sector would give 2, but
that degeneracy is a named premise (P-degenerate), not derived here.
Pure-TT prediction therefore remains conditional.

## What passes exactly (script)

- **PPN gamma=1, kappa=2, any alpha.** Weak field u=-Phi_E/c^2,
  v=-Phi/c^2: physical potential U_phys = u + alpha v in both
  tilde g00 and tilde gij coefficients (sympy series), so
  gamma=1, kappa=1+gamma=2, Sun-limb deflection 1.7496 arcsec
  (anchored constants as 5990A/6009A). The disformal form is what
  saves lensing: a purely conformal/AQUAL scalar would give
  gamma<<1 in the deep regime.
- **Elliptic scalar:** mu>0, mu+x mu'=(2x+x^2)/(1+x)^2>0, no static
  gradient instability (6009B form retained).
- **Bianchi/conservation, conditional form:** with theta dynamical
  and matter coupled universally to tilde g, diffeo invariance gives
  total conservation nabla_mu(T_EH+T_tick+T_Phi)^{mu nu}=0 on shell
  and matter conservation wrt tilde g. Fixed background theta breaks
  it by exactly -E_theta grad^nu theta (6009B trap, script identity);
  dynamical theta is required, not optional. S_tick[theta,g] itself
  is not constructed here — its stress-energy is the open piece below.

## The tradeoff theorem (bar 2 fails, derived not tuned)

Spherical flux algebra (script): Einstein scalar flux g_E r^2=G_* M
(before tick stress), scalar flux mu(g_Phi/(s a0)) g_Phi r^2=G alpha M,
physical g_tot=g_E+alpha g_Phi.

- Newtonian (mu->1): G_N = G_* + alpha^2 G. Naive alpha=1, G_*=G
  double-counts: G_N=2G. This is the 6009A junction, quantified.
- Deep MOND (mu~g_Phi/(s a0)): alpha g_Phi =
  alpha^{3/2} sqrt(s) sqrt(G M a0)/r, so BTFR coefficient 1 forces
  s=alpha^{-3}.
- Transition (g_Phi=s a0) then sits at total acceleration
  a_trans = alpha s a0 = a0/alpha^2.

Simultaneous demands G_N=G, G_*=G (tensor coefficient, GW/cosmology),
a_trans=a0 have **no solution** in this ansatz (script solve: empty).
alpha=1 gives transition at a0 and exact scalar replacement, but
then G_N=G forces G_*=0 — the EH tensor coefficient is lost.
alpha=0.5 keeps G_*=0.75G but moves the transition to 4a0;
alpha=0.1 moves it to 100a0. Single-scale mu(x)=x/(1+x) plus
disformal coupling cannot split the difference.

**Required extra physics, priced exactly:** tick/vector stress must
screen the Einstein *scalar* flux while leaving tensor G_*=G:
required g_E r^2 = (1-alpha^2) G M in the Newtonian regime, falling
to 0 in the deep regime (script), i.e. an environment-dependent
scalar-constraint coefficient of gravitational strength, not
1/c^2-suppressed. In TeVeS language this is the vector sector's job;
here theta must do it. Named premise **P-screen-E**: S_tick stress
supplies exactly this screening with PPN preferred-frame parameters
(alpha1, alpha2) inside bounds. Not derived; coefficients of
gravitational strength in a khronon sector are exactly where
preferred-frame constraints bite, so this is a real debt, not a
formality.

## Remaining audits (quantified debts)

- **PPN beta not automatic.** Against Newtonian potential U alone,
  beta_eff = 1 - alpha k v1^2/U1^2 where v2=k v1^2 is the
  second-order scalar solution (script; probe alpha=1,k=1 gives
  beta=0.51). beta=1 requires k=0 in this parametrization, a
  second-order scalar-equation result not derived here. 5990A beta
  gap stands, now with its exact condition.
- **GW vs EM cone:** background phi0 const gives
  xi=c_g/c_EM=exp(-2 alpha phi0) (script). Prediction xi=1 requires
  alpha phi0=0 normalization today; GW170817-scale |xi-1|<1e-15
  bounds |alpha phi0| <~ 5e-16, so cosmological phi evolution must
  land on that normalization — premise, not derived.
- **Settings unchanged:** G_*, alpha, s (or P-screen-E replacing the
  tradeoff), a0, Lambda/V0, P-frame-dyn/P-LI, P-degenerate,
  phi0 normalization, beta/r0 profile, cluster d=1/a0(z)/reservoir
  still outside S. Settings Theorem boundary unchanged.
- WALLABY dual-bar loss unchanged; predictions pure-TT/dk=0/kappa=2
  remain conditional as frozen.

## Verdict / upgrade

The covariant form is now explicit and lensing-safe (gamma=1,
kappa=2 exact, auxiliary Phi, Bianchi form correct with dynamical
theta), and the double-counting junction is a proved tradeoff with
the missing piece priced: P-screen-E tick stress screening the
Einstein scalar flux (1-alpha^2)GM -> 0 at fixed tensor G_*=G.
Until S_tick is constructed and shown to do that inside
preferred-frame bounds — or a degenerate cuscuton/DHOST lapse
completion replaces this ansatz — the completion is PARTIAL, ledger
84. Upgrade paths: (1) construct S_tick (khronometric coefficients)
and compute its quasistatic scalar flux + alpha1/alpha2; (2) cuscuton
lapse-gradient completion where Phi=c^2 ln N modifies the Hamiltonian
constraint directly, with degeneracy proven; (3) second-order scalar
solution for beta (k=0 or not); (4) cosmological phi0 evolution vs
xi bound.
