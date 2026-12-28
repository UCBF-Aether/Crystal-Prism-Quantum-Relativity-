# Crew 6061 prereg — derive P-xi-nn kernel-range mechanism, no fitted weights
Frozen before the crew script. Exploratory scratch disclosed: shell, PY
hard-sphere, and attractive-tail potential values were eyeballed in scratch
before this prereg; bars below are unchanged from Crew 6028 and no parameter
was tuned after seeing scratch (mechanism list fixed here, all reported).

Prior: 6028 PFC kernel D(k)=r+lambda(1-(k/q)^2)^2, all quartic signs
(w<0 plain FCC, v>0 equal-amplitude, C>0 bounded) iff lambda in exact
(24811/2025, 4187/225) = (12.2523, 18.6089); xi=d_nn gives
lambda=3pi^2/2=14.804 inside, as named premise P-xi-nn, NOT derived.
6022 slaving: u=1/2-1/(2Dax)-1/(2Ddiff), v=-1/4+1/(2Dax)+1/(2Ddiff)-1/(4D2q),
w=1-3/Dax, C=9-12/Dax-6/Ddiff-1/D2q (w<0 branch). FCC q d_nn = 2pi sqrt(3/2).
Harmonics k/q = 2/sqrt3 (axis), sqrt(8/3) (diff), 2 (double).

Question: can a microscopic mechanism DERIVE xi=d_nn (equivalently lambda in
window with harmonic signs), rather than naming it?

Preregistered mechanisms (no continuous parameter fitted to the window):
M1 NN delta-shell kernel D=1-A j0(k d_nn), A fixed by onset D(q)=0.
M2 Discrete FCC nearest-neighbour coupling D=1-(1/12)sum_NN cos(k.delta).
M3 Percus-Yevick hard-sphere liquid at freezing eta=0.494 (Hansen-Verlet
   regime), D=1/S(k); identifications sigma=d_nn and density-consistent
   d_nn=1.145 sigma both reported; eta sensitivity 0.40/0.45/0.494.
M4 Attractive-tail RPA D=1+A Vhat_attr(k), A fixed by onset D(q)=0;
   Lennard-Jones tail (WCA split, min at d_nn) and Morse tails alpha d=3,6,9.
M5 Bending-stiffness pricing: lambda=kappa_b q^4/B mapping, exact
   kappa_b/(B d_nn^4) interval equivalent to the lambda window.

Exact sub-theorems to prove in script:
T1 Depth scaling: V->sV leaves q and d_nn unchanged, scales curvature
   lambda by s; range alone cannot fix lambda without onset/strength input.
T2 Onset shape-number: D=1+A f(kd), D(q)=0 => D_h=1-f(k_h)/f(q),
   lambda_eff from f''(qd)/f(q) only; amplitude cancels.
T3 Harmonic bound: if all D_h<=2 then C<=-1/2 (quartic boundedness fails);
   C>0 requires some D_h>2, PFC window has Ddiff~41 at xi=d_nn.

Bars for SOLVED derivation: a mechanism above, with no fitted continuous
parameter and premise not restating xi=d_nn, gives lambda_eff in
(12.2523,18.6089) AND w<0, v>0, C>0 at FCC harmonics (or sextic-physical
A_c<=1/8 with |eta_ax|/A<1 at A_c and pattern competition checked).
Otherwise grade PARTIAL / exact no-go as scoped, price the missing
dimensionless stiffness ratio, ledger 84 untouched, parent grades.
Push + varied post per standing instruction regardless of grade, honest label.
