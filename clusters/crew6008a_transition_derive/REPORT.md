# Crew 6008A — Transition derivation: galaxy LF separation + coherence/field eq
**Grade: PARTIAL / NOT SOLVED by preregistered bar. Ledger untouched (84).**
`PREREG.md` before run (sha256 f510d264…13e4), `crew6008a.py`, `run.log`
rerun identical, stdlib only. No scoring/tuning on seen samples.

## LF leg (ansatz inputs replaced by measured ones)
Cluster satellite SMF alpha=-1.09, Mch=1.23e11 Msun (Kravtsov et al.,
arXiv:1401.7329); Chiu+2016 M0=1e11, fstar=0.011 at 6e14/z=0.9 with
6004A scaling fstar∝M^-0.37(1+z)^0.26. Schechter moments exact:
sqrt-sum effective galaxy mass m_eff=2.96e10 Msun (the mass that enters
6003A sqrt-sum unmerging), mass-weighted 1.12e11, number-mean above
1e10 = 5.21e10. 6007C's assumed Mgal=1e11 was therefore ~3.4x the
sqrt-effective mass — its M_trans=3.4e14 was partly that choice.

M_trans (sep=Ra0,cluster, mean-cell sep=R500/N^1/3, z=0, Chiu fs):
N>1e9: 1.28e14; N_sqrt: **1.52e14**; N>1e10: 2.75e14; N>0.1Mch:
3.03e14; mass-weighted: 4.93e14; N>Mch: 22.4e14. Poisson
nearest-neighbour sep (0.554 prefactor) divides these by ~3-5
(N_sqrt: 0.32e14). Sensitivity N_sqrt/cell over alpha∈[-1.3,-0.9],
Mch∈[0.67,1.23]e11: 0.33–2.42e14; fb=0.11: 2.43e14; z=1: 1.01e14.
So LF-based M_trans is order-1e14 and within ~2x of the empirical
~3e14 break only for some definitions (threshold ~1e10 / mass-weighted);
the definition spread is >10x. Bar leg 1 (robust factor-2) FAILS.
sep/Ra0 (N_sqrt, Chiu): 1.84/1.17/0.77/0.49 at M14=0.3/1/3/10 —
smooth M^-0.377 crossing, no step, consistent with 6007C smooth
overprediction growth.

## Field-equation leg (bar leg 2 FAILS — no criterion selects sep=Ra0)
- **Percolation:** filling factor of per-galaxy deep domains
  r_a,i=sqrt(G m_i/a0), LF-integrated sum m^3/2: f=1.9e-4 (M14=0.3)
  falling to 5.2e-5 (M14=10), vs percolation ~0.29. Three orders
  short and wrong sign (f∝M^-0.37 Chiu fs, M^0 fixed fs): domains
  never overlap, at any mass. No percolation transition.
- **Two-source/EFE:** r_a(m_eff/0.8)=7.0 kpc vs sep~150-250 kpc,
  d/r_a,gal~36 >>1 at all masses: per-galaxy vortices are always
  in the separated sqrt-sum regime; nothing merges at 3e14.
- **Background:** gbar/a0=0.028–0.091 (M14=0.3–10), smooth, no
  crossing of unity (that is 6007C T1 at 1.34e18).
- **Equivalence:** sep=Ra0 <=> N_gal=(R500/Ra0)^3=N_eff^3 <=>
  exactly one (effective) galaxy per Ra0^3 coherence cell. That is
  the 6003A coherence premise restated, not a field-equation output:
  nonlinear Poisson has no coherence length (6003A), so importing
  cell size Ra0 is the setting that creates the transition.

## Verdict / upgrade
LF derivation sharpens 6007C: transition scale ~1–3e14 is real
order-of-magnitude for mass-relevant galaxy counts, but it is
definition-dependent at >10x and exists only conditional on the
Ra0-coherence premise; every premise-free field-eq criterion
(percolation, two-source, background) gives no transition or the
wrong sign. NOT SOLVED. Upgrade unchanged in kind: derive coherence
length/anisotropy from vortex dynamics (6003A/6004B door), or accept
d=1 + sep=Ra0 as named settings and blind-score direct-WL
groups+clusters 0.3–10e14 once with frozen w(M,fgas). Prediction if
premise holds: M_trans falls with z (1.52→1.01e14, z=0→1, a0(z) leg)
and with fb; a z-independent break at 3e14 would pressure it.
WALLABY dual-bar loss unchanged.
