/* Mission 019 Stage 3: exhaustive binary tables, fixed k,N.
 * Enumerate all C(2^k,N) subsets; filter locus (>=2 bad |N-2s_i|=2,
 * no half s_i=N/2); group in-locus tables by 64-bit hash of
 * (margins, xhat(chi)^2 for all chi) -- a necessary condition for Hist
 * equality (Hist => B => |xhat| equal). Groups of size>1 are written to
 * outfile for exact verification in Python (hash collisions only add
 * false candidates, verified away). Mode "count": count only.
 * Usage: stage3_exhaustive019 k N mode outfile
 * Prints: total in_locus groups candidate_tables
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int K, N, NCELL;
static uint64_t coord_lo[7], coord_hi[7];

static uint64_t splitmix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

typedef struct { uint64_t hash, lo, hi; } Rec;
static Rec *recs = NULL;
static size_t nrec = 0, caprec = 0;
static int group_mode = 0;
static long long total = 0, inloc = 0;

static void process(uint64_t lo, uint64_t hi) {
    total++;
    int s[7];
    int bad = 0, half = 0;
    for (int i = 0; i < K; i++) {
        s[i] = __builtin_popcountll(lo & coord_lo[i]) +
               __builtin_popcountll(hi & coord_hi[i]);
        int alpha = N - 2 * s[i];
        if (alpha == 0) half++;
        if (alpha == 2 || alpha == -2) bad++;
    }
    if (half || bad < 2) return;
    inloc++;
    if (!group_mode) return;
    /* atoms */
    int atoms[128], na = 0;
    for (int a = 0; a < NCELL; a++) {
        int bit = (a < 64) ? (int)((lo >> a) & 1ULL) : (int)((hi >> (a - 64)) & 1ULL);
        if (bit) atoms[na++] = a;
    }
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < K; i++) h = splitmix64(h ^ (uint64_t)(s[i] + 1));
    for (int chi = 0; chi < NCELL; chi++) {
        int v = 0;
        for (int j = 0; j < na; j++)
            v += __builtin_parity((unsigned)(chi & atoms[j])) ? -1 : 1;
        h = splitmix64(h ^ (uint64_t)(v * v + 1));
    }
    if (nrec == caprec) {
        caprec = caprec ? caprec * 2 : (1 << 20);
        if (caprec > (size_t)80 * 1000 * 1000) {
            fprintf(stderr, "ABORT storage cap exceeded inloc=%lld\n", inloc);
            exit(2);
        }
        recs = realloc(recs, caprec * sizeof(Rec));
        if (!recs) { fprintf(stderr, "OOM\n"); exit(2); }
    }
    recs[nrec].hash = h; recs[nrec].lo = lo; recs[nrec].hi = hi; nrec++;
}

static int cmp_rec(const void *a, const void *b) {
    uint64_t ha = ((const Rec *)a)->hash, hb = ((const Rec *)b)->hash;
    return (ha > hb) - (ha < hb);
}

int main(int argc, char **argv) {
    K = atoi(argv[1]); N = atoi(argv[2]);
    group_mode = strcmp(argv[3], "group") == 0;
    const char *outfile = argv[4];
    NCELL = 1 << K;
    for (int i = 0; i < K; i++) {
        coord_lo[i] = coord_hi[i] = 0;
        for (int a = 0; a < NCELL; a++) if ((a >> i) & 1) {
            if (a < 64) coord_lo[i] |= 1ULL << a;
            else coord_hi[i] |= 1ULL << (a - 64);
        }
    }
    if (NCELL <= 64) {
        uint64_t mask = (N == 64) ? ~0ULL : ((1ULL << N) - 1ULL);
        uint64_t limit = (NCELL == 64) ? ~0ULL : (1ULL << NCELL);
        while (mask < limit && mask) {
            process(mask, 0);
            uint64_t c = mask & (~mask + 1ULL);
            uint64_t r = mask + c;
            if (r == 0) break;
            mask = (((r ^ mask) >> 2) / c) | r;
        }
    } else {
        unsigned __int128 mask = (((unsigned __int128)1) << N) - 1;
        unsigned __int128 limit = ((unsigned __int128)1) << NCELL;
        while (mask < limit && mask) {
            process((uint64_t)mask, (uint64_t)(mask >> 64));
            unsigned __int128 c = mask & (~mask + 1);
            unsigned __int128 r = mask + c;
            if (r == 0) break;
            mask = (((r ^ mask) >> 2) / c) | r;
        }
    }
    long long groups = 0, cand = 0;
    if (group_mode) {
        qsort(recs, nrec, sizeof(Rec), cmp_rec);
        FILE *f = fopen(outfile, "w");
        size_t i = 0;
        while (i < nrec) {
            size_t j = i + 1;
            while (j < nrec && recs[j].hash == recs[i].hash) j++;
            if (j - i > 1) {
                groups++; cand += (long long)(j - i);
                fprintf(f, "%zu", j - i);
                for (size_t t = i; t < j; t++)
                    fprintf(f, " %llx %llx",
                            (unsigned long long)recs[t].lo,
                            (unsigned long long)recs[t].hi);
                fprintf(f, "\n");
            }
            i = j;
        }
        fclose(f);
    }
    printf("%lld %lld %lld %lld\n", total, inloc, groups, cand);
    return 0;
}
