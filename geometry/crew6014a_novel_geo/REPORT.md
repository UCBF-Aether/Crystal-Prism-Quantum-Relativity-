# Crew 6014A — Novel exact geometry invariant search (E8 projection)

**Grade: PARTIAL (exact candidate invariant package) / novelty conditional,
NOT proven first. Ledger untouched (84).**

Preregistration frozen before computation: `PREREG.md`,
sha256 `30d13c38a3921869910711da3a36ddaf6986a1df4508020f3c02f51adfb2d767`.
Script `crew6014a.py` (stdlib only, exact Q(phi) arithmetic, floats only for
display ordering), rerun identical (`run.log` = `run2.log`),
ALL EXACT CHECKS PASS.

Projection: `p_k=(x_k+phi*x_{k+4})/sqrt(2+phi)`, k=0,1,2, x=root/2.
240 roots -> 137 positions, 12 shells (origin + 11 nonzero),
multiplicities 60x1 + 64x2 + 13x4 (Crew 6013A baseline, reproduced).

## Candidate invariant: Galois-closed, multiplicity-weighted,
## shell-uniform chord spectrum

For unordered position pairs i<j let d2=|p_i-p_j|^2 in Q(phi),
W = sum over pairs at that d2 of m_i*m_j (fiber multiplicities).

1. **76 exact squared-chord values** (the known 76 difference shells),
   9,316 unweighted pairs, 28,538 multiplicity-weighted pairs.
   Full table: `chord_spectrum.csv`.
2. **Galois closure with counts preserved (exact):** for every one of the
   76 values, its conjugate under phi -> 1-phi is also a squared chord in
   the spectrum, with *identical* unweighted pair count and identical
   weighted count W. The spectrum is a Galois-invariant multiset, not
   just a Galois-closed set.
3. **Trace collapse:** d2 + conjugate(d2) takes only 10 rational values
   {1, 3/2, 2, 3, 7/2, 4, 5, 11/2, 6, 8}, with weighted counts
   {1440, 5504, 3600, 4480, 6912, 2796, 1248, 608, 1920, 30}.
   Norm d2*conjugate(d2) takes 29 rational values. (Per coordinate pair,
   (x+phi y)^2/(2+phi) + conjugate = x^2+y^2 exactly, which explains
   trace rationality; the 10-value collapse and count table are the
   computed content.)
4. **Shell-uniform chord incidence (exact, all 76 d2):** for each d2 and
   each source shell s, every position in s has the same number of
   neighbours in each target shell t. The 137 positions therefore carry
   an exact shell/chord incidence tensor (`shell_chord_incidence.json`),
   an association-scheme-style regularity across all 12 shells and all
   76 chord relations. Mechanism identified: the position set is
   invariant under all 48 signed coordinate permutations (octahedral
   group), shells are its orbits, which also forces per-shell centroid
   zero and covariance exactly isotropic (verified shell by shell).
5. **Weighted chord moments are rational; low ones are integers:**
   M_k = sum m_i m_j (d2)^k:
   M1=43,200; M2=97,200; M3=277,200; M4=4,637,736/5;
   M5=3,491,532; M6=28,824,741/2.
   Rationality follows from (2). Mean d2 = 21600/14269 = 1.51377...;
   mean(d4)/mean(d2)^2 = 14269/9600 = 1.48635...
   Unweighted moments are also rational (M1=15,618) but not integers
   beyond M1, so multiplicity weighting is doing real work.
   Note: weighted moments equal root-pair sums (same-fiber chords are
   zero), and E8 roots forming a spherical 7-design is known math that
   plausibly underlies low-k simplicity; M4/M6 denominators show where
   integrality breaks. This leg alone is not claimed novel.
6. **Fiber classification (exact):** every doublet fiber (64) consists of
   two roots at 8D inner product exactly +1. Quartet fibers split into
   exactly two types: 12 quartets with within-fiber inner products
   {0,0,1,1,1,1}, and the origin quartet with {-2,-2,0,0,0,0}
   (two antipodal pairs, mutually orthogonal).
7. **Extremal chords:** smallest nonzero chord d2=18/5-(11/5)phi,
   distance 0.200811, forms 6 disjoint edges — a perfect matching
   between shell 2 (6 positions, mult 1) and shell 3 (6 positions,
   mult 4). Largest chord distance 2.752764, 3 pairs (antipodal
   diameter pairs of the outer shell). Chord at distance 1/phi
   (d2=2-phi): 168 pairs, W=672, shell degrees
   [0,6,4,8,4,2,4,2,1,0,0,0], triangle-free.
8. **Dropped-pair invariance:** choosing any of the 4 coordinate pairs
   to drop gives identical position count, multiplicity census, and
   exact weighted/unweighted chord spectrum (coordinate-permutation
   symmetry of E8; recorded as invariance, not novelty).

## Controls
- Shuffled multiplicities (seed 6014): M1 becomes
  235509/5+(2292/5)phi, irrational — the integer/rational moments and
  Galois count preservation are properties of the true fiber
  multiplicities, not of the position set alone.
- Weight-1 (non-phi) projection control: collapses to 33 positions with
  multiplicities {1:6, 2:8, 8:12, 16:6, 26:1} — the 137/76 structure
  is phi-specific.
- Cross-shell first-moment centroid identity holds with zero deviation
  (generic consequence of vanishing centroids; labelled generic).

## Prior-art check (searched 2026-12-26)
Known / already claimed, not re-claimed here: 240->137, shells,
multiplicities, phi ladders (Crew 6013A); 18,632 difference vectors in
76 shells with phi-chains and FCC-signature shells (Cory Brent,
E8 -> A5 -> 3+5 shelling, Zenodo July 2026:
https://zenodo.org/records/21329337); E8/H4 Elser-Sloane and E8/H3
cut-and-project geometry; Coxeter-plane rings; Gosset chord census;
E8 roots as spherical 7-design.
Searches for the specific package — multiplicity-weighted chord
spectrum, Galois-conjugate chord spectrum with preserved counts,
fiber inner-product types, 43,200 moment — found no exact match in the
searched sources. Absence in searched sources is not proof of first:
cut-and-project Galois exchange of physical/internal space is standard,
so a literature equivalent may exist under other names. Wording must
stay "candidate novel invariant, no exact prior match found", never
"never done before" as established fact.

## Honest boundaries
- Exact geometry of a stated projection; no physics claim, no alpha
  derivation (137 remains a position count), no ledger entry proposed
  by this crew.
- Several legs have identified generic mechanisms (octahedral orbits,
  spherical design, coordinate permutations); the candidate novelty is
  the combined exact package — Galois-closed weighted spectrum +
  shell-uniform incidence tensor + fiber types — for this projection.
- Upgrade path: prove Galois count preservation from the root/fiber
  structure (not just census), search association-scheme literature for
  the incidence tensor under standard names, independent rerun.

## Files
- `PREREG.md` — frozen candidate family + novelty bar
- `crew6014a.py` — exact script, ALL EXACT CHECKS PASS, rerun identical
- `chord_spectrum.csv` — 76 exact d2 values, counts, W, conjugate, trace, norm
- `shell_chord_incidence.json` — incidence[d2][source shell][target shell]
- `summary.json`, `run.log`, `run2.log`
