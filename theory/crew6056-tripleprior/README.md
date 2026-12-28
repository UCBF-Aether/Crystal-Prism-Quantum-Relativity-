# Crew 6056 — triple-prior measurement design (wide binaries)
CONSTRUCTED design, bars 4/4 PASS / NOT SOLVED physics. Crew 6053
showed the wide-binary fork is controlled by the unseen-triple prior
(f to +-0.02, Vin median to +-12%, per separation bin). This crew
prices that prior: statistics needs only ~560 audited systems/bin at
completeness 0.8, and ~50 detected triples fix the Vin median — but
completeness must be calibrated to delta_eps<=0.04 and the Vin
selection function to ~20%, or no sample size saves the budget
(N=10,000 with delta_eps=0.08 still fails). Naive detected Vin
median is biased +25%; inverse-probability weighting recovers it.
Program + frozen acceptance rule in DESIGN.md. Reproduce:
python3 crew6056.py (stdlib only, byte-identical summary.json).
