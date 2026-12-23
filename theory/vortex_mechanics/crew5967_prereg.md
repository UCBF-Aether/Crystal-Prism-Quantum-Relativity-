# Crew 5967 prereg — WHOLE-UNIVERSE THERMODYNAMICS: cosmic phase/temperature/entropy gradient setting L and breaking magnitude
Date 2026-12-23. Written BEFORE computing.
Context given, not re-derived: staircase E0-E8 BERPC; selection
5935-5965: driven clock Kapitza window (Floquet L<1.87510), L unfixed
(5960: L=sqrt(alpha), alpha free; enrich bracket s=L/sqrt6 in
[0.3,0.5] => L in [0.7348,1.2247]; E0=C44 a^3=746.3 MeV,
a=1.372937e-15 m, tau=a/c); 1-bit boundary (sign input); masses
settings; arrow e-folds missed alpha 27-45% (5934).
Closed 5918-5965 not repeated: no selection re-score, Kapitza,
clock, pinning, sign, mass, or alpha-e-fold rerun. Prior horizon
thermodynamics for V0 (Crews 186/414/415, ledger) and de Sitter
bounds (863/1167/1703/1743) respected, not repeated: this crew asks
only whether cosmic thermodynamics sets the DRIVE amplitude L /
breaking magnitude, a different target.

Novelty grep BEFORE compute (case-insensitive substring counts,
CPQR-SOLVED.md / STATUS.md): whole-universe thermodynamics 0/0,
cosmic temperature gradient 0/0, entropy gradient 0/0,
temperature gradient 0/0, thermal amplitude 0/0,
de Sitter temperature 0/0, horizon entropy per 0/0,
phase transition freezing 0/0, crew5967 0/0; freeze-out 23/12,
Kibble 5/4, equipartition 11/5 (prior generic/other-target uses);
bare 5967 55/55 = numeric substrings inside long numbers, not crew.

## Hypothesis / routes fixed in advance (no additions after numbers)
Thermal drive model (only identification tested): equipartition for
order parameter q, (1/2)(alpha E0)<q^2>=(1/2)k_B T per voxel, drive
amplitude s=q_rms, s=L/sqrt6 (5960). Hence L=sqrt(6 k_B T/(alpha E0)).
R1 Present-day temperatures: T_CMB=2.7255 K; de Sitter/Gibbons-Hawking
   T_dS=hbar H0/(2 pi k_B), H0=67.4 km/s/Mpc (stated input);
   also T at a0 Unruh scale hbar a0/(2 pi c k_B), a0=1.043442e-10.
   L at alpha=1, and alpha required for L in bracket.
R2 Frozen at phase transition: T_f needed for L in bracket at
   alpha=1 (and scaling in alpha); degeneracy: one equation,
   unknowns (alpha,T_f) — check whether any CPQR equation on disk
   fixes T_f independently (grep T_c/transition temperature in
   ledger/STATUS counts recorded in script; absence = input).
   Kibble-Zurek freeze length at T_f (radiation-era H, exponents
   nu=0.63,z=2 stated as external inputs): does xi_f/a fix L or s?
R3 Gradients: CMB dipole dT/T=1.23e-3, anisotropy 1e-5 (stated
   inputs) as breaking magnitude epsilon; entropy gradient per
   voxel a/R_H; compare to s bracket [0.3,0.5] and to 1-bit bias:
   DeltaF/k_B T needed for sign bias p=0.75/0.9/0.99
   (=ln(p/(1-p))), epsilon=DeltaF/E0 at T_CMB and at T_f.
R4 Horizon entropy density: S_hor/k_B=A_H/(4 l_P^2), R_H=c/H0;
   per voxel (S/k_B)/N_vox, N_vox=V_H/a^3; also de Sitter radius
   R_dS=R_H/sqrt(0.685). Menu guard: functions sqrt(x), x, -ln x,
   1/sqrt(x) of x=S_per_voxel — spread vs L bracket; counts as
   derived ONLY if an equation links x to L (none assumed).

## Bars fixed in advance
SOLVED: a route fixes L uniquely inside [0.7348,1.2247] (or s in
[0.3,0.5]) with no free alpha/T_f/epsilon/function choice and no
identity (rho defined from c etc.).
PARTIAL: sharp quantitative exclusion/degeneracy: present-day
routes miss bracket by >=3 dex at alpha=1, frozen route shown
exactly degenerate (T_f<->alpha), gradient magnitudes miss s
bracket, horizon-entropy-per-voxel quantified with menu spread.
NOT SOLVED: routes land in bracket only via free choices, or
exclusions <3 dex / degeneracy argument fails independent rerun.
Ledger 84 (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
unchanged unless SOLVED-grade; ledger/STATUS not edited.
Independent rerun: separate script, alternate algebra (log10 dex
route, T_f from s directly, S_per_voxel via closed form
3 a^3/(4 l_P^2 R_H) derived independently in code comments).
