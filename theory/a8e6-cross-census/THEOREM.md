# Theorem — A8 × E6 cross-incidence census in E8 (Mission 002, Crew 6067)

Let A be the set of 960 A8 subsystems of the E8 root system and E
the set of 1,120 E6 centralizers (roots orthogonal to an A2
subsystem). For (X, Y) in A × E consider the intersection root
system X ∩ Y. Then:

1. **Three types only.** X ∩ Y is always exactly one of
   - **A5**, 30 roots, for 80,640 of the 1,075,200 pairs;
   - **A4 + A1**, 22 roots, for 725,760 pairs;
   - **A2 + A2 + A2**, 18 roots, for 268,800 pairs.
   Types are established by connected-component classification of
   every distinct intersection set — patterns (30), (20, 2),
   (6, 6, 6) — with representative rank (5, 5, 6), reflection
   closure, and pair-dot census; never by cardinality alone.
2. **Regular degrees.** Every A8 meets exactly 84 E6 in A5, 756 in
   A4+A1, and 280 in A2³. Every E6 meets exactly 72 A8 in A5, 648
   in A4+A1, and 240 in A2³.
3. **Distinct intersections.** There are 40,320 distinct A5
   intersection sets (each from exactly 2 pairs), 241,920 distinct
   A4+A1 sets (each from exactly 3 pairs), and 44,800 distinct A2³
   sets (each from exactly 6 pairs).
4. **Schurian.** Each of the three cross relations is a single
   W(E8) orbit on cross pairs, of sizes 80,640 / 725,760 / 268,800.
5. **Incidence operator.** Let B be the 1,120 × 960 A5-incidence
   matrix. Common A5-neighbour counts are constant on within-family
   relations: on the A8 side 84 (diagonal), 21, 8, 3 for pair
   intersections of sizes 36, 24, 18; on the E6 side 72
   (diagonal), 16, 0, 5, 12 for pair intersections of sizes
   40, 24, 20, 12. Hence
   BᵀB = 84I + 21A₃₆ + 8A₂₄ + 3A₁₈ and
   BBᵀ = 72I + 16A₄₀ + 0A₂₄ + 5A₂₀ + 12A₁₂,
   where Aₛ denotes the within-family relation matrix for pair
   intersection size s. Using the within-family eigenmatrices
   (Crew 6065 A8 scheme; E6 centralizer scheme), the Gram
   eigenvalues are 6048¹, 588⁸⁴, 36⁷⁰⁰, with nullity 175 on the
   A8 side and 335 on the E6 side. B has rank 785 and singular
   values 12√42, 14√3, 6.

## Scope and honesty

- Family completeness is imported as named lemmas: the Crew 6065
  chain identity (960 A8) and the Paper 11 / Crew 6023 A2-centralizer
  census (1,120 E6). Both families are rebuilt from scratch here
  and their sizes re-derived; the imported part is that no further
  subsystems of either type exist.
- Within-family eigenmatrices are imported from Crew 6065 and the
  E6 scheme package; everything cross-family is computed here.
- Classical A8/E6 subsystem theory is credited. Novelty of the
  explicit cross table is conditional: no prior table was located,
  and absence is not proof of first.
- No physics claim. Ledger untouched at 84 for Cory to grade.
