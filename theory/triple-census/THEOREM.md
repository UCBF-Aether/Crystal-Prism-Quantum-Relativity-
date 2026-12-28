# THEOREM — Mission 004: E8 triple-intersection census (Crew 6069)

Let A be the 960 A8 subsystems of E8, D the 135 D8 subsystems, and E the
1,120 E6 centralizers. For (a,d,e) in A x D x E (145,152,000 triples) let
T = a ∩ d ∩ e as root sets. Family completeness is imported as named
lemmas (A8: Crew 6065 chain identity; D8: Crew 6064; E6: Paper 11 /
Crew 6023); everything below is computed exactly in the certificate.

**Equivalence licence.** W(E8) acts transitively on A (orbit construction)
and preserves D and E (checked for all eight simple reflections). Hence
the census over triples with a fixed A-member is identical for every
A-member, and global counts are 960 times the fixed-block counts obtained
by direct intersection of all 135 x 1,120 = 151,200 (d,e) pairs. Every
triple is accounted for exactly once.

**Theorem 1 (census).** T is always one of exactly ten root systems,
typed by connected components of every distinct fixed-block set (never by
size alone), each reflection-closed:

| Type | Roots | Rank | Global triples | Global distinct sets | Triples/set |
|---|---:|---:|---:|---:|---:|
| A5 | 30 | 5 | 241,920 | 40,320 | 6 |
| A4+A1 | 22 | 5 | 2,177,280 | 241,920 | 9 |
| A4 | 20 | 4 | 2,419,200 | 24,192 | 100 |
| A2+A2+A1 | 14 | 5 | 7,257,600 | 403,200 | 18 |
| A3+A1 | 14 | 4 | 19,353,600 | 151,200 | 128 |
| A2+A2 | 12 | 4 | 4,838,400 | 67,200 | 72 |
| A3 | 12 | 3 | 7,257,600 | 7,560 | 960 |
| A2+A1+A1 | 10 | 4 | 36,288,000 | 302,400 | 120 |
| A2+A1 | 8 | 3 | 43,545,600 | 40,320 | 1,080 |
| A1+A1+A1 | 6 | 3 | 21,772,800 | 37,800 | 576 |

Counts sum to 145,152,000. Size does not determine type: 14 roots split
A2+A2+A1 / A3+A1 and 12 roots split A2+A2 / A3.

**Theorem 2 (global distinct sets).** For each type, the distinct triple
sets form a single W(E8) orbit (orbit BFS from a representative contains
every distinct fixed-block set of that type), with sizes as tabulated;
each distinct set arises from a constant number of triples.

**Theorem 3 (pairwise signatures do not determine triple type).** The
pairwise signature (|a∩d|, |a∩e|, |d∩e|) takes 11 values; 6 of them are
ambiguous, admitting 2-4 different triple types (full joint table in the
certificate). Explicit counterexample witnesses are in the certificate:
e.g. signature (32,18,32) occurs with T = A1+A1+A1 and with
T = A2+A2+A1. The maximal type A5 occurs only for signature (56,30,32).

**Theorem 4 (cycle incidence operators).** Let B_AD, B_DE, B_EA be the
deep-relation incidence operators of Missions 001-003 (A7, D5, A5
relations). The cycle compositions C_A = B_AD B_DE B_EA (and cyclically
C_D, C_E) are constant on within-family relations (verified exhaustively
for all pairs), with coefficients, in relation order,
A8 (72,36,24,18): (504,252,168,126);
D8 (112,56,48): (3584,1232,896);
E6 (72,40,24,20,12): (432,208,96,124,180).
Using the imported within-family eigenmatrices, each cycle operator has
eigenvalues 145,152 (multiplicity 1), 4,032 (multiplicity 84), and 0
otherwise; rank 85 and nullities 875 / 50 / 1,035 respectively. Each family permutation module contains a common irreducible constituent of dimension 84 (label to be supplied) plus the trivial constituent; commonality is proved by the nonzero equivariant bridge operators, not by dimension lists.
The isomorphic trivial and 84-dimensional constituents persist through the
full cycle (rank 85); pairwise bridge ranks are 85 (A8-D8), 785 (A8-E6),
85 (D8-E6) by the named Mission 001-003 lemmas. Bridge ranks are at most 85/85/785 once constituents are identified by label; the computed operators attain the bounds.

Scope: classical subsystem theory credited; novelty of the explicit
tables conditional (absence from searched sources is not proof of
firstness); no physics claim; ledger untouched (parent grades).
