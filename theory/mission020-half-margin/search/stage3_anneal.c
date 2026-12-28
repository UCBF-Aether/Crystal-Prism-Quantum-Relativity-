/* Mission 020 stage3: anneal Hist distance, equal margins, >=1 half.
 * Objective per step: sketch distance of Hist key multiset.
 * Hist key for unordered root pair {a,b}, d=a^b:
 *   v(e)=y[a^e]+y[b^e]-2[e=0]-2[e=d].
 * Two random linear sketches H_t(a,b)=sum_e rho_t[e] v(e)
 *   = R_t[a]+R_t[b]-2 rho_t[0]-2 rho_t[d],  R_t[a]=sum_e rho_t[e] y[a^e],
 * combined with d into a 64-bit key. Sketch distance <= exact Hist
 * distance (unordered pairs; ordered = 2x). Best states verified
 * exactly in Python. Moves: (mode R) rectangle flips preserving all
 * margins exactly; (mode S) 1-0 swaps with margin-deviation penalty,
 * best margin-equal state tracked. Targets: all-half, exactly-1-half,
 * (k-1)-half degenerate, rectangle-shuffled constructions.
 * Usage: stage3_anneal k steps restarts seed
 * Output: one JSON line per run.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

static uint64_t rng_state;
static uint64_t rnd64(void) {
    uint64_t z = (rng_state += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static int rndint(int m) { return (int)(rnd64() % (uint64_t)m); }
static double rnd01(void) { return (rnd64() >> 11) * (1.0 / 9007199254740992.0); }
static uint64_t mix64(uint64_t x) {
    x ^= x >> 33; x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL;
    x ^= x >> 33; return x;
}

static int K, N;
static int x_[128], y_[128];
static int64_t rho[2][128];
static int64_t Rx[2][128], Ry[2][128];
static int supp[128], nsupp, pos_in_supp[128];
static int alpha_x[7], alpha_y[7], Nx;
static int hatx[128], haty[128];
static int sign_tab[128][128];
static int trip_chi[256], trip_psi[256];
static double trip_Bx[256];
static int quad_c[256], quad_p[256], quad_q[256];
static double quad_Tx[256];
static int ham_xy;
static int ham_s[128]; /* Hamming(y, translate_s(x)) */

/* hash count table for y keys, and x key counts */
#define TSIZE 16384
static uint64_t tkey[TSIZE]; static int tcnt[TSIZE]; static int tgen[TSIZE];
static int curgen = 1;
static uint64_t xkey[TSIZE]; static int xcnt[TSIZE]; static int xgen[TSIZE];
static int xcurgen = 1;

static void compute_R(int *tab, int64_t R[2][128]) {
    for (int t = 0; t < 2; t++)
        for (int a = 0; a < N; a++) {
            int64_t s = 0;
            for (int e = 0; e < N; e++) if (tab[a ^ e]) s += rho[t][e];
            R[t][a] = s;
        }
}
static uint64_t pair_key(int64_t R[2][128], int a, int b) {
    int d = a ^ b;
    int64_t h1 = R[0][a] + R[0][b] - 2 * rho[0][0] - 2 * rho[0][d];
    int64_t h2 = R[1][a] + R[1][b] - 2 * rho[1][0] - 2 * rho[1][d];
    return mix64((uint64_t)h1 + 0x9e3779b97f4a7c15ULL * (uint64_t)(d + 1))
         ^ mix64((uint64_t)h2 ^ 0xbf58476d1ce4e5b9ULL);
}
static void build_x_counts(void) {
    xcurgen++;
    int sup[128], ns = 0;
    for (int a = 0; a < N; a++) if (x_[a]) sup[ns++] = a;
    for (int i = 0; i < ns; i++) for (int j = i + 1; j < ns; j++) {
        uint64_t key = pair_key(Rx, sup[i], sup[j]);
        int h = (int)(key & (TSIZE - 1));
        while (xgen[h] == xcurgen && xkey[h] != key) h = (h + 1) & (TSIZE - 1);
        if (xgen[h] != xcurgen) { xgen[h] = xcurgen; xkey[h] = key; xcnt[h] = 0; }
        xcnt[h]++;
    }
}
static int x_count_of(uint64_t key) {
    int h = (int)(key & (TSIZE - 1));
    while (xgen[h] == xcurgen && xkey[h] != key) h = (h + 1) & (TSIZE - 1);
    return (xgen[h] == xcurgen) ? xcnt[h] : 0;
}
/* sketch distance (unordered pairs) between current y and x */
static int sketch_dist(void) {
    curgen++;
    if (curgen > 1000000000) { memset(tgen, 0, sizeof tgen); curgen = 1; }
    int distinct[8192]; int nd = 0;
    for (int i = 0; i < nsupp; i++) for (int j = i + 1; j < nsupp; j++) {
        uint64_t key = pair_key(Ry, supp[i], supp[j]);
        int h = (int)(key & (TSIZE - 1));
        while (tgen[h] == curgen && tkey[h] != key) h = (h + 1) & (TSIZE - 1);
        if (tgen[h] != curgen) {
            tgen[h] = curgen; tkey[h] = key; tcnt[h] = 0;
            distinct[nd++] = h;
        }
        tcnt[h]++;
    }
    int P = nsupp * (nsupp - 1) / 2;
    int matches = 0;
    for (int i = 0; i < nd; i++) {
        int h = distinct[i];
        int cx = x_count_of(tkey[h]);
        matches += tcnt[h] < cx ? tcnt[h] : cx;
    }
    return P - matches;
}
static void supp_rebuild(void) {
    nsupp = 0;
    for (int a = 0; a < N; a++) { pos_in_supp[a] = -1; if (y_[a]) { pos_in_supp[a] = nsupp; supp[nsupp++] = a; } }
}
static void flip_y(int p) { /* flip y[p], update Ry, alpha_y, supp */
    int delta = y_[p] ? -1 : 1;
    ham_xy += (y_[p] == x_[p]) ? 1 : -1;
    for (int s = 0; s < N; s++)
        ham_s[s] += (y_[p] == x_[p ^ s]) ? 1 : -1;
    y_[p] ^= 1;
    for (int chi = 0; chi < N; chi++) haty[chi] += delta * sign_tab[chi][p];
    for (int t = 0; t < 2; t++)
        for (int a = 0; a < N; a++) Ry[t][a] += delta * rho[t][a ^ p];
    for (int i = 0; i < K; i++) alpha_y[i] -= 2 * delta * ((p >> i) & 1);
    /* alpha = N-2s; s changes by delta*bit; N changes by delta.
       Caller flips sets with net N change 0 (rectangle/swap), so the
       N term cancels over the set; intermediate alpha unused. */
    if (delta > 0) { pos_in_supp[p] = nsupp; supp[nsupp++] = p; }
    else {
        int idx = pos_in_supp[p];
        int last = supp[--nsupp];
        supp[idx] = last; pos_in_supp[last] = idx; pos_in_supp[p] = -1;
    }
}
static int margin_dev(void) { /* L1 alpha deviation /2 */
    int s = 0;
    for (int i = 0; i < K; i++) { int d = alpha_y[i] - alpha_x[i]; s += d < 0 ? -d : d; }
    return s / 2;
}
static void rectangle_shuffle(int *tab, int attempts) {
    for (int s = 0; s < attempts; s++) {
        int i = rndint(K), j = rndint(K);
        if (i == j) continue;
        int base = rndint(N) & ~(1 << i) & ~(1 << j);
        int p[4] = {base, base | (1 << i), base | (1 << j), base | (1 << i) | (1 << j)};
        if ((tab[p[0]] && !tab[p[1]] && !tab[p[2]] && tab[p[3]]) ||
            (!tab[p[0]] && tab[p[1]] && tab[p[2]] && !tab[p[3]]))
            for (int t = 0; t < 4; t++) tab[p[t]] ^= 1;
    }
}
/* Smooth guidance: spectrum + sampled bispectrum squared distance,
 * normalized. Hist equality implies both zero. */
static int min_ham_s(void) {
    int m = 1000000;
    for (int s = 0; s < N; s++) if (ham_s[s] < m) m = ham_s[s];
    return m;
}
static double smooth_obj(void) {
    double s1 = 0;
    for (int chi = 0; chi < N; chi++) {
        double d = (double)haty[chi] * haty[chi] - (double)hatx[chi] * hatx[chi];
        s1 += d * d;
    }
    s1 /= (double)N * N;
    double s2 = 0;
    for (int t = 0; t < 256; t++) {
        int c = trip_chi[t], p = trip_psi[t];
        double B = (double)haty[c] * haty[p] * haty[c ^ p];
        double d = B - trip_Bx[t];
        s2 += d * d;
    }
    s2 /= 256.0 * N * N * N;
    double s3 = 0;
    for (int t = 0; t < 256; t++) {
        int c = quad_c[t], p = quad_p[t], q = quad_q[t];
        double Tv = (double)haty[c] * haty[p] * haty[q] * haty[c ^ p ^ q];
        double d = Tv - quad_Tx[t];
        s3 += d * d;
    }
    s3 /= 256.0 * N * N * N * N;
    return s1 + 20.0 * s2 + 20.0 * s3;
}
static void margins_of(int *tab, int *alpha, int *Nout) {
    int Nv = 0; int s[7] = {0};
    for (int a = 0; a < N; a++) if (tab[a]) { Nv++; for (int i = 0; i < K; i++) s[i] += (a >> i) & 1; }
    for (int i = 0; i < K; i++) alpha[i] = Nv - 2 * s[i];
    *Nout = Nv;
}

int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr, "usage: k steps restarts seed\n"); return 2; }
    K = atoi(argv[1]); N = 1 << K;
    long steps = atol(argv[2]);
    int restarts = atoi(argv[3]);
    rng_state = strtoull(argv[4], NULL, 10);
    const char *targets[3] = {"all_half", "exactly1_half", "kminus1_half"};
    for (int ti = 0; ti < 3; ti++) {
        for (int restart = 0; restart < restarts; restart++) {
            /* target x */
            if (ti == 0) { for (int a = 0; a < N; a++) x_[a] = (a & 1) ^ ((a >> 1) & 1); }
            else if (ti == 2) { for (int a = 0; a < N; a++) x_[a] = (a & 1) & (((a>>1)&1) ^ ((a>>2)&1)); }
            else {
                for (;;) {
                    for (int a = 0; a < N; a++) x_[a] = rndint(2);
                    int al[7], Nv; margins_of(x_, al, &Nv);
                    int zeros = 0; for (int i = 0; i < K; i++) if (al[i] == 0) zeros++;
                    if (Nv > 0 && Nv % 2 == 0 && zeros == 1) break;
                }
            }
            rectangle_shuffle(x_, 30000);
            margins_of(x_, alpha_x, &Nx);
            /* y start: copy x, shuffle hard (same margins) */
            memcpy(y_, x_, sizeof(int) * N);
            rectangle_shuffle(y_, 30000);
            margins_of(y_, alpha_y, &Nx);
            for (int t = 0; t < 2; t++)
                for (int e = 0; e < N; e++) rho[t][e] = (int64_t)rndint(2001) - 1000;
            compute_R(x_, Rx); compute_R(y_, Ry);
            build_x_counts(); supp_rebuild();
            for (int chi = 0; chi < N; chi++) {
                hatx[chi] = haty[chi] = 0;
                for (int a = 0; a < N; a++) {
                    int s = (__builtin_parity(chi & a)) ? -1 : 1;
                    sign_tab[chi][a] = s;
                    if (x_[a]) hatx[chi] += s;
                    if (y_[a]) haty[chi] += s;
                }
            }
            for (int t = 0; t < 256; t++) {
                trip_chi[t] = rndint(N); trip_psi[t] = rndint(N);
                trip_Bx[t] = (double)hatx[trip_chi[t]] * hatx[trip_psi[t]]
                           * hatx[trip_chi[t] ^ trip_psi[t]];
                quad_c[t] = rndint(N); quad_p[t] = rndint(N); quad_q[t] = rndint(N);
                quad_Tx[t] = (double)hatx[quad_c[t]] * hatx[quad_p[t]]
                           * hatx[quad_q[t]] * hatx[quad_c[t] ^ quad_p[t] ^ quad_q[t]];
            }
            ham_xy = 0;
            for (int a = 0; a < N; a++) if (x_[a] != y_[a]) ham_xy++;
            for (int s = 0; s < N; s++) {
                ham_s[s] = 0;
                for (int a = 0; a < N; a++) if (y_[a] != x_[a ^ s]) ham_s[s]++;
            }
            int ham_min = N / 4; if (ham_min > Nx / 2) ham_min = Nx / 2;
            int mode_swap = restart % 2; /* alternate double-swap / swap+penalty */
            int cur = sketch_dist();
            int init = cur;
            double init_smooth = smooth_obj();
            int best = (min_ham_s() >= ham_min) ? cur : 1000000000; int best_y[128]; memcpy(best_y, y_, sizeof(int) * N);
            int best_ham = min_ham_s();
            double T0 = 500.0, Tend = 2.0;
            long accepted = 0, proposed = 0;
            /* objective: 1000*sketch Hist dist + smooth guidance
               + margin penalty (swap mode) + hamming-floor penalty */
            double cur_smooth = init_smooth;
            double best_smooth = (min_ham_s() >= ham_min) ? cur_smooth : 1e100;
            int best_smooth_y[128]; memcpy(best_smooth_y, y_, sizeof(int) * N);
            int best_smooth_sketch = cur;
            double cur_obj = 2.0 * cur + 100.0 * cur_smooth
                + (mode_swap ? 400.0 * margin_dev() : 0)
                + (min_ham_s() < ham_min ? 2000.0 * (ham_min - min_ham_s()) : 0);
            for (long step = 0; step < steps; step++) {
                double T = T0 * pow(Tend / T0, (double)step / (double)steps);
                int flipped[4]; int nf = 0;
                if (!mode_swap) {
                    /* margin-preserving double swap (M018/M019 move) */
                    int p = supp[rndint(nsupp)], q = supp[rndint(nsupp)];
                    int i = rndint(K);
                    if (p == q) continue;
                    if (((p >> i) & 1) == ((q >> i) & 1)) continue;
                    int p2 = p ^ (1 << i), q2 = q ^ (1 << i);
                    if (y_[p2] || y_[q2]) continue;
                    int pp[4] = {p, q, p2, q2};
                    for (int t = 0; t < 4; t++) { flip_y(pp[t]); flipped[nf++] = pp[t]; }
                } else {
                    int p = supp[rndint(nsupp)];
                    int q = rndint(N);
                    if (y_[q]) continue;
                    flip_y(p); flipped[nf++] = p;
                    flip_y(q); flipped[nf++] = q;
                }
                proposed++;
                int nd = sketch_dist();
                double nsmooth = smooth_obj();
                double nobj = 2.0 * nd + 100.0 * nsmooth
                    + (mode_swap ? 400.0 * margin_dev() : 0)
                    + (min_ham_s() < ham_min ? 2000.0 * (ham_min - min_ham_s()) : 0);
                double delta = nobj - cur_obj;
                if (delta <= 0 || rnd01() < exp(-delta / T)) {
                    accepted++; cur = nd; cur_obj = nobj; cur_smooth = nsmooth;
                    if (margin_dev() == 0 && min_ham_s() >= ham_min && nd < best) {
                        best = nd; best_ham = min_ham_s();
                        memcpy(best_y, y_, sizeof(int) * N);
                    }
                    if (margin_dev() == 0 && min_ham_s() >= ham_min
                            && nsmooth < best_smooth) {
                        best_smooth = nsmooth; best_smooth_sketch = nd;
                        memcpy(best_smooth_y, y_, sizeof(int) * N);
                    }
                } else {
                    for (int t = nf - 1; t >= 0; t--) flip_y(flipped[t]);
                }
            }
            /* output JSON line */
            printf("{\"k\":%d,\"target\":\"%s\",\"mode\":\"%s\",\"restart\":%d,"
                   "\"steps\":%ld,\"N\":%d,\"alpha_x\":[", K, targets[ti],
                   mode_swap ? "swap_penalty" : "double_swap", restart, steps, Nx);
            for (int i = 0; i < K; i++) printf("%s%d", i ? "," : "", alpha_x[i]);
            printf("],\"init_sketch_dist\":%d,\"best_sketch_dist\":%d,"
                   "\"final_sketch_dist\":%d,\"init_smooth\":%.2f,"
                   "\"best_smooth\":%.4f,\"best_smooth_sketch_dist\":%d,"
                   "\"best_hamming\":%d,\"accepted\":%ld,\"proposed\":%ld,"
                   "\"x_support\":[",
                   init, best >= 1000000000 ? -1 : best, cur, init_smooth,
                   best_smooth >= 1e99 ? -1 : best_smooth, best_smooth_sketch,
                   best_ham, accepted, proposed);
            int first = 1;
            for (int a = 0; a < N; a++) if (x_[a]) { printf("%s%d", first ? "" : ",", a); first = 0; }
            printf("],\"y_best_support\":[");
            first = 1;
            for (int a = 0; a < N; a++) if (best_y[a]) { printf("%s%d", first ? "" : ",", a); first = 0; }
            printf("],\"y_best_smooth_support\":[");
            first = 1;
            for (int a = 0; a < N; a++) if (best_smooth_y[a]) { printf("%s%d", first ? "" : ",", a); first = 0; }
            printf("]}\n");
            fflush(stdout);
        }
    }
    return 0;
}
