#!/usr/bin/env python3
"""Mission 020 search core. Binary x on {0,1}^k, >=1 half margin
(s_i=N/2, alpha_i=N-2s_i=0), equal margins, Hist per fiber d=a^b:
multiset over ordered roots a!=b in supp x of
v(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d]. Conjugacy = per-bit flips =
translations a->a^s. Reuses M019 core019 for Hist/Step2/Triple/kernel.

Grouping invariant (rigorous): Hist fiber sizes give autocorrelation
r_d=#{a in supp: a^d in supp} (d!=0 ordered pairs; r_0=N), hence
|hat|^2. Equal margins up to translation <=> |alpha| vector equal.
So (|alpha|, r) grouping of translate-class representatives (0 in
support) cannot miss an equal-margin Hist collision: translate both
partners by the same s (margins transform identically, Hist invariant
under translation -- verified in stage0), then re-represent each class
with 0 in support; |alpha| and r are translation invariant.
Candidate pairs are then checked exactly (Hist, translate, and an
explicit equal-margin translate of y), plus Step2/Triple layers.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       'crew6089_mission019_binary_nearhalf' / 'search'))
import core019 as C  # noqa: E402


def mask_to_x(mask, k):
    return [(mask >> a) & 1 for a in range(1 << k)]


def x_to_mask(x):
    m = 0
    for a, v in enumerate(x):
        if v:
            m |= 1 << a
    return m


def support(x):
    return [a for a, v in enumerate(x) if v]


def alpha_of(x, k):
    N = int(sum(x))
    return tuple(N - 2 * s for s in C.margins(x, k))


def autocorr(x, k):
    n = 1 << k
    S = support(x)
    r = [0] * n
    for a in S:
        for b in S:
            r[a ^ b] += 1
    return tuple(r)


def group_key(x, k):
    return (tuple(abs(a) for a in alpha_of(x, k)), autocorr(x, k))


def translate(x, s, k):
    return [int(x[a ^ s]) for a in range(1 << k)]


def equal_margin_translate(x, y, k):
    """Return (s, y') with y' a translate of y having margins == x's,
    or None if |alpha| differ. Flip coord i iff margins differ."""
    mx, my = C.margins(x, k), C.margins(y, k)
    N = sum(x)
    if sum(y) != N:
        return None
    s = 0
    for i in range(k):
        if my[i] == mx[i]:
            continue
        if my[i] == N - mx[i]:
            s |= 1 << i
        else:
            return None
    y2 = translate(y, s, k)
    assert C.margins(y2, k) == mx
    return s, y2


def check_pair(x, y, k):
    """Exact check of a candidate pair (representatives). Returns dict;
    collision=True iff Hist equal, nonconjugate (non-translate), and an
    equal-margin translate of y exists (then that pair is the certified
    equal-margin collision, with Step2/Triple layers)."""
    hx = C.hist_counter_fast(x, k)
    hy = C.hist_counter_fast(y, k)
    hist_eq = hx == hy
    trans = C.is_translate(x, y, k)
    em = equal_margin_translate(x, y, k)
    rec = {
        'k': k, 'N': int(sum(x)),
        'x': [int(v) for v in x], 'y_rep': [int(v) for v in y],
        'x_margins': C.margins(x, k), 'y_rep_margins': C.margins(y, k),
        'x_alpha': alpha_of(x, k), 'y_rep_alpha': alpha_of(y, k),
        'hist_equal': bool(hist_eq),
        'hist_dist': C.hist_dist(hx, hy),
        'translate_equivalent': bool(trans),
        'equal_margin_translate': None if em is None else em[0],
        'collision': bool(hist_eq and not trans and em is not None),
    }
    if em is not None:
        y2 = em[1]
        rec['y_equal_margin'] = y2
        rec['y_equal_margin_margins'] = C.margins(y2, k)
        if hist_eq:
            rec['layers'] = C.layer_equalities(x, y2, k)
    return rec


def half_coords(x, k):
    return [i for i, a in enumerate(alpha_of(x, k)) if a == 0]
