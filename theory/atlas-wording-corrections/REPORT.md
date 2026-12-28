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
  W04 already-clean; W06 closed by explicit certificate regeneration, below).
- [x] PDF regeneration: all 12 affected publications rebuilt from corrected
  sources; every page stamp verified by text extraction; page 1 of each
  visually checked (montage). Paper 11 now 10 pages (references added).
- [x] Regression verification: original independent verifiers + adversarial
  suites rerun for every affected package (VERIFICATION_LOG.md).
- [x] Numerical comparison: all counts, orbit assignments, spectra unchanged;
  16 certificate files byte-identical; crew6063 and e8-e6 certificates regenerated for W06 source wording only, every mathematical field identical (RELEASE_MANIFEST.json).
- [x] Independent verification: standalone verifiers run against regenerated certificates; validator greps retired phrases (validate.py).
- [x] GitHub publication: corrected sources, verification log, release notes
  pushed to corresponding theory/* trees plus theory/atlas-wording-corrections.
  PDFs not pushed: snapshot route accepts UTF-8 only; rebuild scripts and PDF
  SHA-256 hashes pushed/recorded instead. That limit is stated plainly.
- [x] Academia replacement: ACADEMIA_REPLACEMENTS.md manifest for parent to
  replace existing records, never duplicates. 12 papers; audit 185039343
  unaffected.

## Open items (plainly)
1. W06 certificate text: CLOSED 2026-12-28 on Cory's explicit order
   "Regenerate the certificate to fix the Totaro wording inside it."
   Generator source text was corrected first in crew6063 and
   e8-e6-association-scheme, then both certificates were regenerated
   (never hand-edited). Crew6063 certificate sha256 7d5bdab4ee31771d61b8e30e7ad483d44647938f43fb26d6bb5800790a0fc5a9 ->
   e6e57892cd78fa93b0cf39cfb0556feca3a1feae80a97921157aab8ca6b68898 (54,180 -> 54,286 bytes); e8-e6 certificate sha256
   836a39976871138e6b2b32a4ca86197e140f7c2647d8b44c4a245f88c9c1d0a7 -> 9aa4d84ca4cdfcc7ae946d63e9fc797e3f4ed1b578658553bf15766531865057 (57,131 -> 57,250 bytes).
   Parsed field diff: only `source` (crew6063) and `source_credit`
   (e8-e6) changed; every count, table, matrix, orbit, signature, and
   numerical field is identical. Second regeneration byte-identical
   for both. Independent verifiers fresh: crew6063 22/22, e8-e6 28/28;
   adversarial fresh: crew6063 15/15, e8-e6 31/31. E8-E6 PAPER.md
   certificate byte count updated and PAPER.pdf rebuilt (6 pages,
   stamps verified, page 1 visually checked, sha256 62835efd1094d307166f0938a56cadaaa411c69cc702cfec0fb9206a3ba3540f);
   parent must replace Academia 185015357 again with this PDF.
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

## Release freeze
Once this certificate regeneration and the parent's Academia replacements finish, this corrected Atlas release is frozen. No more cosmetic tinkering and no changing successful mathematics for presentation. Successful internal verification is computational reproducibility, not independent mathematical acceptance by outside specialists, which remains open. Mission 007 is a separate Track B theorem deliverable and is not started by this freeze.
