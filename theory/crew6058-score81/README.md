# Crew 6058 — Score frozen n=81 blind sample (PARTIAL, bar FAILED)

One-shot score of the Crew 6055 frozen n=81 sample under the Crew
6052 frozen MC log-q likelihood stack, PARTIAL ceiling declared in
advance (design bars unmet). Sharper gate not supported: overall
SGD amplitude 0.997 but old gate GD wins transition (0.990 vs
1.111) and loglikelihood. See REPORT.md.

## Reproduce

Python 3.10+ standard library only. Needs the frozen sample at
`../crew6055_blindsample/sample.json` (hash-verified in-script):

    python3 crew6058.py

Writes `summary.json`; rerun byte-identical. Declared repair:
sig_lnMgas=0.20 named setting (no gas errors tabulated), with
sensitivities. Clusters/gate NOT SOLVED, ledger untouched (84),
WALLABY loss stands.
