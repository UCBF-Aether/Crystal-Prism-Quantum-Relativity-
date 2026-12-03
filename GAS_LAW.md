# The Gas Law — CPQR, December 3, 2026

## The law

```
V^2 = Vbar^2 + Vv^2
Vv = Vf * (1 - exp(-(R / r0)^0.9)),  alpha = 1.0
Vf = (a0 * G * Mbar)^(1/4),  a0 = 1.1375295473059159e-10 m/s^2
Vbar^2 = Vgas^2 + 0.5 * Vdisk^2 + 0.7 * Vbul^2
Mbar = 0.5*L[3.6] + 1.33*MHI,  gasfrac = 1.33*MHI / Mbar

log10(r0) = -0.015 + 0.682*log10(RHI) + 0.157*log10(Rdisk) - 0.318*gasfrac
```

The turn-on radius tracks how far the HI gas reaches, not just the star disk.
log r0 is explained by log RHI with R-squared 0.742 (Rdisk alone: 0.597).
Add gasfrac: 0.783. Add Rdisk too: 0.789, residual 0.176 dex,
down from 0.335 dex under the Disk Law (r0 = 1.44 x Rdisk).

The coefficients are fitted ONCE to the whole SPARC sample, like a0.
No galaxy gets its own number. **0 knobs per galaxy in the pure prediction.**

## Results (all 175 SPARC galaxies, 3,391 points)

| | median | mean of medians | mean of means | >20% |
|---|---|---|---|---|
| **Gas Law, pure prediction** (Vf from mass) | **11.18%** | 18.60% | 21.10% | 46/171 |
| Disk Law, pure prediction | 12.34% | — | — | 49/175 |
| MOND, pure prediction (a0 1.14e-10, standard nu) | 11.90% | 19.57% | 22.73% | 45/175 |
| Gas Law, shape score (Vf from last 5 observed points) | 7.54% | — | — | 14/171 |
| Run B fit (r0 + ups free per galaxy) | 2.56% | — | 6.17% | — |
| NFW fit (3 free per galaxy) | 2.58% | — | 7.04% | — |
| MOND fit | 5.79% | — | 12.47% | — |

The shape score uses 1 number per galaxy from its own curve (the mean of
the last 5 observed points as Vf). It is NOT a pure prediction.
The pure prediction is 11.18%.

## What is left

14 galaxies over 20% in the shape score. 7 want a heavier disk
(ups 1.0–1.5) and close when given it; 7 are bad curves
(Q3, no flat part, 6–9 points). No global term fixes both directions.

Master-scientist check (Dec 3, 2026): an 11-feature kitchen sink
(SBeff, SBdisk, log mass, T, Inc, distance, ...) fitted to predict r0,
alpha, and the flat-speed ratio loses OUT OF SAMPLE to the Gas Law
(test half: Gas Law 11.98%, all-features 12.68%, + Vf correction 16.44%).
The remaining scatter is per-galaxy aether state, not missing baryons:
r0 residual 0.176 dex, alpha ±0.18, Vf ratio ±0.11 dex, none predicted
by any observable in Table 1, WISE, or the curves themselves.

## Reproduce it

Run `gas_law.py` — it downloads SPARC live (Zenodo 16284118) and Table 1,
computes everything inline, prints to console only, writes nothing.
`gas_law_charts.py` prints the full 175-galaxy table and builds the
31-page chart set (1 cover + 30 chart pages, 6 galaxies per page).
