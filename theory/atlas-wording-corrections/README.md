# Atlas wording corrections (Crew 6075)

Applies the 18 wording/attribution corrections from the Crew 6074 prior-art
audit, on Cory's explicit order, before Mission 007. Track A
(correction/synchronization) only; Mission 007 theorem work (Track B) not
started. Atlas 1.0 is not complete until Mission 007 has its own explicit
status.

- REPORT.md — verdict, release-gate checklist, open items.
- CORRECTION_LOG.md — all 18 items, status, frozen-record exceptions.
- RELEASE_MANIFEST.json / RELEASE_MANIFEST.md — per-file before/after SHA-256,
  correction IDs, verifier hashes, certificate chain of custody (16 byte-identical; 2 W06-regenerated, source wording only), PDF hashes.
- VERIFICATION_LOG.md — verifier/adversarial rerun results.
- ACADEMIA_REPLACEMENTS.md — exact replacement instructions per existing
  Academia record (never duplicates).
- RELEASE_NOTES.md — public release notes.
- validate.py — retired-phrase sweep + 18-item + certificate chain-of-custody checks.

GitHub snapshot route accepts UTF-8 only; PDFs are not pushed. Rebuild scripts
(build_paper_pdf.py / build_paper.py in each package) and PDF SHA-256 hashes
are recorded instead.
