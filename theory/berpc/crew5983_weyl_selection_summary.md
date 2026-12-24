# Crew 5983 — Weyl-orbit selection: PARTIAL (exact intrinsic no-go, frame-relative selection)
2026-12-24. Prereg C1-C5. Exact integer/Fraction; independent weight-line
verify (all-36 reflection generators). Ledger unchanged: 84 counted wins —
42 SOLVED, 18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED. No push/contact.

## Results
- C1 W(E6) permutation group on 27 D5s: order 51840 exact (BFS, simple
  reflections; verify: all 36 reflections on weight lines, same order).
  Orbit of unique 19-position D5 = all 27; point stabilizer 1920 for every
  point (=51840/27, W(D5) order). Transitive => every W(E6)-invariant
  function on the 27 is constant. No intrinsic Lie/Weyl invariant can
  distinguish the P-visible line. Theorem-grade no-go, not a search failure.
- C2 Intrinsic invariants identical for all 27 (1 distinct tuple):
  intersections {20x16, 24x10}; triple-intersection profile
  {8x80, 12x240, 24x5}; cubic triples per line 5; Schlaefli ip^2 profile
  {1/9 x16, 4/9 x10} (degrees 16/10); |w|^2=4/3; root pairings
  {-1x16, 0x40, +1x16}.
- C3 Reflections: 36 distinct, each fixes exactly 15 of 27; each D5 fixed
  by exactly 20 reflections (36*15=27*20=540). Perfectly uniform incidence;
  no distinguished line.
- C4 Frame conjugation: group elements sending unique -> each target:
  exactly 1920 per target, all 27 targets. Any of the 27 can be the
  distinguished one for a conjugate frame; choosing which is frame data
  (27 equally-sized choices), not derivable inside W(E6).
- C5 Stabilizer 192 identified: 192 distinct coordinate maps (permute 3
  projection pairs, pair sign flips, perp coords 3/7 swap+signs) preserve
  E8 root set and every shell — matching exact shell-stabilizer order 192,
  so they exhaust it. 192 is stabilizer OF the chosen P/shell frame.
  Subgroup also preserving this E6: 48 maps, 24 distinct perms on 27,
  fixes unique 19-pos D5 (singleton orbit); orbits sizes 1,2,2,3,3,4,6,6
  refining positions {19:1, 34:4, 17:3+3, 27:6+6+2+2}. Once frame+E6 are
  fixed, selection is forced — but frame is the input.

## Grade
PARTIAL. Selection question answered exactly in the negative intrinsically:
one-bit/frame boundary is necessary in Lie theory itself (transitivity),
sharpened quantitatively (1920 per target; 192 frame stabilizer; 48/24
frame+E6 stabilizer fixing unique). No new coupling/mass/alpha; standard
W(E6) minuscule-orbit mathematics. Not SOLVED (no intrinsic selector found;
existence disproved). Ledger unchanged.
Files: crew5983_weyl_selection_prereg.md, _check.py/.log, _verify.py/.log,
_summary.md
