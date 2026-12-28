# Mission 018 preregistration (written before search, 2026-12-28)
Question: is J*=(labels,Hist,Step2,Triple,Detector where defined) complete
(separates all nonconjugate ordered subsystem configurations), and if not,
where exactly does it first fail? Or prove completeness in scoped domains.

Arms/caps:
A. Partition families A-model (and D-model check): exhaustive small tables
   k=3 entries<=4; k=4 binary and entries<=2 sampled/exhaustive subsets;
   k=5 random + sparse-Fourier sign-flip constructions; margins fixed,
   no margin=N/2 (else flip ambiguity), x!=y, nonconjugate iff x!=y.
   Hash (margins,Hist) first, then Step2/Triple on candidates.
B. Sparse Fourier: sign-flip subsets of Fourier coefficients preserving
   margins/nonnegativity/integrality; classify when Hist/Step2/Triple agree.
C. Root systems: sample/enumerate configurations in larger A/D/E systems
   k=3..5 using M015 engine where feasible; cap states per config,
   preserve every J* collision with masks; nonconjugacy certified by an
   invariant outside J* or orbit enumeration.
D. Theory: Hist determines pattern table up to flips? Detector limits
   (no split family / detector collisions); coherent/WL separability
   boundary; minimal layer tradeoffs.
Verdict rules: one certified nonconjugate J*-equal pair falsifies general
completeness. No collision in searched domains = scoped certificate only,
never universality. Prior art classical, novelty conditional, no physics
claim. Ledger stays 84. Atlas 1.0 frozen DOI 10.5281/zenodo.25718183.
