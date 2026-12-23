# Crew 5936 preregistration — DIRECTION SELECTION BY DYNAMICS / HISTORY / ARROW
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep and reading closed-crew records only).

## Novelty check (grep first, as tasked)
Line counts, `grep -i -c` on CPQR-SOLVED.md / STATUS.md:
hysteresis 3/2 (Crews 634/641 Chirikov/autoresonance rescue-not-claimed,
2324 name trap — none is gradient-direction hysteresis selection),
cosmological arrow 0/0, arrow of time 0/0, direction selection 0/0,
gradient direction 0/0, dynamics 95/47, history 34/14, anneal 1/1,
relaxation 62/22, attractor 12/8, basin 16/2 (generic prior usage).
Dynamics/history/arrow as a selector of the Crew 5935 time-gradient
direction is not in either ledger. Ledger 84 counted wins (42 SOLVED,
18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED); report only, do not edit.

## Given (Crew 5935 PARTIAL, not re-earned here)
E4 coupling sum_{r in S}(g.r)^4: row(P) gradient selects unique D5
strict-win 0.22360 (6.04x enrichment), canonical E4 selects it 3/8
directions, hysteresis CW/CCW final differs 44%, direction and
E2-vs-E4 form unselected, rep A2 orbit 0 wins in row/ker cells.
Closed 5918-5934 (combinatorics/fiber/volume/VEV-layer/jewel/E9-E11/
clock/fractal/push/phonons) and 5935 static coupling: not repeated.
Geometry (E8 roots, P, shells, 27 D5s, 1120 A2s, G order 192, unique
D5, rep A2 orbit) reused from 5918/5920/5935 constructions, credited.

## Question
Can dynamics, history/hysteresis, or cosmological-arrow alignment
select the gradient direction g (and ideally the coupling form)
without a continuous hand-pick — i.e. attractor/basin structure or
the arrow does the selecting, initial conditions (ICs) at most
isotropic/canonical, no fitted parameter?

## Closed candidate list (no additions after numbers)
D1. Root-sum potentials V_{2k}(g)=sum_{all 240 roots}(g.r)^{2k},
    k=1,2,3,4, extremised on S^7 (both signs). Anisotropy
    (max-min)/mean by sampling + multistart projected-gradient
    optimisation; winner (D5/A2, E2/E4) at global extrema.
    (k<4 expected isotropic by E8 invariant degrees 2,8,12,...;
    k=4 is first anisotropic — a principled, not fitted, form.)
D2. Staircase potentials, extremised on S^7, both signs:
    (a) shell-weighted quartic sum_r rho_r^2 (g.r)^4 and
        sum_r rho_r^4 (g.r)^4, rho_r = |P r| shell radius;
    (b) projection quartic sum_{a=1..3} ((P g)_a)^4;
    (c) projection quadratic ||P g||^2 (control: subspace only?).
    Multistart optimisation (seeded, >=2000 starts): distinct
    attractor directions (clustered mod sign), basin fractions from
    isotropic ICs, D5/A2 winner at each attractor under E4 and E2,
    whether attractors form G-orbits and whether G fixes unique D5.
D3. Co-evolution dynamics (history): incumbent S (27 D5s; separately
    1120 A2s) and direction g evolve together — g ascends
    E_form(S;g) on S^7 (projected gradient, fixed step schedule),
    S switches to argmax challenger when beaten by relative margin
    delta in {0, 0.05}. Forms E2 and E4 separately. ICs: g isotropic
    in R8 and in row(P); S0 = argmax at g0 (no hand-pick). N>=4000
    (D5) / >=2000 (A2) seeded runs: convergence, final-S distribution,
    target fraction vs uniform (1/27; 4/1120) and vs static 5935
    baseline, distinct final attractors.
D4. Arrow-as-sweep hysteresis: coupling E_lambda = E2 + lambda E4
    (scores normalised per form), lambda swept monotonically
    log10 lambda in [-3,3] (arrow = sweep direction; reverse sweep
    as control), incumbent retained unless challenger beats it by
    delta=0.05. g row(P)/ker(P)/R8 seeded samples (N>=20000):
    final target fraction sweep-up vs sweep-down vs static E4/E2.
D5. Arrow-as-alignment / rotation sign: (i) dof count — arrow is
    timelike/expansion-isotropic, alignment can at most fix the
    row(P) subspace (S^2 of directions remains; target prob is the
    5935 row(P) number, recomputed fresh-seed as control);
    (ii) CW-only rotation (arrow fixes rotation sign, 5935 T3 setup,
    E2 and E4, planes in R8 and in row(P), delta=0.05): final
    incumbent target fraction CW vs CCW vs uniform/static.
    |g|(t) history alone: scale/sign invariance (5935) — stated,
    rechecked numerically in D4 normalisation.

## Quantitative bars (fixed in advance)
- SOLVED: one candidate, no continuous input and no fitted
  parameter, whose attractors/final states select BOTH unique D5
  (1/27) and rep A2 orbit (exactly its 4, or rep alone) with
  probability >=0.99 over the stated ICs, margin >1e-9, AND the
  E2-vs-E4 form is itself selected by the dynamics/arrow (not
  chosen by hand). Ledger would move only then.
- PARTIAL (new mechanism, beyond 5935): not SOLVED, but either
  (i) a D1/D2 potential's global extrema form a discrete set
      (G-orbit or finite) ALL of whose members strictly select the
      unique D5 under the matching-order coupling, with combined
      basin fraction >=0.5 from isotropic ICs — direction selected
      up to a symmetry fixing the target; or
  (ii) D3/D4/D5 final target fraction enriched >=2x over BOTH
      uniform and the corresponding static 5935 baseline, Wilson
      95% excluding both — history/arrow adds selection power.
  Generic hysteresis, generic attractors, subspace-only selection,
  and re-deriving 5935 enrichment do NOT earn PARTIAL.
- NOT SOLVED: neither bar — attractors degenerate/multiple with
  target fraction at baseline, arrow fixes only sign/subspace/sweep
  order, history locks in the IC; selection relocated into
  potential form/sign, plane/phase, or initial incumbent.
Files: crew5936_prereg.md, crew5936_check.py, crew5936_summary.json,
crew5936_build.md. Independent rerun of outbound numbers required.
