# Theorem — Fiber classification, shell incidence, and the association-scheme verdict

**Crew 6031. Exact finite theorem with proof certificate and independent
verifier. Novelty conditional; no physics claim; ledger untouched.**

## Definitions
E8 roots at norm^2=2 (112 D8 roots ±e_i±e_j; 128 spinor roots
(±1/2)^8, even minus count), stored x2 as integers.
Coordinate-pair golden-ratio projection P (octahedral symmetry),
distinct from the classical E8 to H4 icosahedral projection of
Elser-Sloane and Moody-Patera: P(x)_k=(x_k+phi x_{k+4})/sqrt(2+phi),
k=0,1,2; dropped pair (3,7).
A position is a distinct P-value; its fiber is the set of roots above it;
d2(p,q)=|p-q|^2 in Q(phi). Shells are radius^2 level sets, ordered by radius.

## Statement
1. **Census.** 240 roots -> 137 positions, fibers 60x1+64x2+13x4,
   12 shells (origin + 11), multiplicity constant on each shell:
   (positions x mult) 1x4, 8x2, 6x1, 6x4, 24x2, 12x1, 6x4, 24x2,
   24x1, 8x2, 12x1, 6x1.
2. **Fiber classification (complete).** Exactly three fiber kinds occur:
   - 60 singletons, each a single D8 root, dropped pair (0,0)
     (shells 2,5,8,10,11);
   - 64 doublets, each two spinor roots with antipodal dropped pairs
     (+-1,+-1) (x2 scale), within-fiber inner product exactly +1
     (shells 1,4,7,9; dropped sign pattern splits 32/32);
   - 13 quartets, each four D8 roots: 12 with dropped pairs the axis
     cross {(+-2,0),(0,+-2)} and inner products {0,0,1,1,1,1}
     (shells 3,6), and the origin quartet with dropped pairs
     {(+-2,+-2)} and inner products {-2,-2,0,0,0,0}.
   No mixed D8/spinor fiber exists.
3. **Octahedral mechanism.** The 48 signed coordinate permutations act
   on positions and lift to roots (permute retained pairs whole, flip
   both signs in a pair, fix dropped pair). Orbits are exactly the
   12 shells; stabilizers 48/6/8/8/2/4/8/2/2/6/4/8.
4. **Shell incidence tensor.** For each of the 76 nonzero d2 values
   (77 with diagonal) and shells s,t, the neighbour count A[d2][s][t]
   per position is constant across positions in shell s; reciprocity
   N_s A[d2][s][t]=N_t A[d2][t][s]; row sums 136 (+1 diagonal);
   reconstruction 9,316 unweighted / 28,538 multiplicity-weighted pairs.
5. **Association-scheme verdict: NO.** The 77 d2 relations do not form
   an association scheme: 70 of 77 relations have nonconstant
   intersection numbers. Nontrivial counterexample: c=d2=18/5-(11/5)phi,
   a=14/5-(8/5)phi, b=2-phi; c-related pairs (5,126) and (10,131)
   (certificate indexing) have intersection counts 0 and 4.
6. **Correct structure.** The 587 ordered pair orbitals of the
   octahedral action form a coherent configuration: intersection
   numbers constant for every orbital relation (verified exhaustively,
   all 18,769 ordered pairs). Orbital sizes {1:1, 6:40, 8:12, 12:12,
   24:282, 48:240}; 12 diagonal orbitals = shells; 61 self-transpose.
   Orbitals refine the 554 (shell-pair, d2) classes: 523 classes are
   single orbitals, 29 split into 2, 2 split into 3 — so (shell pair,
   d2) is strictly coarser than the orbital structure, and d2 alone
   (77 relations) far coarser still.

## Proof
(2) Roots in one fiber agree on retained pairs, so differ only in the
dropped pair. Spinor root: retained entries all +-1 (x2), dropped
(+-1,+-1); even-parity fixes the dropped sign product, leaving exactly
the antipodal pair — a doublet, inner product (6-2)/4=1. D8 root:
two entries +-2. Both retained: dropped (0,0), unique — singleton.
One retained, one dropped: dropped ranges over the 4 axis values —
quartet, inner products from retained dot 4 plus dropped dot
{4,0,-4} over distinct pairs giving {0,0,1,1,1,1}. None retained:
origin position, dropped (+-2,+-2) — origin quartet. These exhaust
240 roots; shell assignment of each kind is the finite census.
(3) Signed pair permutations preserve both root kinds (sign flips in
pairs preserve spinor parity) and intertwine with P; orbit = shell is
the finite check, stabilizers by orbit-stabilizer.
(4) Forced by (3): a signed permutation carrying one source position
to another is an isometry preserving shells and d2.
(5) Explicit counterexample, recomputed by verifier; 70/77 count is
exhaustive finite check.
(6) Orbitals of a group action always form a coherent configuration
(standard, credited); the content here is the exact census 587,
sizes, transpose count, and the 554-class refinement split, all
certified and independently recomputed, intersection constancy also
verified directly pair by pair.

## Certificate / verifier / adversarial
certificate.json (~186 KB, manifest.sha256): roots, positions, fibers,
shells, fiber table, 48 group perms, 77 d2 values, incidence tensor,
AS counterexample(s), 587-orbital relation matrix + table.
Regeneration byte-identical. verify_independent.py shares no code:
roots re-derived from the E8 lattice definition (equal parity,
sum divisible by 4, norm^2=8, bounded enumeration), arithmetic in
Q(sqrt5) vs generator Q(phi); every table recomputed, intersection
constancy checked for all orbital and d2 relations. ALL CHECKS PASS
(~4 s). test_adversarial.py 12/12: positive control + 11 corruptions
(dropped fiber root, altered multiplicity/shell/fiber-count/incidence/
root/group-perm/orbital-size, fake association scheme, altered
counterexample, merged orbitals) rejected mathematically.

## Prior art and honest scope
Known/credited: E8/H4 cut-and-project geometry (Elser-Sloane 1987,
Moody-Patera, Dechant 2016); octahedral orbit incidence and the
non-association-scheme counterexample (Crews 6014A/6015B); Galois
spectrum (Crew 6029); orbitals form coherent configurations
(standard algebraic combinatorics). New packaging here: complete
fiber-kind proof by dropped-pair case analysis, exact 587-orbital
census with refinement split vs (shell-pair,d2), 70/77 nonconstancy
count, certificate+independent verifier+adversarial suite.
Absence of an exact prior match in searched sources is not proof of
first: novelty conditional. No physics claim; 137 is a position
count, not an alpha derivation. Ledger untouched; parent grades.

## Reproduce
    python3 generate_certificate.py
    python3 verify_independent.py
    python3 test_adversarial.py
Python 3.10+ stdlib only; floats only order shells/d2 for display.
