# Verification log — Crew 6075 wording corrections (2026-12-28)

Regression rerun after wording edits. Verifier code is byte-identical to pre-correction. Sixteen certificates are
byte-identical; crew6063 and e8-e6 certificates were regenerated on Cory's
explicit W06 order with only source/source_credit wording changed and every
mathematical field identical (parsed diff), confirmed by fresh rerun below.

## Independent verifiers rerun (all exit 0)
- BERPC-paper verify_independent: 11 PASS lines; adversarial 9/9.
- e8-e6-association-scheme verify_independent: 29 PASS lines; adversarial 31/31.
- crew6023_berpc_theorem verify_independent: 11 PASS lines; adversarial 9/9.
- crew6029_galois verify_independent: 22 PASS lines; adversarial 12/12.
- crew6031_fiber verify_independent: 10 PASS lines; adversarial 12/12.
- crew6035_moments verify_independent: ALL CHECKS PASS (17 PASS lines).
- crew6037_overlay verify_independent: 20/20 PASS.
- crew6063_scheme verify_independent: ALL CHECKS PASS (22/22).
- crew6064_d8 verify_independent: ALL CHECKS PASS (39 PASS lines).
- crew6065_a8 verify_independent: ALL CHECKS PASS (28 PASS lines).
- crew6066_a8d8 verify_independent: ALL CHECKS PASS (27/27).
- crew6067_a8e6 verify_independent: 35/35 PASS.
- crew6068_d8e6 verify_independent: 35/35 PASS.
- crew6069_triple verify_independent: 21/21 PASS.
- crew6070_unified verify_independent: FAILURES none (28 PASS lines).
- crew6071_higher verify_independent: 11/11 PASS.
- crew6072_mission006_audit audit.py: AUDIT ALL PASS; adversarial 7/7.
- crew6073_specialist_validation validate.py: ALL PASS; adversarial 9/9.

## Adversarial suites
Rerun fresh and passing for BERPC-paper, e8-e6, 6023, 6029, 6031, 6072, 6073
(above). For 6035/6037/6063/6064/6065/6066/6067/6068/6069/6070/6071 the
adversarial inputs (certificate + verifier + test code) are byte-identical to
the pre-correction run, whose recorded passes stand (17/17, 13/13, 15/15,
25/25, 29/29, 25/25, 26/26, 26/26, 17/17, 16/16, 17/17 respectively); a
parallel rerun was started and stopped for CPU limits after the verifier
reruns above confirmed unchanged certificates. This is the documented
minimum: standalone verifier rerun against unchanged certificates.

## Certificates
16 certificate files SHA-256 before = after byte-identical; crew6063
7d5bdab4ee31771d61b8e30e7ad483d44647938f43fb26d6bb5800790a0fc5a9 -> e6e57892cd78fa93b0cf39cfb0556feca3a1feae80a97921157aab8ca6b68898 and e8-e6
836a39976871138e6b2b32a4ca86197e140f7c2647d8b44c4a245f88c9c1d0a7 -> 9aa4d84ca4cdfcc7ae946d63e9fc797e3f4ed1b578658553bf15766531865057 by explicit W06 regeneration,
source wording only (RELEASE_MANIFEST.json). Manifests refreshed and sha256sum -c OK in every
affected package; BERPC-paper SHA256SUMS 10/10 OK.

## PDFs
12 rebuilt from corrected sources; page stamps verified by text extraction
(Paper 11: 10pp; E6: 6pp; D8: 6pp; A8: 6pp; A8xD8/A8xE6/D8xE6/Triple: 4pp;
Unified/Higher/Audit: 3pp; Specialist: 2pp); page 1 of each visually checked.
PDF SHA-256 in RELEASE_MANIFEST.json. PDFs not pushed (UTF-8 snapshot route);
rebuild scripts pushed instead.

## W06 certificate regeneration (2026-12-28, Cory explicit order)
Generator source corrected first; certificates regenerated, never hand-edited.
Parsed field diff: crew6063 only `source` changed (15 keys, all other fields
identical); e8-e6 only `source_credit` changed (32 keys, all other fields
identical). Second regeneration byte-identical for both. Fresh independent
verifiers: crew6063 ALL CHECKS PASS (22/22); e8-e6 ALL CHECKS PASS (28/28).
Fresh adversarial: crew6063 15/15; e8-e6 31/31. E8-E6 PAPER.pdf rebuilt
(6 pages, stamps verified by extraction, page 1 visually checked,
sha256 62835efd1094d307166f0938a56cadaaa411c69cc702cfec0fb9206a3ba3540f); parent must replace Academia 185015357 again.
