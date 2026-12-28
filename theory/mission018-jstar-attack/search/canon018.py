#!/usr/bin/env python3
"""Canonical form for colored signed root graph (conjugacy certificate).
Color = membership pattern; edge label = inner product. Refinement +
individualization branching; canonical = max encoding. Two tuples are
Aut(Phi)-conjugate iff canonical forms equal (search complete)."""
import numpy as np

class Canon:
    def __init__(self, ip):
        self.ip = ip
        self.nr = len(ip)
        self.A = [(ip == v).astype(np.int64) for v in (-2, -1, 0, 1, 2)]
        self.nodes = 0
    def refine(self, color):
        nr = self.nr
        cells = color.copy()
        while True:
            K = cells.max() + 1
            oh = np.zeros((nr, K), dtype=np.int64); oh[np.arange(nr), cells] = 1
            sig = [cells.reshape(-1, 1)]
            for A in self.A:
                sig.append(A @ oh)
            sig = np.hstack(sig)
            _, new = np.unique(sig, axis=0, return_inverse=True)
            if len(np.unique(new)) == K:
                return new
            cells = new
    def canon(self, color, cap=200000):
        self.nodes = 0
        best = [None]
        def rec(cells):
            self.nodes += 1
            if self.nodes > cap:
                raise RuntimeError('canon cap exceeded')
            cells = self.refine(cells)
            K = cells.max() + 1
            if K == self.nr:
                order = np.argsort(cells)
                enc = (tuple(color[order].tolist()),
                       tuple(self.ip[np.ix_(order, order)][np.triu_indices(self.nr, 1)].tolist()))
                if best[0] is None or enc > best[0]:
                    best[0] = enc
                return
            sizes = np.bincount(cells)
            # smallest nonsingleton cell
            cand = [i for i in range(K) if sizes[i] > 1]
            cell = min(cand, key=lambda i: sizes[i])
            members = np.where(cells == cell)[0]
            for m in members:
                c2 = cells.copy()
                c2[m] = K  # individualize: unique new label
                rec(c2)
        rec(color.copy())
        return best[0]

def color_of(masks, nr):
    color = np.zeros(nr, dtype=np.int64)
    for j, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            color[lsb.bit_length() - 1] |= 1 << j
            mm ^= lsb
    return color
