# Mission 004 — E8 triple-intersection census (A8 x D8 x E6)

Exact census of all 145,152,000 triples (960 A8 x 135 D8 x 1,120 E6):
ten triple-intersection types, global distinct sets, pairwise-signature
determination test (fails, with witnesses), and cycle incidence
operators (all rank 85). See THEOREM.md and PAPER.md.

Reproduce (Python 3.10+, numpy for exact integer orbit/product steps):
  python3 generate_certificate.py   # regenerates certificate.json
  python3 verify_independent.py     # 21/21 PASS, no shared code
  python3 test_adversarial.py       # corruptions rejected mathematically
  sha256sum -c manifest.sha256

Equivalence licence: W(E8) is transitive on A8 and preserves D8/E6, so
global counts are 960x the exhaustively enumerated fixed-A8 block.
Family completeness imported as named lemmas (Crews 6064/6065,
Paper 11/Crew 6023). Novelty conditional; no physics claim.
