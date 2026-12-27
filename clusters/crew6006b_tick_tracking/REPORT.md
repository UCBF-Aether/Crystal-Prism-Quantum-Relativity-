# Crew 6006B — tick tracking + V constancy from medium dynamics
**Grade: PARTIAL (exact conditional routes) / NOT SOLVED. Ledger untouched (84).**
`PREREG.md` before run, `crew6006b.py`, `run.log` (rerun identical).

## Identification audit
Scaffold Omega0=a0/V=4.459154e-16 Hz, tau=71.06 Myr are identities in
{a0,V}. With H0=67.4, beta=Omega0/H0=204.147 and alpha=V/c=7.8054e-4;
alpha*beta=a0/(cH0)=0.159345 vs 1/(2pi)=0.159155. Tick tracking + V
constancy is exactly alpha and beta both epoch-constant. But carrier
5991A has phase foliation/speed c_ph and no Omega0 frequency term, so
identifying scaffold Omega0 with a physical medium tick is itself
**P-tick-id**, not supplied by medium dynamics.

## V constancy: exact conditional, epoch-invariance not derived
Micro form V=hbar/(m_eff xi_coh)=233.68 km/s; with xi_coh=hbar c/E0,
V=N_coh E0/(m0 c)=234.12 km/s (xi rounding). Hence
dlnV=dlnN_coh+dlnE0-dlnm0-dlnc. IF N_coh,E0,m0,c are epoch-independent
settings, V constancy is exact. Stated dynamics does not prove that:
collective E0(z)/N_coh(z) evolution realizes V=V0 E(z)^q for q=-0.5,0.5,1
with the same local formula. Elastic reading V=f sqrt(K/rho) also needs
sector fraction f and K/rho constancy; unfractioned w=(V/c)^2=6.09e-7,
while phonon w=1/3 gives c/sqrt3 and strain w=-1 gives c.

## Tick tracking: natural medium scalings do not give E(z)
Required Omega ratios: E(0.89)=1.651, E(2.3)=3.388.
- Intrinsic oscillator/fixed gap: 1, 1 (p=0).
- Comoving mode/thermal tick: 1+z =1.890, 3.300; p_eff=2.22/0.90/0.71
  at z=0/0.89/2.3, only accidentally near p=1 around z~0.89.
- GP chemical potential with conserved density, mu~n: (1+z)^3=6.751, 35.937.
- Ricci coupling sqrt(R/R0): 1.248, 2.093; today needs xi_R=4481.3 in
  Omega^2=xi_R R (conformal 1/6 gives Omega/H0=1.245, not beta=204.1),
  and radiation-era R~0 breaks tracking.
Expanding oscillator theta''+3H theta'+omega0^2 theta=0 keeps adiabatic
frequency omega0: H damps, it does not attract frequency to beta H.
Dimensional audit: H0, H0/2pi, sqrt(G rho_crit), c/xi_coh, V/xi_coh,
kB T_CMB/hbar miss Omega0 by factors 204 down to 1e32; only identity
1/tau and inserted beta H0 land on it. Tracking also means length
V^2/a0=17.0 kpc scales as H^-1 at fixed tiny Hubble fraction, unforced.

## Relaxation route: strongest conditional, still premise stack
Maxwell/viscoelastic lag eps_dot=H-Gamma eps with a0=A eps and fixed
A,Gamma,V gives steady a0=A H/Gamma, hence a0(z)=a0 E(z) and
Omega=a0/V tracks. Today fixes only A/Gamma=a0/H0. Integrated from z=99:
eps/steady at z=0.89 is 214.55 for Gamma=H0, 5.448 for Gamma=10H0,
1.0092 for Gamma=Omega0, 1.0018 for Gamma=1000H0. Fast relaxation
tracks; slow relaxation remembers early H and fails normalization.
Gamma=Omega0 requires A=204.1 a0 and is self-referential unless Gamma is
independently derived. No stated medium equation supplies eps, unit H
source coefficient, A, or Gamma. If u=a0^2/G were 1/2 K eps^2, required
K=3.263e-10 to 1.360e-5 Pa for Gamma/H0=1..204, versus C44=4.6205e34 Pa:
eps must be soft collective/defect lag with own modulus/viscosity, not
literal FCC strain. Attractor Omega_dot=-Gamma(Omega-beta H) likewise
tracks only after beta H target is inserted; beta=204 is not derived.

## Strain tracker / countermodels
u=k a0^2/G proportional H^2 is fixed critical fraction by definition:
fraction 0.213 for k=1, 0.668 for k=pi. Constant-w medium cannot track
all eras (w=0 matter, 1/3 radiation, -1 Lambda); tracker potential and
fraction are imported dynamics/coefficient, DE-scale per 5989A.
Explicit family Omega~E^p, V~E^q gives a0~E^(p+q), BTFR Vf shift at
z=0.89 from -6.1% to +36.8% across script menu. Realize V(z) via
E0(z)/N_coh(z), Omega(z) via mu(z)=hbar Omega(z) or relaxation target;
epoch carrier/vortex/thermo forms unchanged. No stated premise contains
an epoch-derivative equation selecting p=1,q=0. Fundamental-variable
choice is the issue: fix Omega gives p=0, fix beta gives p=1, fix a0
gives p+q=0; dynamics stated so far does not choose among them.

## Verdict / upgrade
V constancy is exact conditional on fixed microphysical settings.
Tick tracking is exact conditional on P-tick-id plus fast relaxation
with fixed A,Gamma (or inserted beta H attractor). Jointly NOT derived
from medium dynamics. Upgrade: derive Omega0 as a physical collective
mode, derive eps equation with H source coefficient and Gamma,A from
defect/viscoelastic medium parameters, and prove E0/N_coh/m0 epoch
invariance rather than assuming settings are time-fixed; then frozen
p=1,q=0 is a prediction, not a parameterization choice.
