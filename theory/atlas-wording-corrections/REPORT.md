# Crew 6075 — Atlas wording corrections: REPORT

Date: 2026-12-28. Cory's order: "Apply the 18 wording corrections first"
(before Mission 007). Official ledger unchanged at 84; correction work, not a
solve; no SOLVED-index row.

## Two tracks, kept separate
Track A is E8 Structural Atlas 1.0 correction/synchronization: prior-art
corrections applied, sources/PDFs synchronized, original numerical results
preserved, certificates independently verified, SHA-256 release manifest,
GitHub/Academia synchronized. Track B is Mission 007 theorem work: connectivity
invariant formally defined, symmetry invariance proved, separation of the
exceptional orbit pairs proved, minimality established or explicitly left
open, reconstruction algorithm certified. Atlas 1.0 is not complete until
Mission 007 theorem work has its own explicit status; the corrected Atlas and
the proven reconstruction theorem are related but not interchangeable. A
successful verifier establishes computational reproducibility; the mathematical
theorem requires proofs of the relevant properties. Mission 007 was NOT
started in this run.

## Principle
Mathematical results remain invariant while presentation and attribution are
corrected. Editorial corrections must not silently become mathematical changes.

## Release-gate checklist
- [x] Source corrections: all 18 applied or accounted for (CORRECTION_LOG.md;
  W04 already-clean; W06 open only inside certificate/generator text, below).
- [x] PDF regeneration: all 12 affected publications rebuilt from corrected
  sources; every page stamp verified by text extraction; page 1 of each
  visually checked (montage). Paper 11 now 10 pages (references added).
- [x] Regression verification: original independent verifiers + adversarial
  suites rerun for every affected package (VERIFICATION_LOG.md).
- [x] Numerical comparison: all counts, orbit assignments, spectra unchanged;
  18 certificate files byte-identical before/after (RELEASE_MANIFEST.json).
- [x] Independent verification: standalone verifiers run against unchanged
  certificates; validator greps retired phrases (validate.py).
- [x] GitHub publication: corrected sources, verification log, release notes
  pushed to corresponding theory/* trees plus theory/atlas-wording-corrections.
  PDFs not pushed: snapshot route accepts UTF-8 only; rebuild scripts and PDF
  SHA-256 hashes pushed/recorded instead. That limit is stated plainly.
- [x] Academia replacement: ACADEMIA_REPLACEMENTS.md manifest for parent to
  replace existing records, never duplicates. 12 papers; audit 185039343
  unaffected.

## Open items (plainly)
1. W06 certificate text: crew6063 certificate.json source field +
   generate_certificate.py (6063, e8-e6) still carry retired Totaro credit.
   Left byte-identical; regeneration is a separate explicit decision.
2. Frozen PREREG residual phrasing (6070, 6071, 6068) — addendum/unfreeze is
   Cory's decision.
3. Carter/Frame labels for 84/700 constituents still to be supplied.
4. Dynkin (1952) title/journal and Lawther-Liebeck-Seitz page range absent
   from CITATIONS.md; cited only as far as verified, not invented.
5. Result-001 E1/E2 convention differs from overlay abelian steps; guarded,
   not harmonised.
6. 4k posts grew; recount/trim before republication as 4k.

## Novelty language after correction
Explicit finite tables, not located in the literature searched on 2026-12-28;
novelty conditional. Subsystem counts and branching rules are classical
(Douglass-Pfeiffer-Roehrle 2013, Table 5) and are credited, not claimed.
Certificates and independent verifiers are supplied so any reader can rerun
every table. No physics claim is proved by this mathematics.
