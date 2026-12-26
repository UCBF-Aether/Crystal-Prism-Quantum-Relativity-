# Crew 5997A — TEGR coefficients from FCC energetics?

**Grade: PARTIAL — (1/4, 1/2, −1) NOT derived from crystal elastic
energy; proven a setting relative to crystal premises, with the
actual selector identified: local Lorentz gauge invariance, i.e.
P-frame-dyn clause C2 (5995C), imported as a premise rather than
emerging from energetics. Ledger untouched; SOLVED/STATUS not edited.**
Script `crew5997a.py`, log `run.log`, stdlib only, exact rational
arithmetic, rerun identical.

Read: 5996A (TEGR action choice = C1+C2+C3 imported; upgrade path
named as this coefficient derivation), 5996B (defect counts, density
setting, wrong gauge), 5996C (defect observables, relativistic-defect
= P-frame-dyn relocated). Imported known science, credited, not CPQR
mathematics: teleparallel torsion scalar / New General Relativity
(Hayashi–Shirafuji), Mindlin strain-gradient and Cosserat elasticity.

Conventions: η = diag(−,+,+,+);
T^ρ_{μν} = ∂_μe^ρ_ν − ∂_νe^ρ_μ;
I1 = T^{ρμν}T_{ρμν}, I2 = T^{ρμν}T_{νμρ}, I3 = v^μv_μ with
v_μ = T^ρ_{ρμ}; L ~ a·I1 + b·I2 + c·I3; TEGR point (¼, ½, −1).
Most favourable crystal mapping granted for the test: distortion
β ↔ spatial tetrad perturbation, dislocation density α = curl β ↔
spatial torsion dual, T_{ijk} = ε_{jkm}α_{im}.

## No-go 1: sign — elastic stability cone excludes the TEGR ray (script S1)

Spatial quadratic form decomposes over α = S_dev + (tr α/3)I + A
(5+1+3) with sector coefficients, per unit |sector|², exact:

  S_dev: 2a+b,   trace: 2a−2b,   antisym: 2a+b+2c.

TEGR gives (+1, −½, −1), i.e.
Q_TEGR(α) = |S_dev|² − |A|² − (tr α)²/6
(verified on 200 random integer α, exact). Sign-flipped TEGR gives
(−1, +½, +1). Either way the form is **indefinite**. Elastic and
strain-gradient energy must be ≥ 0 sector by sector or the crystal
is unstable to α fluctuations; the stability cone is
2a+b > 0, a > b, 2a+b+2c > 0. TEGR violates a > b (¼ < ½) and
2a+b+2c = −1 < 0. No positive crystal energetics equals the TEGR
quadratic form, in either overall sign. (Gravitational indefiniteness
is expected — conformal-factor problem — but it is precisely what a
stable crystal energy cannot supply.)

## No-go 2: gradient coefficients are free at fixed FCC constants (S2)

The map (p_S, p_tr, p_A) → (a,b,c) is invertible
(b = (p_S−p_tr)/3, a = (p_S−b)/2, c = (p_A−p_S)/2), so every stable
sector triple is some (a,b,c): sectors (1,1,1) → (½, 0, 0);
(2,1,1) → (5/6, 1/3, −½); (1,3,2) → (5/6, −2/3, ½) — all stable,
none TEGR, all at the same C11, C12, C44. Strain-gradient/Cosserat
coefficients are independent material parameters, not functions of
the three cubic elastic constants. FCC energetics leaves ≥ 2 free
coefficient ratios: underdetermined, before sign even enters.

## No-go 3: FCC anisotropy vs TEGR isotropy (S3)

Menu C11:C12:C44 = 2:1:1 gives K = 4/3, E_g = (C11−C12)/2 = ½,
T_2g = C44 = 1, Zener ratio 2 ≠ 1. Cubic gradient energy may split
p_Eg ≠ p_T2g (four sector coefficients A1g/Eg/T2g/T1g); TEGR requires
p_Eg = p_T2g exactly. That equality is emergent-isotropy tuning —
the same kind of premise 5994C/5996C already flagged — not a
consequence of FCC energetics, which naturally splits the sectors
by a factor 2.

## No-go 4: derivative order and the time sector (S4, S6)

Under the granted mapping, elastic U ~ C|β|² is algebraic in β while
torsion Q ~ |curl β|² carries one derivative squared; Fourier ratio
~(kℓ)² (1/100, 1, 100 at kℓ = 1/10, 1, 10). Matching at all k is
impossible; matching at one k installs ℓ as a new length setting
beside lattice a (seam 2) and defect density ρ (5996B). The
alternative mapping u ↔ tetrad gives smooth torsion d(du) = 0
(5996A) — no coefficients to select. And crystal energetics is
static/spatial: it says nothing about time-derivative terms, so even
matched spatial coefficients would not fix ξ (0.866025 shear cone vs
1, 5996A/C), TT-only content, or masslessness.

## What does select (1/4, 1/2, −1): local Lorentz invariance (S5)

Exact rational linear algebra on the linearised quadratic form
M(a,b,c; k), three integer k vectors: requiring M to annihilate the
gauge subspace δh^ρ_ν = k_νξ^ρ (diffeo, 4) and/or
δh_{ρν} = ω_{ρν} (local Lorentz, 6):

- diffeo alone: null dim 3 — no constraint (I1, I2, I3 are each
  diffeo scalars; torsion de is diffeo-covariant);
- local Lorentz alone: null dim 1, unique ray (a,b,c) ∝ (1, 2, −4);
- both: same ray.

So (¼, ½, −1) is selected uniquely (up to overall scale
1/(16πG), G itself a setting) by local Lorentz gauge invariance —
exactly P-frame-dyn C2 in its Lorentz form. The selector is a gauge
premise about the frame field, not crystal energetics. Generic
(a,b,c) ≠ TEGR breaks local Lorentz invariance (script-checked) and
propagates extra modes (NGR spectrum, imported Hayashi–Shirafuji;
not re-derived here).

## Countermodels (all satisfy FCC + defect + bridge premises)

1. **M_grad**: FCC crystal + positive strain-gradient energy,
   (a,b,c) = (½, 0, 0) spatial form Q = |α|². Stable, same
   C11/C12/C44, not TEGR, no local Lorentz invariance.
2. **M_grad′**: sectors (2,1,1) → (5/6, 1/3, −½); same verdict.
3. **M_cubic-split**: p_Eg ≠ p_T2g gradient sectors, mirroring the
   menu's own E_g:T_2g = 1:2 split; anisotropic, dk generic
   (5996C channel), not TEGR.
4. **M_TEGR**: coefficients tuned to (¼, ½, −1): TT at c, ξ = 1
   (5996A) — but spatial form indefinite, so not a crystal energy;
   premise C2 imported, witnessing the gap is gauge/action
   selection, not energetics.
5. **M_kinetic**: TEGR spatial coefficients with non-relativistic
   kinetic completion: ξ = 0.866025 branch. Spatial energetics
   cannot exclude it; C3 still separate.

## Honest labels / verdict

Derived/script-checked: sector decomposition and closed form
Q_TEGR(α) exact; stability-cone exclusion in both signs;
invertibility and stable non-TEGR countermodels at fixed FCC
constants; Zener ratio 2; (kℓ)² scaling; gauge nullspace dims
3 (diffeo) / 1 (Lorentz) with ray (1,2,−4) exact at three k.
Imported/anchored: TEGR/NGR coefficient conventions and extra-mode
spectrum, strain-gradient coefficient independence, FCC menu,
GW170817 selector via 5996. Settings remaining: P-frame-dyn
C1+C2+C3 whole (C2 now pinpointed as the coefficient selector),
ℓ, ρ, a, G overall scale. **Advance:** the 5996A upgrade path is
closed negatively — coefficient tuning cannot come from crystal
energetics, for sign reasons before counting reasons; it is
equivalent to assuming local Lorentz invariance of an independent
frame field. Next attack, if any, must derive that gauge invariance
(or independent frame dynamics, 5995) from architecture — deriving
C1/C2, not a shortcut around them. Do not reopen averaging/RG
(5994C), density-ratio (5993C), or defect kinematics (5996).
