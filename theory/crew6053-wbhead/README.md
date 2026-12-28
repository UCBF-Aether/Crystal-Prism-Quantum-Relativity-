# Crew 6053 — wide-binary same-sample pipeline head-to-head
CONSTRUCTED design + injection-recovery validation / NOT SOLVED:
calibration-style vs forward-model estimators on identical synthetic
catalogs. CAL falsely crosses the 1.10 kill threshold at screened
truth with 20% triples (reads 1.116); FWD recovers B10 within
+-0.025 when triple fraction is free, but biases up to -0.17 if
f_trip is fixed 0.1 too high. Real-data protocol in DESIGN.md:
one catalog, blinding, independently measured triple prior,
orientation + RV-clean legs. Reproduce: python3 crew6053.py
(numpy only, ~70 s, byte-identical summary.json).
