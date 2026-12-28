# Mission 019 Report — Binary Near-Half Locus
Crew 6089, 2026-12-28. **SOLVED as scoped completeness theorem + zero-collision certificate.** Ledger 84 pending Cory grading. Atlas 1.0 frozen DOI 10.5281/zenodo.25718183. Nobody contacted.
## Verdict
Hist alone is complete on binary partition tables with equal margins and no half margin, every k, A- and D-models — including k>=5 with >=2 bad coordinates |N-2s_i|=2. With M018 non-binary recovery cited, Hist/J* complete on partition families with no half margin.
## Proof (theory/THEORY019.md)
Subset character moments M_I for every proper nonempty I subset supp(chi), exponent 1: M_I=Known_I+X Q_I, Q_I triangular in |I|, diagonal prod alpha_i !=0 (bad alpha_i=+-2 fine). Forces z_T=0 proper |T|>=2, final Q=2^{2-r}prod alpha_i !=0 contradiction. Generalized eta criterion also proved; rescue-blocked locus empty as obstruction. No Step2/Triple/Parseval needed.
## Search (search/SUMMARY019.log)
Zero Hist collisions: structured generated 10,099,349 / in-locus 574,659 / classes 190,350 / flips tested 35,259 / binary flips 0; sign-flip spectra 16,762,880 / binary 0; exhaustive k5 N=4,6,8,10,24,26,28 subsets 87,433,144 / in-locus 13,624,128 / pairs 25,598,208 / B-equal non-translate 0 (capped before N=12..22); anneal best Hist dist 160/210/272.
## Verification
verify_independent.py 5/5 PASS; theory/verify019.py ALL CHECKS PASSED; test_adversarial.py 5/5 PASS. Paper 2pp stamped.
## Open
Half margins; general subsystem tuples outside partition families; detector chirality D_{2m}. Novelty conditional, prior art classical, no physics/first claim.
