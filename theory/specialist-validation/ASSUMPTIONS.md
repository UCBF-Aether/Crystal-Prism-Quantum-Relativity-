# Assumptions ledger — every imported ingredient, named (Crew 6073)

Rule: if a specialist must trust it rather than rerun it, it is listed
here with its discharge route. Anything not listed is recomputed from
the lattice definition of the E8 roots in exact integer arithmetic.

A1. Family completeness (H1). Every A8/D8 subsystem and every
    E6-centralizer-of-A2 is W(E8)-conjugate to the seed used.
    Status: D8 and A8 completeness are proved inside this programme
    by ordered-chain counting (Crews 6064/6065, no imported lemma:
    135 x 10,321,920 and 960 x 725,760 chain identities). E6
    centralizers: 1,120 A2 subsystems each giving a distinct E6,
    count matching Douglass-Pfeiffer-Roehrle Table 5 (classical).
    Discharge: cite DPR 2013 for E6; rerun Crews 6064/6065 verifiers
    for D8/A8. Risk if wrong: families could be proper subsets and
    orbit counts would describe the subsets, not all subsystems.
A2. |W(E8)| = 696,729,600 and root-reflection action. Classical;
    also implied by A1 chain counts. Discharge: any Lie text.
A3. Component-size -> Dynkin type reading. Simply-laced components
    occurring here have root counts 2,6,12,20,30 for A1..A5, and no
    other simply-laced type shares those counts at these ranks
    (D4=24, D5=40 do not occur as triple components; verified by
    component census in Mission 004). Discharge: inspect Mission 004
    component table; the audit classifies by graph components only.
A4. Eigenmatrices for flattening spectra (H4). Imported from
    Missions 001-003/005 packages, each with its own certificate and
    independent verifier. Only statement 6 of the theorem uses A4;
    statements 1-5 do not. Discharge: rerun those verifiers, or
    recompute Gram ranks directly (matrices are relation-constant,
    coefficients in the Crew 6071 certificate).
A5. Computational trust base. Python 3 stdlib exact integers; no
    floating point in any classification; union-find/BFS orbit
    enumeration is exhaustive over the stated blocks (151,200 and
    1,075,200), not sampled. Two implementations share no code:
    Crew 6071 (fixed-D8 block) and Crew 6072 (fixed-A8 block, roots
    and families rebuilt from seeds). Residual risk: a shared
    conceptual error (e.g. wrong seed family) — mitigated by A1
    counts 960/135/1,120 matching classical values and by seed
    reflection-closure checks. Discharge: SCRUTINY.md paths.
A6. Novelty. Conditional only. Classical subsystem/orbital theory is
    credited; a prior public statement of the E6 five-orbital
    structure exists (TFPT atlas, 2026-10-24) blocking priority
    claims there; no exhaustive literature search certifies the
    22-orbit table as new. The claim offered to specialists is
    correctness and reproducibility, not priority.
A7. No physics. Nothing here derives or evidences Crystal Prism
    dynamics, constants, or cosmology. The Atlas is mathematics.
