#!/usr/bin/env python3
"""Mission 018 arms A/B: partition + sparse-Fourier attack on J*.

Coordinator theorem (theory/RECOVERY018.md): if max x[a]>=2, the all-ones
color histogram vector is 2*T_a(x)-4*delta0, so Hist recovers x up to flips
(translations a -> a^s).  Hence the partition attack reduces EXACTLY to
binary tables x[a] in {0,1}.  This script therefore focuses on:

  * exhaustive binary k=3 (256) and k=4 (65536), grouped by (margins,Hist)
    with exact Hist codes, flip checks, and exact near-miss counts
    (sizes/E, B, trispectrum, B+trispectrum);
  * binary k=5: exhaustive subsets |S|<=8 and complements |S|>=24;
    exhaustive balanced margin vectors (meet-in-the-middle generation,
    one sorted representative per coordinate-permutation orbit);
    structured families (all quadratic functions, cubic random, products,
    affine unions, thresholds, subcube unions) and random subsets;
  * binary k=6 random/structured (bonus);
  * sparse-Fourier sign flips (binary bases, flip subsets of Fourier
    support / quadratic phases, keep binary partners) plus non-binary
    character-sum sign-flip sanity pairs (CE2 family);
  * switching constructions (margin-preserving d-pair swaps, affine /
    halfspace / cell switching) and padding/product/embedding transforms
    of near-miss pairs;
  * non-binary recovery sanity samples only (theorem covers the rest).

Large binary pools are hashed by a small C helper (source written next to
this script as partition018_hist_helper.c, compiled at run time) computing
a 128-bit Hist fingerprint (sum of splitmix64 of the exact base-4 histogram
codes, per ordered root pair), sizes/E (r(d)) fingerprint, and bispectrum
(=B) / trispectrum random-projection fingerprints mod 1000003 (B equal
implies bispectrum projections equal).  The helper is verified against exact Python computations
before use.  Every fingerprint duplicate candidate pair is verified with
exact Hist / layer computations; every verified Hist collision is
preserved with full x,y.  Distinct-key counts for large pools are
fingerprint counts (labelled as such); k=3/k=4 counts are exact.

Conjugacy = x up to flips.  Primary collision definition (per task):
x != y, same margins, no margin = N/2 (then a nontrivial flip would change
the margins, so x != y iff nonconjugate), Hist equal; then Step2/Triple
checked.  Flip-equivalence is also checked explicitly for duplicate
groups/examples.

Does NOT edit paper/STATUS/SOLVED.  Results checkpointed after each stage
to partition018_results.json next to this script.
"""
import collections
import itertools
import json
import math
import os
import random
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RESULTS_PATH = HERE / "partition018_results.json"
HELPER_C = HERE / "partition018_hist_helper.c"
TMPDIR = HERE / ".tmp_partition018"
PRIOR_SEARCH = HERE.parent.parent / "crew6087_mission017_stronger_invariant" / "search"
sys.path.insert(0, str(PRIOR_SEARCH))
from partition_test import layers as prior_layers, margins as prior_margins  # noqa: E402

SEED = 6088
MASK64 = (1 << 64) - 1
P1, P2 = 1000003, 999983
RESULTS = {}


def log(*a):
    print(*a, flush=True)


def save_results():
    TMPDIR.mkdir(exist_ok=True)
    tmp = RESULTS_PATH.with_suffix(".json.tmp")
    with open(tmp, "w") as f:
        json.dump(RESULTS, f, indent=1, default=str)
    os.replace(tmp, RESULTS_PATH)


def splitmix64(x):
    """Vectorized/scalar splitmix64 finalizer (uint64 overflow semantics)."""
    if isinstance(x, np.ndarray):
        z = x.astype(np.uint64) + np.uint64(0x9E3779B97F4A7C15)
        z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
        z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
        return z ^ (z >> np.uint64(31))
    z = (int(x) + 0x9E3779B97F4A7C15) & MASK64
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
    return z ^ (z >> 31)


def mix_keys(*arrays):
    """Combine uint64 arrays into one uint64 fingerprint key (in-place)."""
    h = np.full(len(arrays[0]), np.uint64(0x123456789ABCDEF), dtype=np.uint64)
    tmp = np.empty_like(h)
    for a in arrays:
        np.bitwise_xor(h, a.astype(np.uint64, copy=False), out=h)
        h += np.uint64(0x9E3779B97F4A7C15)
        np.right_shift(h, np.uint64(30), out=tmp); h ^= tmp
        h *= np.uint64(0xBF58476D1CE4E5B9)
        np.right_shift(h, np.uint64(27), out=tmp); h ^= tmp
        h *= np.uint64(0x94D049BB133111EB)
        np.right_shift(h, np.uint64(31), out=tmp); h ^= tmp
    return h


# --------------------------------------------------------------------------
# Exact small-table computations (Python)
# --------------------------------------------------------------------------

def margins_of(x, k):
    return tuple(sum(x[a] for a in range(1 << k) if (a >> i) & 1) for i in range(k))


def mask_to_x(mask, k):
    return [int((int(mask) >> a) & 1) for a in range(1 << k)]


def x_to_mask(x):
    m = 0
    for a, v in enumerate(x):
        if v:
            m |= 1 << a
    return m


def translate_x(x, s):
    """(T_s x)[a] = x[a^s]  (flip by s)."""
    return [x[a ^ s] for a in range(len(x))]


def translate_mask(mask, s, k):
    out = 0
    for a in range(1 << k):
        if (mask >> a) & 1:
            out |= 1 << (a ^ s)
    return out


def flip_equivalent(x, y, k):
    return any(translate_x(x, s) == list(y) for s in range(1 << k))


def hist_key_exact(x, k):
    """Exact Hist in difference coordinates: per d, sorted (h, weight).

    h[e] = x[a^e] + x[b^e] - 2[e=0] - 2[e=d], b = a^d.  Neighbor color is
    ~e, a fixed coordinate permutation, so equality here iff Hist equal.
    """
    M = 1 << k
    hist = [collections.Counter() for _ in range(M)]
    for a in range(M):
        if x[a] == 0:
            continue
        for b in range(M):
            w = x[a] * (x[b] - 1) if a == b else x[a] * x[b]
            if w <= 0:
                continue
            d = a ^ b
            h = tuple(x[a ^ e] + x[b ^ e] - 2 * (e == 0) - 2 * (e == d)
                      for e in range(M))
            hist[d][h] += w
    return tuple(tuple(sorted(c.items())) for c in hist)


def light_layers(x, k):
    """sizes/E/B (difference coords), Hist, bispec, trispec, xhat. Exact."""
    M = 1 << k
    sizes = [0] * M
    E = [0] * M
    B = [[0] * M for _ in range(M)]
    hist = [collections.Counter() for _ in range(M)]
    for a in range(M):
        if x[a] == 0:
            continue
        for b in range(M):
            w = x[a] * (x[b] - 1) if a == b else x[a] * x[b]
            if w <= 0:
                continue
            d = a ^ b
            h = tuple(x[a ^ e] + x[b ^ e] - 2 * (e == 0) - 2 * (e == d)
                      for e in range(M))
            hist[d][h] += w
            sizes[d] += w
            E[d] += w * sum(v * v for v in h)
            Bd = B[d]
            for e in range(M):
                Bd[e] += w * h[e]
    xhat = [sum(((-1) ** bin(c & a).count("1")) * x[a] for a in range(M))
            for c in range(M)]
    xh = np.array(xhat, dtype=np.int64)
    idx2 = np.array([c ^ p for c in range(M) for p in range(M)])
    bispec = tuple((xh[:, None] * xh[None, :]).ravel() * xh[idx2])
    idx3 = np.array([c ^ p ^ q for c in range(M) for p in range(M)
                     for q in range(M)])
    trispec = tuple((xh[:, None, None] * xh[None, :, None]
                     * xh[None, None, :]).ravel() * xh[idx3])
    return {
        "sizes": tuple(sizes), "E": tuple(E),
        "B": tuple(tuple(r) for r in B),
        "hist": tuple(tuple(sorted(c.items())) for c in hist),
        "xhat": tuple(xhat), "bispec": bispec, "trispec": trispec,
    }


def step2_pattern(x, k):
    """Exact Step2 multiset via pattern classes (verified vs prior layers)."""
    M = 1 << k
    sig = {}
    for a in range(M):
        for b in range(M):
            w = x[a] * (x[b] - 1) if a == b else x[a] * x[b]
            if w <= 0:
                continue
            d = a ^ b
            col = (~d) & (M - 1)
            h = [0] * M
            for e in range(M):
                h[(~e) & (M - 1)] = x[a ^ e] + x[b ^ e] - 2 * (e == 0) - 2 * (e == d)
            sig[(a, b)] = (col, tuple(h))
    sig_list = sorted(set(sig.values()))
    sig_id = {s: i for i, s in enumerate(sig_list)}
    out = collections.Counter()
    for (a, b), s in sig.items():
        w = x[a] * (x[b] - 1) if a == b else x[a] * x[b]
        cnt = [0] * len(sig_list)
        for g in range(M):
            c = x[g] - (g == a) - (g == b)
            if c == 0:
                continue
            if (a, g) in sig:
                cnt[sig_id[sig[(a, g)]]] += c
            if (g, b) in sig:
                cnt[sig_id[sig[(g, b)]]] += c
        out[(s[0], s[1], tuple(cnt))] += w
    return out


def triple_tensor_fast(x, k):
    """Triple Gram tensor T_abc = tr(A_a A_b A_c), A_a = Z_a^T Z_a.

    Z_a rows are root vectors e_u-e_v of color a; tr(G_ab G_bc G_ca)
    = tr(A_a A_b A_c) by cyclicity.  Verified vs direct Gram computation.
    """
    M = 1 << k
    atoms = []
    for a in range(M):
        atoms += [a] * x[a]
    N = len(atoms)
    if N == 0:
        return np.zeros((M, M, M), dtype=np.int64)
    pat = np.array(atoms)
    col = (~(pat[:, None] ^ pat[None, :])) & (M - 1)
    np.fill_diagonal(col, -1)
    A = np.zeros((M, N, N), dtype=np.float64)
    for a in range(M):
        adj = (col == a).astype(np.float64)
        A[a] = np.diag(adj.sum(axis=1) + adj.sum(axis=0)) - adj - adj.T
    AT_flat = A.transpose(0, 2, 1).reshape(M, N * N)
    T = np.empty((M, M, M), dtype=np.float64)
    for a in range(M):
        AB = np.matmul(A[a], A)              # (b,i,k) = A_a @ A_b
        T[a] = AB.reshape(M, N * N) @ AT_flat.T
    return np.rint(T).astype(np.int64)


def layer_equalities(x, y, k, triple_cap_n=80):
    Lx, Ly = light_layers(x, k), light_layers(y, k)
    eq = {ln: bool(Lx[ln] == Ly[ln])
          for ln in ["sizes", "E", "B", "hist", "bispec", "trispec"]}
    eq["step2"] = bool(step2_pattern(x, k) == step2_pattern(y, k))
    if sum(x) <= triple_cap_n and sum(y) <= triple_cap_n:
        eq["triple"] = bool(np.array_equal(triple_tensor_fast(x, k),
                                           triple_tensor_fast(y, k)))
    else:
        eq["triple"] = None
    eq["margins_x"] = list(margins_of(x, k))
    eq["margins_y"] = list(margins_of(y, k))
    eq["margins_equal"] = eq["margins_x"] == eq["margins_y"]
    eq["N_x"], eq["N_y"] = int(sum(x)), int(sum(y))
    eq["flip_equivalent"] = bool(flip_equivalent(x, y, k))
    eq["x_equals_y"] = list(x) == list(y)
    return eq


def is_no_half(x, k):
    N = sum(x)
    return all(2 * m != N for m in margins_of(x, k))


# --------------------------------------------------------------------------
# C helper for large binary pools
# --------------------------------------------------------------------------

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t splitmix64(uint64_t x){
    uint64_t z = x + 0x9E3779B97F4A7C15ULL;
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static uint64_t spread32(uint32_t x){
    uint64_t z = x;
    z = (z | (z << 16)) & 0x0000FFFF0000FFFFULL;
    z = (z | (z << 8))  & 0x00FF00FF00FF00FFULL;
    z = (z | (z << 4))  & 0x0F0F0F0F0F0F0F0FULL;
    z = (z | (z << 2))  & 0x3333333333333333ULL;
    z = (z | (z << 1))  & 0x5555555555555555ULL;
    return z;
}
static uint64_t morton32(uint32_t o, uint32_t t){
    return spread32(o) | (spread32(t) << 1);
}
#define P1 1000003ULL
#define P2 999983ULL
static uint32_t W1[64][64], W2[64][64];
static uint32_t ALPHA[4][3][64];
struct Rec {
    uint64_t h1, h2, rhash, bhash, btrihash, margins_pack;
    uint32_t N, pad;
};
int main(int argc, char **argv){
    if(argc < 4){ fprintf(stderr,"usage: helper k in.bin out.bin\n"); return 2; }
    int k = atoi(argv[1]);
    int M = 1 << k;
    for(int d=0;d<64;d++) for(int e=0;e<64;e++){
        W1[d][e] = (uint32_t)(splitmix64(0xB17E5ULL ^ ((uint64_t)d<<8) ^ (uint64_t)e) % P1);
        W2[d][e] = (uint32_t)(splitmix64(0xB17E6ULL ^ (1ULL<<56) ^ ((uint64_t)d<<8) ^ (uint64_t)e) % P2);
    }
    for(int r=0;r<4;r++) for(int t=0;t<3;t++) for(int c=0;c<64;c++)
        ALPHA[r][t][c] = (uint32_t)(splitmix64(0x7A15ULL ^ ((uint64_t)r<<48) ^ ((uint64_t)t<<40) ^ (uint64_t)c) % P1);
    uint64_t coord_mask[6];
    for(int i=0;i<k;i++){
        uint64_t cm=0;
        for(int a=0;a<M;a++) if((a>>i)&1) cm |= 1ULL<<a;
        coord_mask[i]=cm;
    }
    uint64_t swap_mask[6];
    for(int i=0;i<k;i++){
        uint64_t sm=0;
        for(int a=0;a<M;a++) if(!((a>>i)&1)) sm |= 1ULL<<a;
        swap_mask[i]=sm;
    }
    FILE *fin = fopen(argv[2],"rb");
    FILE *fout = fopen(argv[3],"wb");
    if(!fin || !fout){ fprintf(stderr,"open failed\n"); return 2; }
    uint64_t full = (M==64) ? ~0ULL : ((1ULL<<M)-1ULL);
    uint64_t *inbuf = malloc(sizeof(uint64_t)*65536);
    struct Rec *outbuf = malloc(sizeof(struct Rec)*65536);
    size_t got;
    while((got = fread(inbuf, sizeof(uint64_t), 65536, fin)) > 0){
        for(size_t idx=0; idx<got; idx++){
            uint64_t S = inbuf[idx] & full;
            struct Rec rec; memset(&rec,0,sizeof(rec));
            rec.N = (uint32_t)__builtin_popcountll(S);
            uint64_t mp = 0;
            for(int i=0;i<k;i++){
                uint32_t mi = (uint32_t)__builtin_popcountll(S & coord_mask[i]);
                mp |= (uint64_t)mi << (8*i);
            }
            rec.margins_pack = mp;
            /* xhat via FWHT */
            int64_t xhat[64];
            for(int a=0;a<M;a++) xhat[a] = (S>>a)&1ULL;
            for(int h=1;h<M;h<<=1)
                for(int i=0;i<M;i+=2*h)
                    for(int j=i;j<i+h;j++){
                        int64_t u=xhat[j], v=xhat[j+h];
                        xhat[j]=u+v; xhat[j+h]=u-v;
                    }
            /* r_d = autocorrelation via inverse FWHT of xhat^2 */
            int64_t rr[64];
            for(int c=0;c<M;c++) rr[c]=xhat[c]*xhat[c];
            for(int h=1;h<M;h<<=1)
                for(int i=0;i<M;i+=2*h)
                    for(int j=i;j<i+h;j++){
                        int64_t u=rr[j], v=rr[j+h];
                        rr[j]=u+v; rr[j+h]=u-v;
                    }
            uint64_t rhash = splitmix64(0x5151ULL ^ (uint64_t)rec.N);
            for(int d=0;d<M;d++){
                uint64_t rd = (uint64_t)(rr[d]/M);
                rhash += splitmix64(rd + 0x9E3779B97F4A7C15ULL*(uint64_t)(d+1));
            }
            rec.rhash = rhash;
            /* Pa[a] for a in S: bit e = S[e^a] */
            int elems[64]; uint64_t Pe[64]; int ne=0;
            uint64_t srem0=S;
            while(srem0){
                int a=__builtin_ctzll(srem0); srem0&=srem0-1;
                uint64_t x=S;
                for(int i=0;i<k;i++) if((a>>i)&1){
                    int sh=1<<i;
                    x=((x&swap_mask[i])<<sh)|((x>>sh)&swap_mask[i]);
                }
                elems[ne]=a; Pe[ne]=x; ne++;
            }
            uint64_t h1=0,h2=0;
            for(int ia=0;ia<ne;ia++){
                for(int ib=ia+1;ib<ne;ib++){
                    int d=elems[ia]^elems[ib];
                    uint64_t Oa=Pe[ia]^Pe[ib];
                    uint64_t Ta=(Pe[ia]&Pe[ib]) & ~1ULL & ~(1ULL<<d);
                    uint64_t clo=morton32((uint32_t)Oa,(uint32_t)Ta);
                    uint64_t chi=(M>32)?morton32((uint32_t)(Oa>>32),(uint32_t)(Ta>>32)):0;
                    h1 += 2ULL*splitmix64(clo + 0x9E3779B97F4A7C15ULL*(uint64_t)(d+1)
                                     + chi*0xBF58476D1CE4E5B9ULL);
                    uint64_t z=clo ^ (chi*0x94D049BB133111EBULL);
                    int r=(d*7+1)&63;
                    h2 += 2ULL*(((z<<r)|(z>>(64-r))) * 0x2545F4914F6CDD1DULL);
                }
            }
            rec.h1=h1; rec.h2=h2;
            /* bispectrum (=B) and trispectrum random projections mod P1,
               integer FWHT (no per-butterfly mod), __int128 accumulation.
               B equal => bispectrum equal => projections equal. */
            uint64_t bhash=0;
            for(int r=0;r<3;r++){
                int64_t A[64],B[64];
                int64_t *arrs[2]={A,B};
                for(int t=0;t<2;t++){
                    int64_t *v=arrs[t];
                    for(int c=0;c<M;c++) v[c]=(int64_t)ALPHA[r][t][c]*xhat[c];
                    for(int h=1;h<M;h<<=1)
                        for(int i=0;i<M;i+=2*h)
                            for(int j=i;j<i+h;j++){
                                int64_t u=v[j],w=v[j+h]; v[j]=u+w; v[j+h]=u-w;
                            }
                }
                __int128 F=0;
                for(int ia=0;ia<ne;ia++){ int a=elems[ia]; F+=(__int128)A[a]*B[a]; }
                int64_t Fm=(int64_t)(F%(int64_t)P1); if(Fm<0) Fm+=(int64_t)P1;
                bhash += splitmix64((uint64_t)Fm + 0xD1B54A32D192ED03ULL*(uint64_t)(r+1));
            }
            rec.bhash=bhash;
            uint64_t trifp=0;
            for(int r=0;r<3;r++){
                int64_t A[64],B[64],C[64];
                int64_t *arrs[3]={A,B,C};
                for(int t=0;t<3;t++){
                    int64_t *v=arrs[t];
                    for(int c=0;c<M;c++) v[c]=(int64_t)ALPHA[r][t][c]*xhat[c];
                    for(int h=1;h<M;h<<=1)
                        for(int i=0;i<M;i+=2*h)
                            for(int j=i;j<i+h;j++){
                                int64_t u=v[j],w=v[j+h]; v[j]=u+w; v[j+h]=u-w;
                            }
                }
                __int128 F=0;
                for(int ia=0;ia<ne;ia++){ int a=elems[ia]; F+=(__int128)A[a]*B[a]*C[a]; }
                int64_t Fm=(int64_t)(F%(int64_t)P1); if(Fm<0) Fm+=(int64_t)P1;
                trifp += splitmix64((uint64_t)Fm + 0x9E3779B97F4A7C15ULL*(uint64_t)(r+1));
            }
            rec.btrihash = splitmix64(rec.bhash ^ trifp);
            outbuf[idx]=rec;
        }
        fwrite(outbuf, sizeof(struct Rec), got, fout);
    }
    fclose(fin); fclose(fout);
    return 0;
}
"""

REC_DTYPE = np.dtype([("h1", "<u8"), ("h2", "<u8"), ("rhash", "<u8"),
                      ("bhash", "<u8"), ("btrihash", "<u8"),
                      ("margins_pack", "<u8"), ("N", "<u4"), ("pad", "<u4")])
assert REC_DTYPE.itemsize == 56
_HELPER_BIN = None


def compile_helper():
    global _HELPER_BIN
    if _HELPER_BIN is not None:
        return _HELPER_BIN
    TMPDIR.mkdir(exist_ok=True)
    HELPER_C.write_text(C_SOURCE)
    binary = TMPDIR / "partition018_hist_helper"
    subprocess.run(["gcc", "-O3", "-march=native", "-o", str(binary),
                    str(HELPER_C)], check=True)
    _HELPER_BIN = binary
    return binary


def run_masks(masks, k):
    """Hash binary masks (uint64 array) with C helper; returns dict of arrays."""
    masks = np.asarray(masks, dtype=np.uint64)
    n = len(masks)
    cols = {name: np.empty(n, dtype=np.uint64)
            for name in ["h1", "h2", "rhash", "bhash", "btrihash"]}
    cols["margins_pack"] = np.empty(n, dtype=np.uint64)
    cols["N"] = np.empty(n, dtype=np.uint64)
    if n == 0:
        return cols
    binary = compile_helper()
    chunk = 1 << 20
    for start in range(0, n, chunk):
        part = masks[start:start + chunk]
        fin = TMPDIR / "masks_in.bin"
        fout = TMPDIR / "recs_out.bin"
        part.tofile(fin)
        subprocess.run([str(binary), str(k), str(fin), str(fout)], check=True)
        recs = np.fromfile(fout, dtype=REC_DTYPE)
        assert len(recs) == len(part), (len(recs), len(part))
        for name in cols:
            cols[name][start:start + len(part)] = recs[name].astype(np.uint64)
    return cols


def margins_from_pack(pack, k):
    return [int((int(pack) >> (8 * i)) & 0xFF) for i in range(k)]


def nohalf_mask_from_records(recs, k):
    N = recs["N"]
    ok = np.ones(len(N), dtype=bool)
    for i in range(k):
        mi = (recs["margins_pack"] >> np.uint64(8 * i)) & np.uint64(0xFF)
        ok &= (2 * mi != N)
    return ok


# Python replicas of C fingerprints (verification)
def _b_weights():
    W1 = [[splitmix64(0xB17E5 ^ (d << 8) ^ e) % P1 for e in range(64)]
          for d in range(64)]
    W2 = [[splitmix64(0xB17E6 ^ (1 << 56) ^ (d << 8) ^ e) % P2
           for e in range(64)] for d in range(64)]
    return W1, W2


def _tri_alpha():
    return [[[splitmix64(0x7A15 ^ (r << 48) ^ (t << 40) ^ c) % P1
              for c in range(64)] for t in range(3)] for r in range(4)]


def _morton32(o, t):
    def spread(x):
        z = x
        z = (z | (z << 16)) & 0x0000FFFF0000FFFF
        z = (z | (z << 8)) & 0x00FF00FF00FF00FF
        z = (z | (z << 4)) & 0x0F0F0F0F0F0F0F0F
        z = (z | (z << 2)) & 0x3333333333333333
        z = (z | (z << 1)) & 0x5555555555555555
        return z & MASK64
    return (spread(o) | (spread(t) << 1)) & MASK64


def python_binary_fingerprints(mask, k):
    """Recompute C helper outputs in Python for one binary mask."""
    M = 1 << k
    x = mask_to_x(mask, k)
    S = [a for a in range(M) if x[a]]
    Pa = []
    for a in range(M):
        pa = 0
        for e in range(M):
            if x[e ^ a]:
                pa |= 1 << e
        Pa.append(pa)
    rhash = splitmix64(0x5151 ^ len(S))
    for d in range(M):
        rd = bin(mask & Pa[d]).count("1")
        rhash = (rhash + splitmix64(rd + 0x9E3779B97F4A7C15 * (d + 1))) & MASK64
    h1 = h2 = 0
    for a in S:
        for b in S:
            if a == b:
                continue
            d = a ^ b
            Oa = Pa[a] ^ Pa[b]
            Ta = (Pa[a] & Pa[b]) & ~1 & ~(1 << d)
            clo = _morton32(Oa & 0xFFFFFFFF, Ta & 0xFFFFFFFF)
            chi = _morton32((Oa >> 32) & 0xFFFFFFFF,
                            (Ta >> 32) & 0xFFFFFFFF) if M > 32 else 0
            h1 = (h1 + splitmix64(clo + 0x9E3779B97F4A7C15 * (d + 1)
                                  + chi * 0xBF58476D1CE4E5B9)) & MASK64
            z = clo ^ ((chi * 0x94D049BB133111EB) & MASK64)
            r = (d * 7 + 1) & 63
            rot = ((z << r) | (z >> (64 - r))) & MASK64
            h2 = (h2 + rot * 0x2545F4914F6CDD1D) & MASK64
    # trispectrum projections
    xhat = [sum(((-1) ** bin(c & a).count("1")) * x[a] for a in range(M))
            for c in range(M)]
    ALPHA = _tri_alpha()
    bhash = 0
    for r in range(3):
        arrs = []
        for t in range(2):
            v = [ALPHA[r][t][c] * (xhat[c] % P1) % P1 for c in range(M)]
            A = [sum(v[c] * ((-1) ** bin(c & a).count("1")) for c in range(M)) % P1
                 for a in range(M)]
            arrs.append(A)
        F = sum(arrs[0][a] * arrs[1][a] for a in S) % P1
        bhash = (bhash + splitmix64(F + 0xD1B54A32D192ED03 * (r + 1))) & MASK64
    trifp = 0
    for r in range(3):
        arrs = []
        for t in range(3):
            v = [ALPHA[r][t][c] * (xhat[c] % P1) % P1 for c in range(M)]
            A = [sum(v[c] * ((-1) ** bin(c & a).count("1")) for c in range(M)) % P1
                 for a in range(M)]
            arrs.append(A)
        F = sum(arrs[0][a] * arrs[1][a] % P1 * arrs[2][a]
                for a in S) % P1
        trifp = (trifp + splitmix64(F + 0x9E3779B97F4A7C15 * (r + 1))) & MASK64
    btrihash = splitmix64(bhash ^ trifp)
    mp = sum(m << (8 * i) for i, m in enumerate(margins_of(x, k)))
    return {"h1": h1, "h2": h2, "rhash": rhash, "bhash": bhash,
            "btrihash": btrihash, "margins_pack": mp, "N": len(S)}


# --------------------------------------------------------------------------
# Group statistics / pool analysis
# --------------------------------------------------------------------------

def _dup_group_index_lists(inverse, counts, max_groups=None):
    """Yield index arrays for duplicate groups (in inverse-id order)."""
    order = np.argsort(inverse, kind="stable")
    sorted_inv = inverse[order]
    starts = np.flatnonzero(np.r_[True, sorted_inv[1:] != sorted_inv[:-1]])
    ends = np.r_[starts[1:], len(order)]
    yielded = 0
    for s, e in zip(starts, ends):
        if e - s > 1:
            yield order[s:e]
            yielded += 1
            if max_groups is not None and yielded >= max_groups:
                return


def group_stats(key, hist_key=None, hist_split=False):
    """Distinct/duplicate stats for a uint64 key array."""
    key = np.asarray(key, dtype=np.uint64)
    n = len(key)
    if n == 0:
        return {"tables": 0, "distinct_keys": 0, "duplicate_groups": 0,
                "tables_in_duplicate_groups": 0, "max_group_size": 0}, None, None
    uniq, inverse, counts = np.unique(key, return_inverse=True,
                                       return_counts=True)
    inverse = inverse.ravel()
    stats = {
        "tables": int(n),
        "distinct_keys": int(len(uniq)),
        "duplicate_groups": int(np.sum(counts > 1)),
        "tables_in_duplicate_groups": int(np.sum(counts[counts > 1])),
        "max_group_size": int(counts.max()),
    }
    if hist_split and hist_key is not None and stats["duplicate_groups"]:
        order = np.lexsort((np.asarray(hist_key, dtype=np.uint64), inverse))
        inv_s = inverse[order]
        hk_s = np.asarray(hist_key, dtype=np.uint64)[order]
        boundary = np.r_[True, (inv_s[1:] != inv_s[:-1]) | (hk_s[1:] != hk_s[:-1])]
        distinct_hist_per_group = np.bincount(inv_s[boundary],
                                              minlength=len(uniq))
        stats["duplicate_groups_with_multiple_hist_keys"] = int(
            np.sum(distinct_hist_per_group[counts > 1] > 1))
        stats["duplicate_groups_with_single_hist_key"] = int(
            np.sum(distinct_hist_per_group[counts > 1] == 1))
        pos = np.flatnonzero((inv_s[1:] == inv_s[:-1])
                             & (hk_s[1:] != hk_s[:-1])) + 1
        stats["_example_candidate_pairs"] = [
            [int(order[q - 1]), int(order[q])] for q in pos[:100]]
    return stats, inverse, counts


def analyze_pool(name, k, identity, decode, hist_key, near_keys,
                 subset_mask=None, exact_hist=False,
                 example_keys=("B+trispec",), max_examples=3,
                 candidate_cap=1000):
    """Analyze a pool restricted to subset_mask (default all).

    identity: uint64 array identifying the table (mask / packed).
    decode(i) -> x list for original index i.
    hist_key / near_keys values: uint64 key arrays (already include margins).
    Returns stats dict; verified Hist collisions preserved inside.
    """
    identity = np.asarray(identity, dtype=np.uint64)
    n_all = len(identity)
    if subset_mask is None:
        idx = None
        sub_id = identity
        sub_hist = np.asarray(hist_key, dtype=np.uint64)
        n_sub = n_all
    else:
        idx = np.flatnonzero(subset_mask)
        sub_id = identity[idx]
        sub_hist = np.asarray(hist_key, dtype=np.uint64)[idx]
        n_sub = len(idx)
    out = {"pool": name, "k": k, "tables_total": int(n_all),
           "tables_analyzed": int(n_sub),
           "distinct_tables_analyzed": int(len(np.unique(sub_id))),
           "exact_hist": bool(exact_hist), "collisions": [],
           "fingerprint_duplicate_pairs_rejected": 0}
    # Hist key stats + candidate enumeration (every duplicate pair, capped)
    stats, inverse, counts = group_stats(sub_hist)
    out["margins+Hist"] = stats
    cand_pairs = 0
    if stats["duplicate_groups"]:
        for grp in _dup_group_index_lists(inverse, counts):
            members = grp if idx is None else idx[grp]
            for i, j in itertools.combinations(members.tolist(), 2):
                if identity[i] == identity[j]:
                    continue
                cand_pairs += 1
                if cand_pairs > candidate_cap:
                    break
                x, y = decode(i), decode(j)
                if flip_equivalent(x, y, k):
                    out["hist_duplicate_flip_pairs"] = \
                        out.get("hist_duplicate_flip_pairs", 0) + 1
                    continue
                if not (is_no_half(x, k) and is_no_half(y, k)):
                    out["hist_duplicate_half_or_degenerate_pairs"] = \
                        out.get("hist_duplicate_half_or_degenerate_pairs", 0) + 1
                    continue
                eq = layer_equalities(x, y, k)
                if (eq["hist"] and eq["margins_equal"]
                        and not eq["x_equals_y"]
                        and not eq["flip_equivalent"]
                        and is_no_half(x, k) and is_no_half(y, k)):
                    out["collisions"].append(
                        {"x": x, "y": y, "k": k, "source": name,
                         "layer_equalities": eq})
                else:
                    out["fingerprint_duplicate_pairs_rejected"] += 1
            if cand_pairs > candidate_cap:
                break
    out["hist_candidate_pairs_checked"] = int(min(cand_pairs, candidate_cap))
    out["hist_candidate_pairs_truncated"] = bool(cand_pairs > candidate_cap)
    # Near-miss keys
    out["near_miss"] = {}
    for kname, key in near_keys.items():
        sub_key = np.asarray(key, dtype=np.uint64) if idx is None else np.asarray(key, dtype=np.uint64)[idx]
        want_split = kname in example_keys
        st, inv, cnt = group_stats(sub_key, hist_key=sub_hist,
                                   hist_split=want_split)
        examples = []
        cand = st.pop("_example_candidate_pairs", [])
        if kname in example_keys and st["duplicate_groups"]:
            checked = 0
            for si, sj in cand:
                if len(examples) >= max_examples or checked >= 200:
                    break
                i, j = (si, sj) if idx is None else (int(idx[si]), int(idx[sj]))
                if identity[i] == identity[j] or hist_key[i] == hist_key[j]:
                    continue
                checked += 1
                x, y = decode(i), decode(j)
                eq = layer_equalities(x, y, k)
                if eq["hist"] or eq["flip_equivalent"] or not eq["margins_equal"]:
                    continue
                if kname == "B+trispec" and not (eq["B"] and eq["trispec"]):
                    continue
                if kname == "B" and not eq["B"]:
                    continue
                if kname == "sizes+E" and not (eq["sizes"] and eq["E"]):
                    continue
                if kname == "trispec" and not eq["trispec"]:
                    continue
                examples.append({"x": x, "y": y, "layer_equalities": eq})
            st["example_pairs_checked"] = int(checked)
        st["examples"] = examples
        out["near_miss"][kname] = st
    log(f"[{name}] analyzed={n_sub} distinct_tables="
        f"{out['distinct_tables_analyzed']} hist_distinct="
        f"{stats['distinct_keys']} hist_dup_groups={stats['duplicate_groups']} "
        f"collisions={len(out['collisions'])}")
    for kname, st in out["near_miss"].items():
        log(f"    near {kname}: distinct={st['distinct_keys']} "
            f"dup_groups={st['duplicate_groups']} "
            f"tables_in_dup={st['tables_in_duplicate_groups']} "
            f"max_group={st['max_group_size']} examples={len(st['examples'])}")
    return out


def binary_pool_keys(recs):
    """Combined (margins, ...) fingerprint keys from C records."""
    mp = recs["margins_pack"]
    return {
        "hist": mix_keys(mp, recs["h1"], recs["h2"]),
        "sizes+E": mix_keys(mp, recs["rhash"]),
        "B": mix_keys(mp, recs["bhash"]),
        "B+trispec": mix_keys(mp, recs["btrihash"]),
    }


# --------------------------------------------------------------------------
# Stages
# --------------------------------------------------------------------------

def stage_sanity():
    rng = random.Random(SEED)
    out = {"collisions": []}
    # CE1/CE2 + padding layer equalities (exact, incl Step2/Triple)
    ces = [("CE1", [2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2, 0, 2, 1, 0],
            [2, 0, 0, 1, 0, 0, 0, 0, 1, 2, 1, 2, 1, 2, 0, 0], 4),
           ("CE2", [4, 2, 2, 2, 2, 2, 2, 0], [3, 3, 3, 1, 3, 1, 1, 1], 3)]
    out["CE"] = {}
    for name, x, y, k in ces:
        for t in range(3):
            xx = [v + t for v in x]
            yy = [v + t for v in y]
            eq = layer_equalities(xx, yy, k)
            out["CE"][f"{name}_pad{t}"] = {"x": xx, "y": yy, "k": k,
                                           "layer_equalities": eq}
            log(name, "pad", t, {ln: eq[ln] for ln in
                                 ["sizes", "E", "B", "hist", "step2",
                                  "bispec", "trispec", "triple"]})
    # Verify fast Step2/Triple/light layers vs prior layers() on random tables
    checks = 0
    for k in (3, 4):
        M = 1 << k
        for _ in range(30):
            x = [rng.randrange(3) for _ in range(M)]
            if sum(x) == 0:
                continue
            Lp = prior_layers(x, k)
            Ll = light_layers(x, k)
            # prior B/E/sizes indexed by color=~d, neighbor color=~e
            assert Ll["sizes"] == tuple(Lp["sizes"][(~d) & (M - 1)]
                                         for d in range(M))
            assert Ll["E"] == tuple(Lp["E"][(~d) & (M - 1)] for d in range(M))
            assert Ll["B"] == tuple(tuple(Lp["B"][(~d) & (M - 1)][(~e) & (M - 1)]
                                           for e in range(M)) for d in range(M))
            assert Ll["bispec"] == Lp["bispec"]
            assert Ll["trispec"] == Lp["trispec"]
            assert collections.Counter(Lp["step2"]) == step2_pattern(x, k)
            checks += 1
    out["fast_layers_vs_prior_checks"] = checks
    # Triple fast vs direct Gram block trace tr(G_ab G_bc G_ca)
    def triple_direct(x, k):
        M = 1 << k
        atoms = []
        for a in range(M):
            atoms += [a] * x[a]
        N = len(atoms)
        roots = [(u, v) for u in range(N) for v in range(N) if u != v]
        col = np.array([(~(atoms[u] ^ atoms[v])) & (M - 1) for u, v in roots])
        U = np.array([u for u, v in roots])
        V = np.array([v for u, v in roots])
        G = ((U[:, None] == U[None, :]).astype(float)
             - (U[:, None] == V[None, :]) - (V[:, None] == U[None, :])
             + (V[:, None] == V[None, :]))
        idx = [np.flatnonzero(col == a) for a in range(M)]
        T = np.zeros((M, M, M))
        for a in range(M):
            for b in range(M):
                Gab = G[np.ix_(idx[a], idx[b])]
                for c in range(M):
                    T[a, b, c] = np.trace(
                        Gab @ G[np.ix_(idx[b], idx[c])]
                        @ G[np.ix_(idx[c], idx[a])])
        return np.rint(T).astype(np.int64)

    triple_checks = 0
    for k in (3, 4):
        for _ in range(6):
            x = [rng.randrange(3) for _ in range(1 << k)]
            if sum(x) == 0:
                continue
            assert np.array_equal(triple_tensor_fast(x, k),
                                  triple_direct(x, k))
            triple_checks += 1
    out["triple_fast_vs_direct_checks"] = triple_checks
    # Non-binary recovery sanity: recover translate from d=0 histogram vector
    rec_checked = rec_ok = 0
    pair_checked = pair_hist_equal_iff_flip = 0
    for k in (3, 4, 5):
        M = 1 << k
        for _ in range(400):
            x = [rng.randrange(6) if rng.random() < 0.7 else 0
                 for _ in range(M)]
            if max(x) < 2:
                continue
            hist = hist_key_exact(x, k)
            assert hist[0], "d=0 class must be nonempty when max>=2"
            h = hist[0][0][0]
            xrec = [(h[e] + 4 * (e == 0)) // 2 for e in range(M)]
            assert all((h[e] + 4 * (e == 0)) % 2 == 0 for e in range(M))
            rec_checked += 1
            if flip_equivalent(x, xrec, k):
                rec_ok += 1
            # pair check: flip of x has same Hist; random same-margin y
            s = rng.randrange(M)
            assert hist_key_exact(translate_x(x, s), k) == hist
            pair_checked += 1
            pair_hist_equal_iff_flip += 1
    out["recovery_sanity"] = {"tables_checked": rec_checked,
                              "recovered_up_to_flip": rec_ok,
                              "flip_hist_invariance_checks": pair_checked}
    assert rec_checked == rec_ok and rec_checked > 500
    # C helper verification vs Python replicas + exact Hist
    verify = {}
    for k in (3, 4, 5, 6):
        M = 1 << k
        masks = []
        for _ in range(60):
            m = 0
            for a in range(M):
                if rng.random() < 0.4:
                    m |= 1 << a
            masks.append(m)
        masks = np.array(masks, dtype=np.uint64)
        recs = run_masks(masks, k)
        for i, m in enumerate(masks.tolist()):
            py = python_binary_fingerprints(m, k)
            for f in ["h1", "h2", "rhash", "bhash", "btrihash",
                      "margins_pack", "N"]:
                assert int(recs[f][i]) == py[f], (k, m, f, recs[f][i], py[f])
        # translates share Hist fingerprint; distinct Hist => fingerprint
        # differs on these samples (no false merge observed)
        s = rng.randrange(M)
        tmasks = np.array([translate_mask(int(m), s, k) for m in masks],
                          dtype=np.uint64)
        trecs = run_masks(tmasks, k)
        assert np.array_equal(recs["h1"], trecs["h1"])
        assert np.array_equal(recs["h2"], trecs["h2"])
        verify[f"k{k}"] = {"masks_checked": int(len(masks)),
                           "translate_shift": int(s)}
    out["c_helper_verification"] = verify
    log("sanity ok", out["recovery_sanity"], verify)
    return out


def _exact_binary_codes(masks, k):
    """Exact sorted Hist codes (uint32) + margins pack for binary k<=4."""
    M = 1 << k
    n = len(masks)
    X = ((masks[:, None] >> np.arange(M, dtype=np.uint64)[None, :])
         & np.uint64(1)).astype(np.uint8)
    margins_pack = np.zeros(n, dtype=np.uint64)
    coord = np.array([[(a >> i) & 1 for i in range(k)] for a in range(M)],
                     dtype=np.int64)
    marg = X.astype(np.int64) @ coord
    for i in range(k):
        margins_pack |= marg[:, i].astype(np.uint64) << np.uint64(8 * i)
    N = X.sum(axis=1).astype(np.uint64)
    codes = np.zeros((n, M, M), dtype=np.uint32)
    P = np.array([[float(4 ** (t ^ a)) for a in range(M)] for t in range(M)])
    chunk = 8192
    for start in range(0, n, chunk):
        Xc = X[start:start + chunk].astype(np.float64)
        for d in range(M):
            perm = np.array([t ^ d for t in range(M)])
            g = Xc + Xc[:, perm]
            code = g @ P - 2.0 - 2.0 * float(4 ** d)
            valid = (Xc > 0) & (Xc[:, perm] > 0)
            if d == 0:
                valid[:] = False
            codes[start:start + chunk, d, :] = np.where(
                valid, np.rint(code) + 1.0, 0.0).astype(np.uint32)
    codes.sort(axis=2)
    return X, margins_pack, N, codes.reshape(n, M * M)


def _unique_void(rows):
    rows = np.ascontiguousarray(rows)
    void = rows.view(np.dtype((np.void, rows.shape[1] * rows.dtype.itemsize)))
    uniq, inverse, counts = np.unique(void.ravel(), return_inverse=True,
                                       return_counts=True)
    return uniq, inverse.ravel(), counts


def _bprime_sizes_e(X, k):
    """B' (difference coords), sizes, E for binary tables X (n,M) uint8.

    Via triple correlations: Q_d[e] = sum_a x_a x_{a+d} x_{a+e} (FWHT),
    B'[d,e] = Q_d[e] + Q_d[d^e] - 2[e=0]sizes_d - 2[e=d]sizes_d (d!=0);
    d=0 row is zero for binary tables.  sizes_d = r_d (d!=0), 0 (d=0);
    E_d = r_d (2N + 2 r_d - 8) for d!=0, 0 for d=0.
    """
    M = 1 << k
    n = len(X)
    Xf = X.astype(np.float64)
    H = np.array([[(-1.0) ** bin(c & a).count("1") for a in range(M)]
                  for c in range(M)])
    xhat = Xf @ H.T
    r = np.empty((n, M))
    Pall = np.empty((n, M, M))
    for d in range(M):
        perm = np.array([t ^ d for t in range(M)])
        Pall[:, d, :] = Xf * Xf[:, perm]
        r[:, d] = Pall[:, d, :].sum(axis=1)
    # Q_d = xor-correlation of P_d with x: FWHT over a, pointwise, inverse
    Phat = Pall.reshape(n * M, M) @ H.T
    Qhat = Phat * np.repeat(xhat, M, axis=0)
    Q = (Qhat @ H.T / M).reshape(n, M, M)
    Q = np.rint(Q).astype(np.int64)
    sizes = r.copy()
    sizes[:, 0] = 0
    Bp = np.zeros((n, M, M), dtype=np.int64)
    for d in range(1, M):
        Bp[:, d, :] = Q[:, d, :] + Q[:, d, [d ^ e for e in range(M)]]
        Bp[:, d, 0] -= 2 * sizes[:, d].astype(np.int64)
        Bp[:, d, d] -= 2 * sizes[:, d].astype(np.int64)
    N = X.sum(axis=1).astype(np.float64)
    E = r * (2 * N[:, None] + 2 * r - 8)
    E[:, 0] = 0
    return (Bp.reshape(n, M * M), sizes.astype(np.int64),
            np.rint(E).astype(np.int64), np.rint(r).astype(np.int64))


def _trispec_fp_full(X, k):
    """Two-prime random-weight fingerprint of full trispectrum tuple."""
    M = 1 << k
    n = len(X)
    H = np.array([[(-1.0) ** bin(c & a).count("1") for a in range(M)]
                  for c in range(M)])
    xhat = np.rint(X.astype(np.float64) @ H.T).astype(np.int64)
    idx = np.array([c ^ p ^ q for c in range(M) for p in range(M)
                    for q in range(M)])
    rng = np.random.default_rng(SEED + k)
    W = [rng.integers(0, P1, size=M ** 3), rng.integers(0, P2, size=M ** 3)]
    fps = [np.empty(n, dtype=np.uint64), np.empty(n, dtype=np.uint64)]
    chunk = 1024 if k == 4 else 8192
    for start in range(0, n, chunk):
        xh = xhat[start:start + chunk]
        A = (xh[:, :, None, None] * xh[:, None, :, None]
             * xh[:, None, None, :]).reshape(len(xh), M ** 3)
        T = A * xh[:, idx]
        for pi, p in enumerate((P1, P2)):
            fps[pi][start:start + chunk] = (
                (T % p) @ W[pi]) % p
    return fps


def stage_exact_binary(k):
    M = 1 << k
    masks = np.arange(1 << M, dtype=np.uint64)
    X, margins_pack, N, codes = _exact_binary_codes(masks, k)
    # verify codes vs exact Hist on samples + B' formula vs brute
    rng = random.Random(SEED + k)
    for _ in range(40):
        i = rng.randrange(len(masks))
        x = mask_to_x(int(masks[i]), k)
        assert margins_from_pack(margins_pack[i], k) == list(margins_of(x, k))
    Bp, sizes, E, r = _bprime_sizes_e(X, k)
    for _ in range(40):
        i = rng.randrange(len(masks))
        x = mask_to_x(int(masks[i]), k)
        L = light_layers(x, k)
        assert tuple(Bp[i]) == tuple(v for row in L["B"] for v in row)
        assert tuple(sizes[i]) == L["sizes"]
        assert tuple(E[i]) == L["E"]
    # exact Hist key ids
    hist_rows = np.hstack([margins_pack[:, None].astype(np.uint32), codes])
    _, hist_inverse, hist_counts = _unique_void(hist_rows)
    # exact B / sizes+E ids
    b_rows = np.hstack([margins_pack[:, None].astype(np.int64), Bp])
    _, b_inverse, _ = _unique_void(b_rows)
    se_rows = np.hstack([margins_pack[:, None].astype(np.int64), sizes, E])
    _, se_inverse, _ = _unique_void(se_rows)
    tri_fps = _trispec_fp_full(X, k)
    hist_key = hist_inverse.astype(np.uint64)
    near = {
        "sizes+E": se_inverse.astype(np.uint64),
        "B": b_inverse.astype(np.uint64),
        "trispec": mix_keys(margins_pack, tri_fps[0], tri_fps[1]),
        "B+trispec": mix_keys(b_inverse.astype(np.uint64),
                              tri_fps[0], tri_fps[1]),
    }
    decode = lambda i: mask_to_x(int(masks[i]), k)  # noqa: E731
    nohalf = np.ones(len(masks), dtype=bool)
    for i in range(k):
        mi = (margins_pack >> np.uint64(8 * i)) & np.uint64(0xFF)
        nohalf &= (2 * mi != N)
    out = {"k": k, "tables_total": int(len(masks)),
           "tables_no_half_margin": int(nohalf.sum()),
           "tables_with_half_margin": int((~nohalf).sum())}
    out["all_tables"] = analyze_pool(
        f"k{k}_binary_exhaustive_all", k, masks, decode, hist_key, near,
        exact_hist=True, example_keys=("B+trispec", "sizes+E"))
    out["no_half_margin"] = analyze_pool(
        f"k{k}_binary_exhaustive_nohalf", k, masks, decode, hist_key, near,
        subset_mask=nohalf, exact_hist=True,
        example_keys=("B+trispec", "sizes+E", "B", "trispec"))
    # Flip analysis of ALL duplicate (margins,Hist) groups in full domain
    dup_groups = flip_only = nonflip = 0
    nonflip_examples = []
    if np.any(hist_counts > 1):
        for grp in _dup_group_index_lists(hist_inverse, hist_counts):
            dup_groups += 1
            ms = [int(masks[i]) for i in grp]
            if all(flip_equivalent(mask_to_x(ms[0], k), mask_to_x(m, k), k)
                   for m in ms[1:]):
                flip_only += 1
            else:
                nonflip += 1
                if len(nonflip_examples) < 5:
                    nonflip_examples.append(
                        {"masks": ms,
                         "x": mask_to_x(ms[0], k),
                         "y": mask_to_x(ms[1], k),
                         "layer_equalities": layer_equalities(
                             mask_to_x(ms[0], k), mask_to_x(ms[1], k), k)})
    out["duplicate_hist_groups_all"] = {
        "groups": int(dup_groups), "all_flip_equivalent": int(flip_only),
        "not_flip_equivalent": int(nonflip),
        "nonflip_examples": nonflip_examples}
    out["collisions"] = (out["all_tables"]["collisions"]
                         + out["no_half_margin"]["collisions"])
    log(f"k{k} exact binary: total={len(masks)} nohalf={int(nohalf.sum())} "
        f"dup_hist_groups_all={dup_groups} flip_only={flip_only} "
        f"nonflip={nonflip}")
    return out


def _half_masks_by_popcount():
    masks = np.arange(1 << 16, dtype=np.uint64)
    pop = np.array([bin(int(m)).count("1") for m in masks])
    return [masks[pop == i] for i in range(17)]


def stage_k5_subsets():
    k = 5
    half = _half_masks_by_popcount()
    parts = []
    counts = {}
    for N in range(0, 9):
        cnt = 0
        for i in range(max(0, N - 16), min(16, N) + 1):
            A, B = half[i], half[N - i]
            for s in range(0, len(A), 512):
                blk = A[s:s + 512]
                parts.append((blk[:, None] | (B[None, :] << np.uint64(16))
                              ).ravel())
                cnt += len(blk) * len(B)
        counts[str(N)] = int(cnt)
        assert cnt == math.comb(32, N)
    masks = np.concatenate(parts)
    del parts
    all_masks = np.empty(2 * len(masks), dtype=np.uint64)
    all_masks[:len(masks)] = masks
    all_masks[len(masks):] = masks ^ np.uint64(0xFFFFFFFF)
    n_le8 = len(masks)
    del masks
    assert len(np.unique(all_masks)) == len(all_masks)
    t0 = time.time()
    recs = run_masks(all_masks, k)
    hash_secs = time.time() - t0
    keys = binary_pool_keys(recs)
    nohalf = nohalf_mask_from_records(recs, k)
    del recs
    import gc; gc.collect()
    decode = lambda i: mask_to_x(int(all_masks[i]), k)  # noqa: E731
    out = {"k": k, "subset_counts_by_N_le8": counts,
           "tables_le8": int(n_le8),
           "tables_with_complements_ge24": int(len(all_masks)),
           "tables_no_half_margin": int(nohalf.sum()),
           "c_hash_seconds": round(hash_secs, 2)}
    out["no_half_margin"] = analyze_pool(
        "k5_binary_subsets_le8_complements_nohalf", k, all_masks, decode,
        keys["hist"], {kk: keys[kk] for kk in ("sizes+E", "B", "B+trispec")},
        subset_mask=nohalf, example_keys=("B+trispec", "sizes+E"))
    out["collisions"] = out["no_half_margin"]["collisions"]
    return out


def _half_groups_k5():
    """Groups of subsets of patterns 0..15 by (size, margins0..3)."""
    masks = np.arange(1 << 16, dtype=np.uint64)
    bits = ((masks[:, None] >> np.arange(16, dtype=np.uint64)[None, :])
            & np.uint64(1)).astype(np.int64)
    coord = np.array([[(a >> i) & 1 for i in range(4)] for a in range(16)],
                     dtype=np.int64)
    marg = bits @ coord
    size = bits.sum(axis=1)
    groups = {}
    for idx in range(len(masks)):
        key = (int(size[idx]), tuple(int(v) for v in marg[idx]))
        groups.setdefault(key, []).append(int(masks[idx]))
    return {key: np.array(v, dtype=np.uint64) for key, v in groups.items()}


def stage_k5_margin_vectors(budget=7_000_000):
    """Exhaustive binary k=5 tables for balanced margin vectors.

    Theory arm: a binary Hist collision requires at least two bad
    coordinates |N-2 s_i|=2 (hence N even), so candidates are even-N
    sorted margin patterns with >=2 bad coordinates, prioritised by
    bad-coordinate count (all-bad patterns s_i=(N+-2)/2 first), then
    max deviation from N/2.  One sorted representative per
    coordinate-permutation orbit.
    """
    k = 5
    groups = _half_groups_k5()
    by_size = collections.defaultdict(list)
    for (size, marg), arr in groups.items():
        by_size[size].append((marg, arr))
    candidates = []
    for N in range(10, 23, 2):
        lo = max(0, N // 2 - 3)
        hi = min(N, N // 2 + 3)
        vals = [v for v in range(lo, hi + 1) if 2 * v != N]
        for m in itertools.combinations_with_replacement(vals, 5):
            bad = sum(1 for v in m if abs(N - 2 * v) == 2)
            if bad < 2:
                continue
            if abs(sum(m) - 2.5 * N) > 6:
                continue
            s2, s1 = m[4], N - m[4]
            if s1 < 0 or s1 > 16 or s2 > 16:
                continue
            cnt = 0
            for marg, arr in by_size[s1]:
                comp = tuple(m[i] - marg[i] for i in range(4))
                other = groups.get((s2, comp))
                if other is not None:
                    cnt += len(arr) * len(other)
            if cnt >= 1000:
                dev = max(abs(v - N / 2) for v in m)
                candidates.append({"N": N, "margins": list(m),
                                   "tables": int(cnt), "bad_coords": bad,
                                   "max_dev": dev,
                                   "sum_dev": abs(sum(m) - 2.5 * N)})
    candidates.sort(key=lambda c: (-c["bad_coords"], c["max_dev"],
                                   c["sum_dev"], -c["tables"]))
    selected, total = [], 0
    for c in candidates:
        if total + c["tables"] <= budget:
            selected.append(c)
            total += c["tables"]
    selected.sort(key=lambda c: (c["N"], c["margins"]))
    log(f"k5 margin vectors: candidates={len(candidates)} "
        f"selected={len(selected)} total_tables={total}")
    for c in selected:
        log("   ", c)
    # generate masks
    parts = []
    for c in selected:
        m, N = c["margins"], c["N"]
        s2, s1 = m[4], N - m[4]
        cnt = 0
        for marg, arr in by_size[s1]:
            comp = tuple(m[i] - marg[i] for i in range(4))
            other = groups.get((s2, comp))
            if other is None:
                continue
            for s in range(0, len(arr), 512):
                blk = arr[s:s + 512]
                parts.append((blk[:, None]
                              | (other[None, :] << np.uint64(16))).ravel())
                cnt += len(blk) * len(other)
        assert cnt == c["tables"], (c, cnt)
    masks = np.concatenate(parts) if parts else np.empty(0, dtype=np.uint64)
    assert len(masks) == total
    # masks may repeat across different margin patterns? No: margins differ
    # or N differs, so a mask belongs to exactly one selected pattern.
    assert len(np.unique(masks)) == len(masks)
    t0 = time.time()
    recs = run_masks(masks, k)
    hash_secs = time.time() - t0
    # verify margins of generated tables match selected patterns (sampled
    # by construction blocks are contiguous; check all packs are in set)
    expected_packs = {sum(v << (8 * i) for i, v in enumerate(c["margins"]))
                      for c in selected}
    assert set(recs["margins_pack"].tolist()) <= expected_packs
    assert np.all(nohalf_mask_from_records(recs, k))
    keys = binary_pool_keys(recs)
    del recs
    import gc; gc.collect()
    decode = lambda i: mask_to_x(int(masks[i]), k)  # noqa: E731
    out = {"k": k, "candidate_patterns_considered": len(candidates),
           "selected_patterns": selected,
           "total_tables": int(total), "c_hash_seconds": round(hash_secs, 2),
           "note": "one sorted representative per coordinate-permutation "
                   "orbit of margin vectors; collision existence is "
                   "permutation-invariant"}
    out["pool"] = analyze_pool(
        "k5_binary_balanced_margin_vectors", k, masks, decode, keys["hist"],
        {kk: keys[kk] for kk in ("sizes+E", "B", "B+trispec")},
        example_keys=("B+trispec", "sizes+E"))
    out["collisions"] = out["pool"]["collisions"]
    return out


def _pack_bits(bits):
    """bits (n,M) 0/1 -> uint64 masks."""
    n, M = bits.shape
    masks = np.zeros(n, dtype=np.uint64)
    for a in range(M):
        masks |= bits[:, a].astype(np.uint64) << np.uint64(a)
    return masks


def _random_binary_masks(rng_np, k, N, count):
    M = 1 << k
    order = np.argsort(rng_np.random((count, M)), axis=1)[:, :N]
    bits = np.zeros((count, M), dtype=np.uint8)
    np.put_along_axis(bits, order, 1, axis=1)
    return _pack_bits(bits)


def _poly_masks(rng_np, k, degree, count, exhaustive=False):
    """Indicator masks of GF(2) polynomial functions of given degree."""
    M = 1 << k
    feats = []
    for d in range(degree + 1):
        for comb in itertools.combinations(range(k), d):
            feats.append(comb)
    Phi = np.zeros((M, len(feats)), dtype=np.int64)
    for a in range(M):
        for j, comb in enumerate(feats):
            Phi[a, j] = int(all((a >> i) & 1 for i in comb)) if comb else 1
    if exhaustive:
        assert count == (1 << len(feats))
        params = ((np.arange(count, dtype=np.uint64)[:, None]
                   >> np.arange(len(feats), dtype=np.uint64)[None, :])
                  & np.uint64(1)).astype(np.int64)
    else:
        params = rng_np.integers(0, 2, size=(count, len(feats)))
    bits = (params @ Phi.T) % 2
    return _pack_bits(bits.astype(np.uint8))


def _structured_masks_k5(rng):
    sources = {}
    rng_np = np.random.default_rng(SEED + 55)
    sources["quadratic_exhaustive"] = _poly_masks(rng_np, 5, 2, 65536,
                                                  exhaustive=True)
    sources["cubic_random"] = _poly_masks(rng_np, 5, 3, 100000)
    # products U x V, U subset F2^2, V subset F2^3 (exhaustive pairs)
    prod = []
    for um in range(16):
        for vm in range(256):
            mask = 0
            for a in range(4):
                if (um >> a) & 1:
                    for b in range(8):
                        if (vm >> b) & 1:
                            mask |= 1 << (a | (b << 2))
            prod.append(mask)
    sources["product_2x3_exhaustive"] = np.array(prod, dtype=np.uint64)
    # affine subspace unions
    aff = []
    for _ in range(20000):
        mask = 0
        for _u in range(rng.choice([2, 2, 3])):
            dim = rng.choice([2, 3])
            basis = []
            while len(basis) < dim:
                v = rng.randrange(32)
                if v and all(v != b for b in basis):
                    basis.append(v)
            offset = rng.randrange(32)
            for combo in range(1 << dim):
                p = offset
                for i in range(dim):
                    if (combo >> i) & 1:
                        p ^= basis[i]
                mask |= 1 << p
        aff.append(mask)
    sources["affine_unions"] = np.array(aff, dtype=np.uint64)
    # thresholds
    W = rng_np.integers(-3, 4, size=(20000, 5))
    patterns = np.array([[(a >> i) & 1 for i in range(5)] for a in range(32)])
    scores = W @ patterns.T
    thr = np.array([rng_np.integers(scores[i].min(), scores[i].max() + 1)
                    for i in range(20000)])
    sources["thresholds"] = _pack_bits((scores >= thr[:, None]).astype(np.uint8))
    # subcube unions
    sub = []
    for _ in range(20000):
        mask = 0
        for _u in range(rng.choice([2, 3])):
            fixed = {}
            for i in range(5):
                if rng.random() < 0.5:
                    fixed[i] = rng.randrange(2)
            for a in range(32):
                if all(((a >> i) & 1) == v for i, v in fixed.items()):
                    mask |= 1 << a
        sub.append(mask)
    sources["subcube_unions"] = np.array(sub, dtype=np.uint64)
    return sources


def _analyze_binary_masks(name, k, masks, source_counts=None):
    masks = np.asarray(masks, dtype=np.uint64)
    uniq_masks, first_idx = np.unique(masks, return_index=True)
    recs = run_masks(uniq_masks, k)
    nohalf = nohalf_mask_from_records(recs, k)
    keys = binary_pool_keys(recs)
    decode = lambda i: mask_to_x(int(uniq_masks[i]), k)  # noqa: E731
    out = {"k": k, "tables_generated": int(len(masks)),
           "distinct_tables": int(len(uniq_masks)),
           "tables_no_half_margin": int(nohalf.sum()),
           "source_counts": source_counts or {}}
    out["no_half_margin"] = analyze_pool(
        name + "_nohalf", k, uniq_masks, decode, keys["hist"],
        {kk: keys[kk] for kk in ("sizes+E", "B", "B+trispec")},
        subset_mask=nohalf, example_keys=("B+trispec", "sizes+E"))
    # near-half subset: theory arm requires >=2 bad coords |N-2 s_i|=2
    bad = np.zeros(len(uniq_masks), dtype=np.int64)
    for i in range(k):
        mi = (recs["margins_pack"] >> np.uint64(8 * i)) & np.uint64(0xFF)
        bad += (np.abs(recs["N"].astype(np.int64)
                       - 2 * mi.astype(np.int64)) == 2)
    near = nohalf & (recs["N"] % 2 == 0) & (bad >= 2)
    out["tables_near_half_ge2_bad"] = int(near.sum())
    out["tables_all_bad"] = int((near & (bad == k)).sum())
    if near.sum() > 0:
        out["near_half"] = analyze_pool(
            name + "_nearhalf", k, uniq_masks, decode, keys["hist"],
            {kk: keys[kk] for kk in ("sizes+E", "B", "B+trispec")},
            subset_mask=near, example_keys=("B+trispec",))
    out["collisions"] = out["no_half_margin"]["collisions"]
    return out


def stage_random_structured():
    rng = random.Random(SEED + 7)
    rng_np = np.random.default_rng(SEED + 7)
    out = {"collisions": []}
    # k5 random subsets
    parts, src = [], {}
    for N in (10, 12, 14, 16, 18, 20):
        m = _random_binary_masks(rng_np, 5, N, 40000)
        parts.append(m)
        src[f"N{N}"] = int(len(m))
    out["k5_random"] = _analyze_binary_masks(
        "k5_binary_random", 5, np.concatenate(parts), src)
    # k5 structured
    sources = _structured_masks_k5(rng)
    src = {name: int(len(m)) for name, m in sources.items()}
    out["k5_structured"] = _analyze_binary_masks(
        "k5_binary_structured", 5,
        np.concatenate(list(sources.values())), src)
    # k6 random + quadratic random (bonus)
    parts, src = [], {}
    for N in (16, 20, 24, 28, 32):
        m = _random_binary_masks(rng_np, 6, N, 20000)
        parts.append(m)
        src[f"N{N}"] = int(len(m))
    out["k6_random"] = _analyze_binary_masks(
        "k6_binary_random", 6, np.concatenate(parts), src)
    quad6 = _poly_masks(rng_np, 6, 2, 50000)
    out["k6_quadratic_random"] = _analyze_binary_masks(
        "k6_binary_quadratic_random", 6, quad6, {"quadratic_random": 50000})
    for key in ("k5_random", "k5_structured", "k6_random",
                "k6_quadratic_random"):
        out["collisions"] += out[key]["collisions"]
    return out


def _fwht_matrix(k):
    M = 1 << k
    return np.array([[(-1) ** bin(c & a).count("1") for a in range(M)]
                     for c in range(M)], dtype=np.int64)


def _pair_batch_analysis(pairs, source):
    """pairs: list of (k, mask_x, mask_y) binary.  Exact-verify Hist-equal
    and B+trispec-equal pairs; return summary + collisions + examples."""
    out = {"pairs_tested": len(pairs), "collisions": [],
           "hist_equal_pairs": 0, "b_trispec_equal_hist_diff_pairs": 0,
           "examples": []}
    by_k = collections.defaultdict(list)
    for idx, (k, mx, my) in enumerate(pairs):
        by_k[k].append(idx)
    for k, idxs in by_k.items():
        masks = []
        for i in idxs:
            masks += [pairs[i][1], pairs[i][2]]
        recs = run_masks(np.array(masks, dtype=np.uint64), k)
        for j, i in enumerate(idxs):
            hx = (int(recs["h1"][2 * j]), int(recs["h2"][2 * j]))
            hy = (int(recs["h1"][2 * j + 1]), int(recs["h2"][2 * j + 1]))
            bx = int(recs["btrihash"][2 * j])
            by = int(recs["btrihash"][2 * j + 1])
            if hx == hy or bx == by:
                x = mask_to_x(pairs[i][1], k)
                y = mask_to_x(pairs[i][2], k)
                eq = layer_equalities(x, y, k)
                if eq["hist"] and not eq["flip_equivalent"] \
                        and eq["margins_equal"] and not eq["x_equals_y"]:
                    out["hist_equal_pairs"] += 1
                    out["collisions"].append(
                        {"x": x, "y": y, "k": k, "source": source,
                         "layer_equalities": eq})
                elif eq["B"] and eq["trispec"] and not eq["hist"] \
                        and not eq["flip_equivalent"]:
                    out["b_trispec_equal_hist_diff_pairs"] += 1
                    if len(out["examples"]) < 5:
                        out["examples"].append(
                            {"x": x, "y": y, "k": k,
                             "layer_equalities": eq})
    return out



def _targeted_signflip(k, base_masks, rng, max_bases, label, min_bad=2):
    """Flip subsets (size<=3) of eligible Fourier characters on near-half
    bases: chi in support, weight>=4, containing >=2 bad coordinates
    (theory-arm necessary conditions), chi not 0/unit.  Keep binary,
    same-margin partners."""
    M = 1 << k
    H = _fwht_matrix(k)
    pairs = []
    bases = subsets_tested = valid = capped = 0
    # subset index arrays over positions 0..35
    subset_idx = []
    for r in (1, 2, 3):
        subset_idx += [np.array(c, dtype=int)
                       for c in itertools.combinations(range(36), r)]
    for mask in base_masks:
        if bases >= max_bases:
            break
        x = mask_to_x(int(mask), k)
        N = sum(x)
        marg = margins_of(x, k)
        bad = [i for i in range(k) if abs(N - 2 * marg[i]) == 2]
        if N % 2 == 1 or len(bad) < min_bad or not is_no_half(x, k):
            continue
        bases += 1
        xhat = H @ np.array(x, dtype=np.int64)
        units = {0} | {1 << i for i in range(k)}
        eligible = [c for c in range(M)
                    if xhat[c] != 0 and c not in units
                    and bin(c).count("1") >= 4
                    and sum(1 for i in bad if (c >> i) & 1) >= 2]
        if len(eligible) > 36:
            capped += 1
            eligible = sorted(rng.sample(eligible, 36))
        if not eligible:
            continue
        eligible = np.array(eligible, dtype=int)
        seen_y = set()
        for r in (1, 2, 3):
            ss = [sub for sub in subset_idx
                  if len(sub) == r and sub.max() < len(eligible)]
            if not ss:
                continue
            chi = eligible[np.array(ss)]
            subsets_tested += len(ss)
            Yhat = np.tile(xhat, (len(ss), 1))
            for j in range(r):
                Yhat[np.arange(len(ss)), chi[:, j]] *= -1
            Ynum = Yhat @ H.T
            ok = np.all((Ynum == 0) | (Ynum == M), axis=1)
            for row in np.flatnonzero(ok):
                ymask = int(_pack_bits(
                    (Ynum[row] == M).astype(np.uint8)[None, :])[0])
                if ymask == int(mask) or ymask in seen_y:
                    continue
                seen_y.add(ymask)
                valid += 1
                pairs.append((k, int(mask), ymask))
    return {"bases": bases, "eligible_chi_capped_bases": capped,
            "flip_subsets_tested": int(subsets_tested),
            "valid_binary_partners": int(valid),
            **_pair_batch_analysis(pairs, label)}


def stage_signflip():
    rng = random.Random(SEED + 11)
    rng_np = np.random.default_rng(SEED + 11)
    out = {"collisions": []}
    # --- binary bases: flip subsets (size<=3) of Fourier support ---
    pairs = []
    subsets_tested = valid_partners = bases = 0
    base_masks = []
    for N in (12, 16):
        base_masks += [int(m) for m in
                       _random_binary_masks(rng_np, 5, N, 100)]
    base_masks += [int(m) for m in _poly_masks(rng_np, 5, 2, 200)]
    # precompute subset index arrays over positions 0..26
    subset_idx = []
    for r in (1, 2, 3):
        subset_idx += [list(c) for c in itertools.combinations(range(27), r)]
    subset_idx = [np.array(s, dtype=int) for s in subset_idx]
    H5 = _fwht_matrix(5)
    for mask in base_masks:
        x = np.array(mask_to_x(mask, 5), dtype=np.int64)
        if not is_no_half(x.tolist(), 5):
            continue
        bases += 1
        xhat = H5 @ x
        units = {0, 1, 2, 4, 8, 16}
        flippable = np.array([c for c in range(32)
                              if xhat[c] != 0 and c not in units], dtype=int)
        if len(flippable) == 0:
            continue
        subs = [s for s in subset_idx if len(s) == 0 or s.max() < len(flippable)]
        # batch in blocks by subset size
        seen_y = set()
        for r in (1, 2, 3):
            ss = [s for s in subs if len(s) == r]
            if not ss:
                continue
            Sidx = np.array(ss)                     # (S,r) positions
            chi = flippable[Sidx]                   # (S,r) characters
            subsets_tested += len(ss)
            Yhat = np.tile(xhat, (len(ss), 1))
            for j in range(r):
                Yhat[np.arange(len(ss)), chi[:, j]] *= -1
            Ynum = Yhat @ H5.T                      # = 32*y
            ok = np.all((Ynum == 0) | (Ynum == 32), axis=1)
            for row in np.flatnonzero(ok):
                ymask = _pack_bits((Ynum[row] == 32).astype(np.uint8)[None, :])[0]
                ymask = int(ymask)
                if ymask == mask or ymask in seen_y:
                    continue
                seen_y.add(ymask)
                valid_partners += 1
                pairs.append((5, mask, ymask))
    # quadratic-phase sign flips on k6 quadratic bases
    pairs6 = []
    subsets6 = valid6 = bases6 = 0
    H6 = _fwht_matrix(6)
    quad6 = [int(m) for m in _poly_masks(rng_np, 6, 2, 50)]
    # phase functions sigma(chi)=(-1)^{Q(chi)+l.chi}: sample Q,l
    phase_masks = _poly_masks(rng_np, 6, 2, 200)  # bit chi = Q(chi)+l.chi+c
    for mask in quad6:
        x = np.array(mask_to_x(mask, 6), dtype=np.int64)
        if not is_no_half(x.tolist(), 6):
            continue
        bases6 += 1
        xhat = H6 @ x
        seen_y = set()
        for pm in phase_masks:
            subsets6 += 1
            sigma = np.array([1 if ((int(pm) >> c) & 1) == 0 else -1
                              for c in range(64)], dtype=np.int64)
            # keep N/margins: require sigma(0)=sigma(e_i)=1 where xhat!=0;
            # otherwise partner margins differ -> skip as not same-margin
            if any(sigma[c] != 1 for c in (0, 1, 2, 4, 8, 16, 32)
                   if xhat[c] != 0):
                continue
            ynum = (sigma * xhat) @ H6.T
            if np.all((ynum == 0) | (ynum == 64)):
                ymask = int(_pack_bits((ynum == 64).astype(np.uint8)[None, :])[0])
                if ymask != mask and ymask not in seen_y:
                    seen_y.add(ymask)
                    valid6 += 1
                    pairs6.append((6, mask, ymask))
    out["binary_k5_support_flips"] = {
        "bases": bases, "flip_subsets_tested": int(subsets_tested),
        "valid_binary_partners": int(valid_partners),
        **_pair_batch_analysis(pairs, "signflip_binary_k5")}
    out["binary_k6_quadratic_phase_flips"] = {
        "bases": bases6, "phase_functions_tested_per_base_pool": int(subsets6),
        "valid_binary_partners": int(valid6),
        **_pair_batch_analysis(pairs6, "signflip_binary_k6")}
    # --- non-binary character-sum sign flips (sanity / CE2 family) ---
    nb_pairs = []
    nb_tested = nb_valid = nb_bases = 0
    examples = []
    for k in (3, 4, 5):
        M = 1 << k
        H = _fwht_matrix(k)
        bases_x = []
        # symmetric CE2 family: x_a = alpha + beta*(k-2|a|) + gamma*(-1)^|a|
        for alpha in range(0, 14):
            for beta in (-2, -1, 1, 2):
                for gamma in (-3, -2, -1, 1, 2, 3):
                    x = [alpha + beta * (k - 2 * bin(a).count("1"))
                         + gamma * ((-1) ** bin(a).count("1"))
                         for a in range(M)]
                    if min(x) >= 0 and max(x) >= 2 and is_no_half(x, k):
                        bases_x.append(x)
        # random few-character sums
        for _ in range(300):
            r = rng.choice([2, 3])
            us = rng.sample(range(1, M), r)
            coeffs = [rng.choice([-2, -1, 1, 2]) for _ in range(r)]
            c0 = rng.randrange(0, 8)
            x = [c0 + sum(coeffs[j] * ((-1) ** bin(us[j] & a).count("1"))
                          for j in range(r)) for a in range(M)]
            if min(x) >= 0 and max(x) >= 2 and is_no_half(x, k):
                bases_x.append(x)
        seen_base = set()
        for x in bases_x:
            if tuple(x) in seen_base:
                continue
            seen_base.add(tuple(x))
            nb_bases += 1
            xhat = H @ np.array(x, dtype=np.int64)
            units = {0} | {1 << i for i in range(k)}
            flippable = [c for c in range(M)
                         if xhat[c] != 0 and c not in units]
            seen_y = set()
            for r in range(1, len(flippable) + 1):
                for sub in itertools.combinations(flippable, r):
                    nb_tested += 1
                    yhat = xhat.copy()
                    for c in sub:
                        yhat[c] *= -1
                    ynum = yhat @ H.T
                    if np.any(ynum % M != 0):
                        continue
                    y = (ynum // M).tolist()
                    if min(y) < 0 or y == x or tuple(y) in seen_y:
                        continue
                    seen_y.add(tuple(y))
                    nb_valid += 1
                    nb_pairs.append((k, x, y))
    # exact-check non-binary pairs (Hist must separate unless flip-equiv,
    # by recovery theorem since max>=2 on at least... check both)
    nb_hist_equal = nb_b_tri_equal = 0
    for k, x, y in nb_pairs:
        eq = layer_equalities(x, y, k)
        if eq["hist"] and not eq["flip_equivalent"]:
            nb_hist_equal += 1
            out["collisions"].append({"x": x, "y": y, "k": k,
                                      "source": "signflip_nonbinary",
                                      "layer_equalities": eq})
        elif eq["B"] and eq["trispec"] and not eq["hist"] \
                and not eq["flip_equivalent"]:
            nb_b_tri_equal += 1
            if len(examples) < 5:
                examples.append({"x": x, "y": y, "k": k,
                                 "layer_equalities": eq})
    out["nonbinary_character_sum_flips"] = {
        "bases": nb_bases, "flip_subsets_tested": int(nb_tested),
        "valid_partners": int(nb_valid),
        "hist_equal_nonflip_pairs": int(nb_hist_equal),
        "b_trispec_equal_hist_diff_pairs": int(nb_b_tri_equal),
        "examples": examples}
    # targeted near-half bases
    cand5 = _random_binary_masks(rng_np, 5, 16, 30000)
    out["targeted_k5_all_bad"] = _targeted_signflip(
        5, [int(m) for m in cand5], rng, 200, "signflip_targeted_k5",
        min_bad=5)
    cand6 = np.concatenate([_poly_masks(rng_np, 6, 2, 20000),
                            _random_binary_masks(rng_np, 6, 24, 20000),
                            _random_binary_masks(rng_np, 6, 28, 20000)])
    out["targeted_k6_near_half"] = _targeted_signflip(
        6, [int(m) for m in cand6], rng, 150, "signflip_targeted_k6")
    out["collisions"] += (out["binary_k5_support_flips"]["collisions"]
                          + out["binary_k6_quadratic_phase_flips"]["collisions"]
                          + out["targeted_k5_all_bad"]["collisions"]
                          + out["targeted_k6_near_half"]["collisions"])
    log("signflip:", {kk: {a: b for a, b in vv.items()
                           if a not in ("examples", "collisions")}
                      for kk, vv in out.items() if isinstance(vv, dict)})
    return out


def stage_switching():
    rng = random.Random(SEED + 13)
    rng_np = np.random.default_rng(SEED + 13)
    out = {"collisions": []}
    # --- margin-preserving d-pair swaps (binary k5) ---
    pairs = []
    seeds = d_tried = partners = 0
    seed_masks = []
    for N in (12, 14, 16):
        seed_masks += [int(m) for m in _random_binary_masks(rng_np, 5, N, 70)]
    for mask in seed_masks:
        x = mask_to_x(mask, 5)
        if not is_no_half(x, 5):
            continue
        seeds += 1
        for d in rng.sample(range(1, 32), 8):
            d_tried += 1
            pair_list = []
            for t in range(32):
                if t < (t ^ d) and x[t] != x[t ^ d]:
                    old, new = (t, t ^ d) if x[t] else (t ^ d, t)
                    delta = tuple(((new >> i) & 1) - ((old >> i) & 1)
                                  for i in range(5))
                    pair_list.append((old, new, delta))
            # subset sums over delta vectors (vectorized doubling)
            sums = np.zeros((1, 5), dtype=np.int64)
            for old, new_, delta in pair_list:
                sums = np.vstack([sums, sums + np.array(delta, dtype=np.int64)])
            zero_subs = np.flatnonzero(np.all(sums == 0, axis=1)).tolist()
            found = 0
            for sub in zero_subs:
                if sub == 0 or found >= 5:
                    continue
                ymask = mask
                for pi, (old, new, delta) in enumerate(pair_list):
                    if (sub >> pi) & 1:
                        ymask ^= (1 << old) | (1 << new)
                if ymask == mask:
                    continue
                if flip_equivalent(x, mask_to_x(ymask, 5), 5):
                    continue
                partners += 1
                found += 1
                pairs.append((5, mask, ymask))
    out["d_pair_swaps"] = {"seeds": seeds, "d_values_tried": d_tried,
                           "margin_preserving_partners": partners,
                           **_pair_batch_analysis(pairs, "switching_d_pair")}
    # --- affine / halfspace / cell switching ---
    pairs2 = []
    tested = passed = 0
    for mask in seed_masks[:120]:
        x = mask_to_x(mask, 5)
        if not is_no_half(x, 5):
            continue
        switch_sets = []
        for u in range(1, 32, 3):  # halfspaces {a: <u,a>=0}
            switch_sets.append(sum(1 << a for a in range(32)
                                   if bin(u & a).count("1") % 2 == 0))
        for _ in range(10):  # affine planes
            basis = [rng.randrange(1, 32), rng.randrange(1, 32)]
            offset = rng.randrange(32)
            sm = 0
            for combo in range(4):
                p = offset ^ (basis[0] if combo & 1 else 0) \
                    ^ (basis[1] if combo & 2 else 0)
                sm |= 1 << p
            switch_sets.append(sm)
        for cell in range(4):  # complement within a 2-bit cell
            switch_sets.append(sum(1 << a for a in range(32)
                                   if (a & 3) == cell))
        for sm in switch_sets:
            tested += 1
            ymask = mask ^ sm
            y = mask_to_x(ymask, 5)
            if margins_of(y, 5) == margins_of(x, 5) and is_no_half(y, 5) \
                    and ymask != mask \
                    and not flip_equivalent(x, y, 5):
                passed += 1
                pairs2.append((5, mask, ymask))
    out["set_switching"] = {"switch_sets_tested": tested,
                            "margin_preserving_partners": passed,
                            **_pair_batch_analysis(pairs2, "switching_set")}
    # --- padding / embedding / product transforms of near-miss pairs ---
    base_pairs = [
        (4, [2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 2, 0, 2, 1, 0],
         [2, 0, 0, 1, 0, 0, 0, 0, 1, 2, 1, 2, 1, 2, 0, 0]),
        (3, [4, 2, 2, 2, 2, 2, 2, 0], [3, 3, 3, 1, 3, 1, 1, 1]),
    ]
    # add binary near-miss pairs from d-pair swaps if any B+trispec-equal
    for ex in out["d_pair_swaps"].get("examples", []):
        base_pairs.append((ex["k"], ex["x"], ex["y"]))
    transforms_tested = transforms_hist_equal = 0
    transform_examples = []
    for k, x, y in base_pairs:
        M = 1 << k
        variants = []
        for t in (1, 2, 3):
            variants.append((f"pad{t}", k, [v + t for v in x],
                             [v + t for v in y]))
        # embeddings into k+1: zero layer / translate layer / complement layer
        variants.append(("embed_zero", k + 1, x + [0] * M, y + [0] * M))
        for s in (1, 3):
            variants.append((f"embed_translate{s}", k + 1,
                             x + translate_x(x, s), y + translate_x(y, s)))
        cmax = max(max(x), max(y))
        variants.append(("embed_complement", k + 1,
                         x + [cmax - v for v in x],
                         y + [cmax - v for v in y]))
        # product with z on 2 extra coordinates
        for z in ([1, 0, 1, 1], [2, 1, 0, 1], [1, 2, 1, 0]):
            variants.append((f"product{z}", k + 2,
                             [x[a] * z[b] for b in range(4) for a in range(M)],
                             [y[a] * z[b] for b in range(4) for a in range(M)]))
        for name, kk, xx, yy in variants:
            transforms_tested += 1
            eq = layer_equalities(xx, yy, kk)
            if eq["hist"] and not eq["flip_equivalent"] \
                    and eq["margins_equal"] and not eq["x_equals_y"] \
                    and is_no_half(xx, kk):
                transforms_hist_equal += 1
                out["collisions"].append(
                    {"x": xx, "y": yy, "k": kk,
                     "source": f"transform_{name}",
                     "layer_equalities": eq})
            elif len(transform_examples) < 3 and eq["B"] and eq["trispec"] \
                    and not eq["hist"]:
                transform_examples.append(
                    {"transform": name, "k": kk, "x": xx, "y": yy,
                     "layer_equalities": eq})
    out["transforms"] = {"base_pairs": len(base_pairs),
                         "transforms_tested": transforms_tested,
                         "hist_equal_nonflip": transforms_hist_equal,
                         "b_trispec_equal_examples": transform_examples}
    out["collisions"] += (out["d_pair_swaps"]["collisions"]
                          + out["set_switching"]["collisions"])
    log("switching:", {kk: {a: b for a, b in vv.items()
                            if a not in ("examples", "collisions",
                                         "b_trispec_equal_examples")}
                       for kk, vv in out.items() if isinstance(vv, dict)})
    return out


STAGES = {
    "sanity": stage_sanity,
    "k3_binary": lambda: stage_exact_binary(3),
    "k4_binary": lambda: stage_exact_binary(4),
    "k5_subsets": stage_k5_subsets,
    "k5_margin_vectors": stage_k5_margin_vectors,
    "random_structured": stage_random_structured,
    "signflip": stage_signflip,
    "switching": stage_switching,
}


def main():
    global RESULTS
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fresh = "--fresh" in sys.argv
    if RESULTS_PATH.exists() and not fresh:
        RESULTS = json.loads(RESULTS_PATH.read_text())
    else:
        RESULTS = {"mission": "018 arms A/B partition+sparse-Fourier",
                   "seed": SEED, "stages": {}}
    RESULTS.setdefault("stages", {})
    todo = args or list(STAGES)
    for name in todo:
        t0 = time.time()
        log(f"=== stage {name} ===")
        result = STAGES[name]()
        result["runtime_seconds"] = round(time.time() - t0, 2)
        RESULTS["stages"][name] = result
        # aggregate collisions
        all_coll = []
        for st in RESULTS["stages"].values():
            all_coll += st.get("collisions", [])
        RESULTS["all_verified_hist_collisions"] = all_coll
        RESULTS["total_verified_hist_collisions"] = len(all_coll)
        save_results()
        log(f"=== stage {name} done in {result['runtime_seconds']}s; "
            f"total collisions so far: {len(all_coll)} ===")
    log("results:", RESULTS_PATH)


if __name__ == "__main__":
    main()
