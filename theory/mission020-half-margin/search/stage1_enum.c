/* Mission 020 stage1: enumerate canonical translate representatives
 * S subset {0..31}, |S|=M even, 0 in S, >=1 half margin (s_i=M/2),
 * canonical = minimal mask among translates {a^s: a in S}, s in S.
 * Emit records (hash64, mask32) bucketed by hash prefix to files.
 * hash = deterministic function of (|alpha|/2 nibbles, r_d/2 nibbles),
 * r_d = #{a in S: a^d in S} (even for d!=0). Hist equality (for x=S,
 * or x=complement of S when M!=16) implies equal (|alpha|, r), hence
 * equal hash: no false negatives. Exact check done in Python.
 * Usage: stage1_enum M outdir nbuckets(power of 2)
 * Prints: M enumerated half canonical records seconds
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#ifdef _OPENMP
#include <omp.h>
#endif

static uint32_t coord_mask[5];
static uint32_t trans_tab[32][4][256]; /* trans_tab[s][bytepos][byte] */

static uint64_t splitmix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

typedef struct { uint64_t p0, p1, ap; uint32_t mask; uint32_t pad; } Rec;

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: M outdir nbuckets\n"); return 2; }
    int M = atoi(argv[1]);
    const char *outdir = argv[2];
    int nbuckets = atoi(argv[3]);
    int bshift = 64;
    while ((1 << (64 - bshift)) < nbuckets) bshift--;
    /* bshift = 64-log2(nbuckets) */
    for (int i = 0; i < 5; i++) {
        uint32_t m = 0;
        for (int a = 0; a < 32; a++) if ((a >> i) & 1) m |= 1u << a;
        coord_mask[i] = m;
    }
    for (int s = 0; s < 32; s++)
        for (int bp = 0; bp < 4; bp++)
            for (int v = 0; v < 256; v++) {
                uint32_t m = 0;
                for (int b = 0; b < 8; b++)
                    if ((v >> b) & 1) m |= 1u << ((bp * 8 + b) ^ s);
                trans_tab[s][bp][v] = m;
            }
    double t0 = 0;
#ifdef _OPENMP
    t0 = omp_get_wtime();
#endif
    long long tot_enum = 0, tot_half = 0, tot_canon = 0;
    int nthreads = 1;
#ifdef _OPENMP
    nthreads = omp_get_max_threads();
#endif
    #pragma omp parallel reduction(+:tot_enum,tot_half,tot_canon)
    {
        int tid = 0;
#ifdef _OPENMP
        tid = omp_get_thread_num();
#endif
        FILE **bf = malloc(sizeof(FILE*) * nbuckets);
        for (int b = 0; b < nbuckets; b++) {
            char path[1024];
            snprintf(path, sizeof path, "%s/bucket_%d_t%d.bin", outdir, b, tid);
            bf[b] = fopen(path, "wb");
            if (!bf[b]) { perror(path); exit(1); }
            setvbuf(bf[b], NULL, _IOFBF, 1 << 18);
        }
        /* per-bucket record buffers */
        Rec *buf = malloc(sizeof(Rec) * nbuckets * 4096);
        int *bufn = calloc(nbuckets, sizeof(int));
        #pragma omp for schedule(dynamic, 4)
        for (int pattern = 0; pattern < 256; pattern++) {
            int j = __builtin_popcount((unsigned)pattern);
            int r = M - 1 - j; /* choose r from bits 9..31 (23 bits) */
            if (r < 0 || r > 23) continue;
            uint32_t base = 1u | ((uint32_t)pattern << 1);
            uint32_t g = (r == 0) ? 0 : ((1u << r) - 1);
            for (;;) {
                uint32_t mask = base | (g << 9);
                tot_enum++;
                /* margins / half */
                int alpha_abs[5]; int half = 0;
                for (int i = 0; i < 5; i++) {
                    int s = __builtin_popcount(mask & coord_mask[i]);
                    int al = M - 2 * s; if (al < 0) al = -al;
                    alpha_abs[i] = al;
                    if (al == 0) half = 1;
                }
                if (half) {
                    tot_half++;
                    /* support list */
                    int sup[32]; int ns = 0;
                    uint32_t mm = mask;
                    while (mm) { int a = __builtin_ctz(mm); sup[ns++] = a; mm &= mm - 1; }
                    /* canonical: mask <= translate by s for all s in S */
                    int canon = 1;
                    for (int t = 1; t < ns && canon; t++) {
                        int s = sup[t];
                        uint32_t tm = trans_tab[s][0][mask & 255]
                                    | trans_tab[s][1][(mask >> 8) & 255]
                                    | trans_tab[s][2][(mask >> 16) & 255]
                                    | trans_tab[s][3][(mask >> 24) & 255];
                        if (tm < mask) canon = 0;
                    }
                    if (canon) {
                        tot_canon++;
                        int rd[32] = {0};
                        for (int a = 0; a < ns; a++)
                            for (int b = a + 1; b < ns; b++)
                                rd[sup[a] ^ sup[b]] += 2;
                        uint64_t p0 = 0, p1 = 0, ap = 0;
                        for (int d = 1; d <= 16; d++)
                            p0 |= (uint64_t)(rd[d] / 2) << (4 * (d - 1));
                        for (int d = 17; d <= 31; d++)
                            p1 |= (uint64_t)(rd[d] / 2) << (4 * (d - 17));
                        for (int i = 0; i < 5; i++)
                            ap |= (uint64_t)(alpha_abs[i] / 2) << (4 * i);
                        uint64_t h = splitmix64(p0 ^ splitmix64(p1 + ap * 0x9e3779b97f4a7c15ULL));
                        int b = (nbuckets == 1) ? 0 : (int)(h >> bshift);
                        Rec *slot = &buf[b * 4096 + bufn[b]];
                        slot->p0 = p0; slot->p1 = p1; slot->ap = ap;
                        slot->mask = mask; slot->pad = 0;
                        if (++bufn[b] == 4096) {
                            fwrite(&buf[b * 4096], sizeof(Rec), 4096, bf[b]);
                            bufn[b] = 0;
                        }
                    }
                }
                if (r == 0) break;
                /* Gosper next combination in 23 bits */
                uint32_t c = g & (~g + 1u);
                uint32_t rr = g + c;
                if (rr >= (1u << 23) || rr == 0) break;
                g = (((rr ^ g) >> 2) / c) | rr;
            }
        }
        for (int b = 0; b < nbuckets; b++) {
            if (bufn[b]) fwrite(&buf[b * 4096], sizeof(Rec), bufn[b], bf[b]);
            fclose(bf[b]);
        }
        free(bf); free(buf); free(bufn);
    }
    double el = 0;
#ifdef _OPENMP
    el = omp_get_wtime() - t0;
#endif
    printf("M=%d enumerated=%lld half=%lld canonical=%lld threads=%d seconds=%.2f\n",
           M, tot_enum, tot_half, tot_canon, nthreads, el);
    return 0;
}
