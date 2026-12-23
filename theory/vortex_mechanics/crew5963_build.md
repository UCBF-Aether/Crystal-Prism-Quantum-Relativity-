# Crew 5963 build — independent rho/U0 closing L: PARTIAL (L NOT closed)
Date 2026-12-23. Prereg before compute; check + independent verify
(27/27 PASS, per-voxel-energy algebra + Decimal Pi). Ledger 84 counted
wins (42 SOLVED/18 DERIVED/22 VERIFIED/2 CONSTRUCTED) UNCHANGED;
ledger/STATUS not edited (not SOLVED-grade).

## Result in one line
No canon equation fixes rho or U0, so L stays an input. What is new
beyond 5960: the general form L^2=U0/(rho c^2), a 16-pairing
provenance matrix, and quantified prices for the defect and
Lindemann routes. The exact missing input is one dynamical equation:
action kinetic coefficient rho, OR V_E8/selection amplitude U0, OR
defect cutoff+core — with provenance, not normalisation.

## R1 Action audit
Canonical action (107 lines) + v14 (54): rho mentioned, assigned
nowhere (0 assignments); V_E8 mentioned, amplitude assigned nowhere.
"kappa, lambda, g_c not computed from first principles" is OPEN in
canon itself. So neither side of U0/rho is canon-fixed.

## R2 Pairing matrix L=sqrt(U0/(rho c^2)), enrich L in [0.735,1.225]
In-window (5/16): rho_lat x C44 L=1.000 (identity x normalisation);
rho_lat x V''/a L=0.784 (shared C44 family); quantum x quantum
L=1.000 (exact identity); E_coh x E_coh L=1.000 (exact identity,
asserted scale cancels); AND one cross-scale: m0/a^3 x hbar c/a^4
L=0.878, closed form 2/sqrt(C44 a^4/(hbar c))=2/sqrt(5.193).
That cross hit is NOT a derivation: m0 is reverse-engineered from
C44/c^2 and U0=hbar c/a^4 is an asserted identification; no canon
equation on either side. It lands in-window only because the
dimensionless group C44 a^4/(hbar c)=5.19 is O(1) — the whole
C44/quantum family spans L=0.44..2.28, so the x2.8 alpha slack
cannot discriminate O(1) identifications. Every E_coh cross pairing
misses by ~3.0-3.4 dex (L=0.00044..2277): the asserted 144 eV scale
is the only one decisively excluded as U0 or rho partner.
Floquet-stable (L<1.875): 10/16, incl. m0 x V''/a L=1.568 (=5960 L_E).

## R3 Defect route price
Screw dislocation alpha=ln(R/a)/(4pi): alpha=0.54 needs R/a=885
(R=1.22e-12 m); alpha=1 needs R/a=2.87e5 (3.94e-10 m); alpha=1.50
needs R/a=1.54e8 (2.11e-7 m); Floquet edge alpha=3.516 needs
R/a=1.54e19 (R=21.2 km). Edge (nu=1/4): 162 / 1.24e4 / 1.38e6.
No canon cutoff R is stated, and R spans 5+ dex across the enrich
window — defect route trades alpha for an equally free ln R.

## R4 Lindemann/zero-point price
Independent m=hbar/(a c)=2.562e-28 kg: L=1/(2 delta^2); enrich
window needs delta=0.64..0.82 (L=1: delta=0.707), vs physical
Lindemann delta=0.1-0.15 giving L=50 / 22.2 (Floquet-dead).
With m0=3.326e-28 kg, L=1 implies delta=0.621; delta=0.1 gives
L=38.5. Zero-point route cannot close L at any physical delta.

## R5 Buckingham Pi
Groups: kappa=0.8614, V/c=7.81e-4, a0 a/V^2=2.62e-36,
a0 a/c^2=1.59e-42, C44 a^4/(hbar c)=5.193. alpha=(5.193)^p hits
0.54 at p=-0.374 and 1.50 at p=+0.246 with all constants fixed:
dimensions alone fix nothing; a dynamical equation is required.

## Grade: PARTIAL
Per prereg bars: exact general form + matrix provenance + R3/R4
quantified missing inputs + R5 theorem delivered; SOLVED bar (canon
equation fixing U0/rho) not met — canon assigns neither rho nor
V_E8 amplitude. L=1 remains conditional, alpha in [0.54,1.50]
enrich / <3.516 Floquet as in 5960. Next strike must supply the
named equation (rho from kinetics, U0 from V_E8/selection amplitude
with derivation, or defect core+cutoff from canon), not another
O(1) identification — R2 shows those cannot discriminate.

Files: crew5963_prereg.md, crew5963_check.py/.log,
crew5963_summary.json, crew5963_verify.py/.log, crew5963_build.md.
