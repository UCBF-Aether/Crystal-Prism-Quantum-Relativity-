# Staircase Overlay Chord Theorem (Crew 6037)

**Scope.** A finite exact theorem about the E_n staircase overlaid in
one ambient E8 root system: entry layers, the full entry-layer chord
census, and the intersection classification of all E7 and E6
translates. Certificate + independent verifier + adversarial suite
included. No physics claim. Known staircase/subsystem mathematics is
credited; novelty of the assembled census package is conditional
(absence in searched sources is not proof of first).

## Setting

240 E8 roots, x2 integer coordinates (norm^2 = 8; original inner
product = scaled/4, so root inner products are 2, 1, 0, -1, -2).
Bourbaki simple roots alpha_1..alpha_8 (Gram: edges
1-3-4-5-6-7-8 and 2-4). Canonical nested chain by Dynkin node
deletion:

E8{1..8} > E7{1..7} > E6{1..6} > E5=D5{1..5} > E4=A4{1,3,4,5}
> E3=A2xA1{1,3,5} > E2 span{1,5} > E1 span{1} > E0{}.

E1/E2 are the CPQR-convention abelian steps E1/E2 (not Seiberg
E1/E2), U1 / U1xU1 with zero
algebra roots; their spans contain +-alpha_1 (and +-alpha_5), so
span-root counts (2, 4) are never conflated with algebra root
counts (0, 0). S_n = E8 roots in the span of step n's nodes;
entry layer of a root = smallest n with the root in S_n.

## Theorem

**T1 (overlay census).** Span-root counts E0..E8:
0, 2, 4, 8, 20, 40, 72, 126, 240. Algebra root counts:
0, 0, 0, 8, 20, 40, 72, 126, 240. Orthogonal-complement root
counts 240, 126, 60, 30, 20, 12, 6, 2, 0 with types
E8, E7, D6, A5, A4, A3, A2, A1, 0 (rank, count, connectedness
verified; the complements walk their own staircase). Mixed roots
(neither in step nor orthogonal to it), E1..E8:
112, 176, 202, 200, 188, 162, 112, 0. Entry layers E1..E8:
**2, 2, 4, 12, 20, 32, 54, 114** (sum 240; algebra entry
increments E3..E8: 8, 12, 20, 32, 54, 114). Nested intersections
are the smaller set; union = 240; common intersection E3..E8 = 8.
|S_i cap (S_j)^perp| matrix is in the certificate (last row
240, 126, 60, 30, 20, 12, 6, 2, 0). Root multiplicity across
algebra steps E3..E8: {6 steps: 8 roots, 5: 12, 4: 20, 3: 32,
2: 54, 1: 114}. Chords with overlay multiplicity:
sum C(r,2) over E3..E8 = **40,109** (spans E1..E8: 40,116),
vs 28,680 distinct E8 chords.

**T2 (entry mechanism).** Entry layer is exactly determined by
simple-root coefficient support: writing a root in the simple
basis (coefficients integral, all of one sign), the root lies in
S_n iff its support is contained in step n's node set, so entry
layer = smallest n whose node set contains the support. Verified
for all 240 roots by two routes (Gram reconstruction in the
generator; coordinate linear solve in the verifier). The antipodal
map preserves entry layer (support is sign-invariant).

**T3 (chord census).** All 28,680 unordered root pairs, classified
by entry-layer pair and inner product, full 36-cell table in the
certificate. Every cell is +1/-1 symmetric (antipodal map, T2).
Highlights: within-layer E8: 6,441 = 1,680(+1)/3,024(0)/1,680(-1)/
57(-2); E7 layer 1,431 = 432/540/432/27; E6 layer 496 =
160/160/160/16; E5 layer 190 = 60/60/60/10. Cross-layer e.g.
E7-E8: 6,156 = 1,296/3,564/1,296. Chords by smallest algebra step
containing both endpoints (= max of entry layers, floored at 3, by
nesting): **E3:28, E4:162, E5:590, E6:1,776, E7:5,319,
E8:20,805**. Antipodal pairs by entry layer E1..E8:
1, 1, 2, 6, 10, 16, 27, 57 (sum 120).

**T4 (E7 translates).** Orthogonal complement of a root line gives
exactly **120** distinct 126-root E7 sets. Pairwise intersections
take only two values, determined by the defining roots' inner
product: |dot| = 0 (A1xA1 span) -> 60 roots, type D6, 3,780 pairs;
|dot| = 1 (A2 span) -> 72 roots, type E6, 3,360 pairs. Component
partition and rank verified.

**T5 (E6 translates).** Orthogonal complement of an A2 subsystem
gives exactly **1,120** distinct 72-root E6 sets (= 1,120 A2
subsystems). Over all 626,640 pairs, intersections take only four
values: 40 (D5) x45,360; 24 (D4) x151,200; 20 (A4) x362,880;
12 (A2xA2, components 6+6) x67,200. Component partition verified
for every pair in the generator; rank on representatives.

**T6 (A2 relative-position mechanism).** Two A2 subsystems in E8
have exactly **four** relative positions, and the position
determines the E6-translate intersection. Key: (shared roots,
span dimension, cross-dot census over the 6x6 root pairs for
dot 2,1,0,-1,-2):

| shared | dim | cross census | generated subsystem | E6 cap E6' | pairs |
|---:|---:|---|---|---|---:|
| 2 | 3 | (2,12,8,12,2) | 12 roots, A3 | 40, D5 | 45,360 |
| 0 | 4 | (0,8,20,8,0) | 20 roots, A4 | 20, A4 | 362,880 |
| 0 | 4 | (0,12,12,12,0) | 24 roots, D4 | 24, D4 | 151,200 |
| 0 | 4 | (0,0,36,0,0) | 12 roots, A2xA2 | 12, A2xA2 | 67,200 |

Generated-subsystem root counts are certified on a representative
of each key (type by count/rank/components on the representative).
In the three 4-dimensional cases the generated subsystem and its
orthogonal complement have the same type (A4/A4, D4/D4,
A2xA2/A2xA2); the shared-root case is A3 with complement D5.

**T7 (canonical step vs translates).** Intersection-size
distributions for E3..E8 against all 120 E7 and 1,120 E6
translates are in the certificate. E.g. canonical E6 vs E6
translates {12:120, 20:648, 24:270, 40:81, 72:1} (it equals
exactly one translate and sits in a D5 intersection with 81);
canonical E6 inside only 3 of 120 E7 translates
({30:36, 40:81, 72:3}); canonical E7 vs E7 translates
{60:63, 72:56, 126:1}.

## Proof / verification standard

Finite exact census with explicit witnesses: certificate.json
(81,935 bytes, sha256 in manifest.sha256) carries the simple
roots, every step's span/orthogonal root sets, entry layer of
every root, the full chord cell table, E7 defining-root
representatives, all 1,120 A2 witness pairs, both translate pair
tables, the relative-position table, and canonical-vs-translate
distributions. Regeneration is byte-identical.
verify_independent.py shares no code with the generator: roots
re-derived from the E8 lattice definition by bounded enumeration,
entry via coefficient support (coordinate solve), intersections
via integer bitmasks, span dimension via integer Schur
determinant — 20/20 PASS. test_adversarial.py: 13/13 (positive
control + 12 corruptions rejected mathematically).

## Prior art / honest scope

The E_n staircase is already mapped in del Pezzo, M-theory, and
GUT contexts; node deletion is classical. E7/E6 as simple-root
subsystems is textbook; 120 A1 / 1,120 A2 (hence E6) subsystem
counts are published (Shi 1993; Douglass-Pfeiffer-Roehrle 2013,
Table 5). Maximal-rank and maximal subsystem classification is
classical (Borel-de Siebenthal; Dynkin; Lawther-Liebeck-Seitz;
Liebeck-Seitz), as is Weyl-group conjugacy theory (Carter).
Minuscule dimensions 10/16/27/56 behind the entry increments are
known. E1/E2 here are CPQR-convention abelian steps E1/E2 (not
Seiberg E1/E2).
Crew 6014B first computed this overlay census in the CPQR record;
Crew 6037 brings it to theorem standard and adds the T2 support
mechanism and the T6 four-position classification. No exact
matching entry-layer chord table or relative-position table was
found in the sources searched by Crew 6014B; absence is not proof
of novelty. Mathematics only; no physical claim. No coupling
between steps derived; ledger untouched by this crew (parent grades).

## References (classical sources credited above)

- A. Borel and J. de Siebenthal, *Les sous-groupes fermés de rang
  maximum des groupes de Lie clos*, Comment. Math. Helv. 23 (1949),
  200–221.
- Dynkin (1952), classification of regular and maximal semisimple
  subalgebras.
- R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio
  Math. 25 (1972), 1–59.
- J. M. Douglass, G. Pfeiffer and G. Röhrle, *On reflection
  subgroups of finite Coxeter groups*, Communications in Algebra 41
  (2013), no. 7, 2574–2592. DOI 10.1080/00927872.2012.661005;
  arXiv:1101.5893. Table 5.
- R. Lawther, M. W. Liebeck and G. M. Seitz, *Fixed point spaces in
  actions of exceptional algebraic groups*, Pacific J. Math. 205(2)
  (2002).
- M. W. Liebeck and G. M. Seitz, *The maximal subgroups of positive
  dimension in exceptional algebraic groups*, Mem. Amer. Math. Soc.
  169, no. 802 (2004).
