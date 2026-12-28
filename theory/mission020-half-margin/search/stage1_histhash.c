/* Mission 020 stage1 helper: Hist multiset sketch-hash for candidates.
 * Reads uint32 masks (support S in {0..31}) stdin binary, mode argv[1]:
 * 0 => x=S, 1 => x=complement(S). Writes (h1,h2,mask,pad) records.
 * Per ordered root pair a!=b, d=a^b, v(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d],
 * linear sketches H_t(a,b)=sum_e (v(e)+2) P_t^e
 *   = R_t[a]+R_t[b]-2-2 P_t^d+2 sum_e P_t^e, R_t[a]=sum_e x[a^e] P_t^e.
 * h = sum over ordered pairs of mix(H_1,H_2,d) (two mixes).
 * Hist-equal => (h1,h2) equal (deterministic function of Hist);
 * hash collisions only add exact Python checks, never false negatives.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#endif
static uint64_t mix64(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33; return x;
}
typedef struct { uint64_t h1, h2; uint32_t mask, pad; } Rec;
int main(int argc, char **argv) {
    int mode = argc > 1 ? atoi(argv[1]) : 0;
    const uint64_t P[2] = {0x9e3779b97f4a7c15ULL, 0xbf58476d1ce4e5b9ULL};
    uint64_t Ppow[2][32], Psum2[2];
    for (int t = 0; t < 2; t++) {
        uint64_t p = 1, s = 0;
        for (int e = 0; e < 32; e++) { Ppow[t][e] = p; s += p; p *= P[t]; }
        Psum2[t] = 2 * s - 2;
    }
    size_t cap = 1 << 20, n = 0;
    uint32_t *masks = malloc(cap * sizeof(uint32_t));
    size_t got;
    while ((got = fread(masks + n, sizeof(uint32_t), cap - n, stdin)) > 0) {
        n += got;
        if (n == cap) { cap *= 2; masks = realloc(masks, cap * sizeof(uint32_t)); }
    }
    Rec *out = malloc((n ? n : 1) * sizeof(Rec));
    #pragma omp parallel for schedule(dynamic, 8192)
    for (size_t idx = 0; idx < n; idx++) {
        uint32_t mask = masks[idx];
        int x[32], sup[32], ns = 0;
        for (int a = 0; a < 32; a++) {
            x[a] = ((mask >> a) & 1) ^ mode;
            if (x[a]) sup[ns++] = a;
        }
        uint64_t R[2][32];
        for (int t = 0; t < 2; t++)
            for (int a = 0; a < 32; a++) {
                uint64_t s = 0;
                for (int e = 0; e < 32; e++) if (x[a ^ e]) s += Ppow[t][e];
                R[t][a] = s;
            }
        uint64_t h1 = 0, h2 = 0;
        for (int i = 0; i < ns; i++) for (int j = 0; j < ns; j++) {
            if (i == j) continue;
            int a = sup[i], b = sup[j], d = a ^ b;
            uint64_t H1 = R[0][a] + R[0][b] + Psum2[0] - 2 * Ppow[0][d];
            uint64_t H2 = R[1][a] + R[1][b] + Psum2[1] - 2 * Ppow[1][d];
            h1 += mix64(H1 ^ (0x9e3779b97f4a7c15ULL * (uint64_t)(d + 1)));
            h2 += mix64(H2 + 0xbf58476d1ce4e5b9ULL * (uint64_t)(d + 7));
        }
        out[idx].h1 = h1; out[idx].h2 = h2; out[idx].mask = mask; out[idx].pad = 0;
    }
    fwrite(out, sizeof(Rec), n, stdout);
    return 0;
}
