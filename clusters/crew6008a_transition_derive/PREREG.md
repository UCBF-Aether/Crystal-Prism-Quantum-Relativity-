# Crew 6008A prereg — derive transition from galaxy LF + separation + coherence/field eq
Read: 6007C (sep=Ra0 candidate M_trans~3.4e14, ansatz fs/Mgal), 6003A
(no coherence length in nonlinear Poisson; d=1 premise), 6002A (entrainment ansatz).

Frozen inputs (external, not fitted to cluster scores):
- Cluster satellite SMF Schechter alpha=-1.09, Mch=1.23e11 Msun
  (Kravtsov et al. cluster SMF, arXiv:1401.7329); sensitivity
  alpha in [-1.3,-0.9], Mch in [0.67,1.23]e11 (field m*=6.7e10,
  alpha=-1.155, Baldry et al. arXiv:0901.0706; Chiu+2016 M0=1e11).
- fstar: fixed 0.01875 (6007C) AND Chiu scaling used in 6004A
  fstar=0.011*(M/6e14)^-0.37*(1+z)^0.26, z=0 and z=0.5.
- a0=1.043442e-10, fb=0.157 (and 0.11 sensitivity), H0=70, Om=0.3.

Tests, in order:
1. LF moments: number above thresholds 1e9/1e10/0.1Mch/Mch, mass-weighted
   and sqrt-sum effective galaxy mass; mean-cell separation
   sep=R500/N^(1/3) and Poisson nearest-neighbour 0.554*sep.
   Solve sep=Ra0,cluster for M_trans for every definition.
2. Field-equation criteria that could select a transition WITHOUT the
   coherence premise: (a) percolation filling factor of per-galaxy
   deep domains r_a,i=sqrt(G m_i/a0); (b) two-source/EFE dimensionless
   separation d/r_a,gal; (c) background gbar/a0. Check mass scaling/sign.
3. Equivalence: sep=Ra0 <=> one galaxy per coherence cell (Ra0^3 volume);
   state what premise that imports (6003A).

SOLVED bar: M_trans within factor 2 of empirical ~3e14 robustly across
LF parameters AND separation definitions, AND a field-equation criterion
(not the coherence premise itself) selects sep=Ra0. Else PARTIAL/NOT
SOLVED, ledger untouched. No scoring/tuning on seen samples.
