# Crew 6013C — FCC crystal geometry: coordination shells + Fourier dual

**Grade: EXACT (known crystallography, script-verified) / no new physics.
Ledger untouched (84).** PREREG.md before run; crew6013c.py stdlib only,
ALL PASS, rerun identical. Convention: conventional cubic cell a=1;
FCC points (i,j,k)/2 with i+j+k even; NN distance a/√2.

## Coordination shells (two constructions agree exactly, ball m≤36, n=458)

m=(2r/a)², count, cumulative, r/r_NN, type (|i|,|j|,|k|):

| m | count | cum | r/a | r/r_NN | type |
|---|---|---|---|---|---|
| 2 | 12 | 12 | 0.707107 | 1.000000 | (1,1,0) |
| 4 | 6 | 18 | 1.000000 | 1.414214 | (2,0,0) |
| 6 | 24 | 42 | 1.224745 | 1.732051 | (2,1,1) |
| 8 | 12 | 54 | 1.414214 | 2.000000 | (2,2,0) |
| 10 | 24 | 78 | 1.581139 | 2.236068 | (3,1,0) |
| 12 | 8 | 86 | 1.732051 | 2.449490 | (2,2,2) |
| 14 | 48 | 134 | 1.870829 | 2.645751 | (3,2,1) |
| 16 | 6 | 140 | 2.000000 | 2.828427 | (4,0,0) |
| 18 | 36 | 176 | 2.121320 | 3.000000 | (3,3,0)×12 + (4,1,1)×24 |
| 20 | 24 | 200 | 2.236068 | 3.162278 | (4,2,0) |
| 22 | 24 | 224 | 2.345208 | 3.316625 | (3,3,2) |
| 24 | 24 | 248 | 2.449490 | 3.464102 | (4,2,2) |

All occupied m even (parity). Cumulative to r=7.071a: 5978 vs continuum
4·(4π/3)r³=5923.8, ratio 1.0091 (density 4/a³, V_prim=a³/4 exact).

## NN shell = cuboctahedron, exact combinatorics

12 neighbours; 24 edges (NN-separated pairs), degree 4 per vertex;
8 triangular faces (triples pairwise NN); Euler 12−24+14=2 with
8 triangular + 6 square faces. Angle census between NN vectors:
60°/90°/120°/180° = 24/12/24/6 pairs (dot census exact).
Packing fraction of NN-touching spheres π/(3√2)=0.740480.

## Fourier dual = BCC, exact

Structure factor of the 4-atom conventional basis: F=4 iff h,k,l
unmixed (all even or all odd), F=0 otherwise — checked in exact ±1
phase arithmetic over the 9³ hkl cube. Reciprocal primitive combos
b₁=(−1,1,1), b₂=(1,−1,1), b₃=(1,1,−1) (units 2π/a) generate exactly
the unmixed triples (ball |G|²≤27, n=169): even triples = corner
sublattice, odd = body-centre coset — BCC with conventional cube
4π/a. Reciprocal shells |G|² (units (2π/a)²), count, cumulative:

3:8 (cum 8, {111}), 4:6 (14, {200}), 8:12 (26, {220}), 11:24 (50,
{311}), 12:8 (58, {222}), 16:6 (64, {400}), 19:24 (88, {331}),
20:24 (112, {420}), 24:24 (136, {422}), 27:32 (168, {333}×8+{511}×24).

Note the dual asymmetry: real-space first shell 12 at r_NN, reciprocal
first shell 8 ({111}) then 6 ({200}) — FCC↔BCC, neither self-dual;
dual of dual returns FCC (bounded exact check).

## Brillouin zone + Poisson duality

BZ = truncated octahedron, volume (2π)³/V_prim = 32π³/a³ = 992.201
(a=1); 8 hexagonal {111} faces at |G|/2 = π√3/a = 5.441398 (L point,
closer), 6 square {200} faces at 2π/a = 6.283185 (X point).
Theta/Poisson identity θ_FCC(t) = θ_{L*}(1/t)/(V_prim t^{3/2})
verified numerically at t=0.7, 1.0, 1.6 to relative error ≤2.2e-16
(truncation far inside tolerance; L* = unmixed triples, G=2πL*).

## Honest label / CPQR relevance

All of the above is standard crystallography, credited as such; the
script's value is exact, rerunnable receipts in CPQR's own convention.
CPQR content is only the substrate identification: 12-fold NN
cuboctahedron, shell radii in units a/√2, BCC Fourier dual with
{111}/{200} BZ faces — the geometry any FCC elastic/carrier claim
(κ menu 7/4, 2, 5/2; C44 ratios) must be consistent with. No
coefficient derived here, no setting removed, WALLABY loss unchanged.
First run had two boundary-truncation comparison failures (cube vs
ball); fixed by restricting to interior balls, recorded in run
history, final run ALL PASS.
