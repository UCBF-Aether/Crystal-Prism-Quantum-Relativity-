/* Mission 021 stage3a: pair anneal, smooth spectral objective.
 * x fixed (half-margin target), y moves by margin-preserving rectangle
 * flips (mode R) or rectangle+swap with margin penalty (mode S).
 * Objective (Hist-equal => 0): mean_chi ((haty/n)^2-(hatx/n)^2)^2
 *   + 2*mean_sampled_triples ((By-Bx)/n^3)^2
 *   + 1*mean_sampled_quads ((Ty-Tx)/n^4)^2  (+ margin penalty mode S).
 * M020 sketch-distance objective was ~saturated (unique pair keys);
 * this smooth objective has gradient everywhere. Best margin-equal
 * state with min Hamming distance >=6 to any translate of x is
 * tracked (checked via correlation FWHT when smooth improves);
 * trivial convergence to a translate is detected and y re-shuffled.
 * Usage: stage3_anneal k steps restarts seed ; JSON line per run. */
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
static double rnd01(void) {
    return (rnd64() >> 11) * (1.0 / 9007199254740992.0);
}

static int K, N;
static int x_[256], y_[256], ybest[256];
static int hatx[256], haty[256];
static int alpha_x[8], alpha_y[8], Nx;
static int sign_tab[256][256];
#define NSAMP_B 160
#define NSAMP_T 96
static int trip_c[NSAMP_B], trip_p[NSAMP_B];
static double trip_Bx[NSAMP_B];
static int quad_c[NSAMP_T], quad_p[NSAMP_T], quad_q[NSAMP_T];
static double quad_Tx[NSAMP_T];

static void fwht_int(int *a, int n) {
    for (int h = 1; h < n; h *= 2)
        for (int i = 0; i < n; i += 2 * h)
            for (int j = i; j < i + h; j++) {
                int u = a[j], v = a[j + h];
                a[j] = u + v; a[j + h] = u - v;
            }
}
static void compute_hat(int *tab, int *hat) {
    memcpy(hat, tab, N * sizeof(int));
    fwht_int(hat, N);
}
static void compute_alpha(int *tab, int *alpha, int *Nout) {
    int tot = 0;
    for (int a = 0; a < N; a++) tot += tab[a];
    *Nout = tot;
    for (int i = 0; i < K; i++) {
        int s = 0;
        for (int a = 0; a < N; a++) if (tab[a] && ((a >> i) & 1)) s++;
        alpha[i] = tot - 2 * s;
    }
}
static int rect_pattern(int *tab, int i, int j, int base, int p[4]) {
    p[0] = base; p[1] = base | (1 << i);
    p[2] = base | (1 << j); p[3] = base | (1 << i) | (1 << j);
    if (tab[p[0]] && !tab[p[1]] && !tab[p[2]] && tab[p[3]]) return -1;
    if (!tab[p[0]] && tab[p[1]] && tab[p[2]] && !tab[p[3]]) return 1;
    return 0;
}
static void rect_shuffle(int *tab, int attempts) {
    for (int s = 0; s < attempts; s++) {
        int i = rndint(K), j = rndint(K);
        if (i == j) continue;
        int base = rndint(N) & ~(1 << i) & ~(1 << j);
        int p[4];
        if (rect_pattern(tab, i, j, base, p))
            for (int t = 0; t < 4; t++) tab[p[t]] ^= 1;
    }
}
static double smooth_obj(void) {
    double nn = (double)N;
    double s1 = 0;
    for (int c = 0; c < N; c++) {
        double d = (double)haty[c] * haty[c] - (double)hatx[c] * hatx[c];
        s1 += d * d;
    }
    s1 /= nn * nn * nn * nn * nn; /* mean ((hat/n)^2 diff)^2 */
    double s2 = 0;
    for (int t = 0; t < NSAMP_B; t++) {
        int c = trip_c[t], p = trip_p[t];
        double B = (double)haty[c] * haty[p] * haty[c ^ p] / (nn * nn * nn);
        double d = B - trip_Bx[t];
        s2 += d * d;
    }
    s2 /= NSAMP_B;
    double s3 = 0;
    for (int t = 0; t < NSAMP_T; t++) {
        int c = quad_c[t], p = quad_p[t], q = quad_q[t];
        double Tv = (double)haty[c] * haty[p] * haty[q] *
                    haty[c ^ p ^ q] / (nn * nn * nn * nn);
        double d = Tv - quad_Tx[t];
        s3 += d * d;
    }
    s3 /= NSAMP_T;
    return s1 + 2.0 * s2 + s3;
}
static double margin_penalty(void) {
    double s = 0;
    for (int i = 0; i < K; i++) {
        double d = (double)(alpha_y[i] - alpha_x[i]) / N;
        s += d * d;
    }
    return 2.0 * s;
}
static int margin_equal(void) {
    for (int i = 0; i < K; i++) if (alpha_y[i] != alpha_x[i]) return 0;
    return 1;
}
/* min Hamming(y, translate_s(x)) via correlation: corr(s)=sum_a y[a]x[a^s],
 * hat_corr = haty*hatx (FWHT), ham=(Nx+Ny-2corr)/2, Ny=Nx if margin eq. */
static int min_ham_translate(void) {
    int corr[256];
    for (int c = 0; c < N; c++) corr[c] = haty[c] * hatx[c];
    fwht_int(corr, N);
    int Ny = 0;
    for (int a = 0; a < N; a++) Ny += y_[a];
    int best = 1000000;
    for (int s = 0; s < N; s++) {
        int co = corr[s] / N;
        int ham = (Nx + Ny - 2 * co) / 2;
        if (ham < best) best = ham;
    }
    return best;
}

int main(int argc, char **argv) {
    K = atoi(argv[1]);
    long steps = atol(argv[2]);
    int restarts = atoi(argv[3]);
    rng_state = strtoull(argv[4], NULL, 10) + 0x1234567ULL;
    double temp0 = argc > 5 ? atof(argv[5]) : 2e-5;
    double temp1 = argc > 6 ? atof(argv[6]) : 2e-7;
    N = 1 << K;
    for (int a = 0; a < N; a++)
        for (int b = 0; b < N; b++)
            sign_tab[a][b] = (__builtin_popcount(a & b) % 2) ? -1 : 1;
    const char *targets[4] = {"all_half", "exactly1_half",
                              "exactly2_half", "kminus1_half"};
    for (int r = 0; r < restarts; r++) {
        int target = r % 4;
        int mode_swap = (r / 4) % 2;
        /* build x */
        if (target == 0) {
            for (int a = 0; a < N; a++) x_[a] = (a & 1) ^ ((a >> 1) & 1);
            rect_shuffle(x_, 30000);
        } else if (target == 3) {
            /* x=a0 AND (a1 xor a2): N=n/4, alpha=(-N,0,...,0) */
            for (int a = 0; a < N; a++)
                x_[a] = (a & 1) & (((a >> 1) & 1) ^ ((a >> 2) & 1));
            rect_shuffle(x_, 30000);
        } else {
            int want = target; /* 1 or 2 */
            for (;;) {
                int perm[256];
                for (int a = 0; a < N; a++) perm[a] = a;
                for (int a = N - 1; a > 0; a--) {
                    int b = rndint(a + 1);
                    int t = perm[a]; perm[a] = perm[b]; perm[b] = t;
                }
                memset(x_, 0, N * sizeof(int));
                for (int a = 0; a < N / 2; a++) x_[perm[a]] = 1;
                int al[8], nt;
                compute_alpha(x_, al, &nt);
                int zeros = 0;
                for (int i = 0; i < K; i++) if (al[i] == 0) zeros++;
                if (zeros == want) break;
            }
            rect_shuffle(x_, 8000);
        }
        compute_hat(x_, hatx);
        compute_alpha(x_, alpha_x, &Nx);
        for (int t = 0; t < NSAMP_B; t++) {
            trip_c[t] = rndint(N); trip_p[t] = rndint(N);
            trip_Bx[t] = (double)hatx[trip_c[t]] * hatx[trip_p[t]] *
                         hatx[trip_c[t] ^ trip_p[t]] /
                         ((double)N * N * N);
        }
        for (int t = 0; t < NSAMP_T; t++) {
            quad_c[t] = rndint(N); quad_p[t] = rndint(N);
            quad_q[t] = rndint(N);
            quad_Tx[t] = (double)hatx[quad_c[t]] * hatx[quad_p[t]] *
                         hatx[quad_q[t]] *
                         hatx[quad_c[t] ^ quad_p[t] ^ quad_q[t]] /
                         ((double)N * N * N * N);
        }
        /* y init: shuffled copy of x */
        memcpy(y_, x_, N * sizeof(int));
        rect_shuffle(y_, 30000);
        compute_hat(y_, haty);
        int Ny0;
        compute_alpha(y_, alpha_y, &Ny0);
        double cur = smooth_obj() + (mode_swap ? margin_penalty() : 0);
        double init_smooth = smooth_obj();
        double best_smooth = 1e100;
        int best_min_ham = -1;
        memcpy(ybest, y_, N * sizeof(int));
        if (margin_equal() && min_ham_translate() >= 6) {
            best_smooth = init_smooth;
            best_min_ham = min_ham_translate();
        }
        long accepted = 0, trivial_hits = 0;
        for (long step = 0; step < steps; step++) {
            double frac = (double)step / (double)steps;
            double temp = temp0 * pow(temp1 / temp0, frac);
            int do_swap = mode_swap && rnd01() < 0.15;
            int saved_y[256], saved_hat[256], saved_alpha[8];
            memcpy(saved_y, y_, N * sizeof(int));
            memcpy(saved_hat, haty, N * sizeof(int));
            memcpy(saved_alpha, alpha_y, sizeof(alpha_y));
            int moved = 0;
            if (do_swap) {
                int p = -1, q = -1;
                for (int t = 0; t < 40 && p < 0; t++) {
                    int a = rndint(N); if (y_[a]) p = a;
                }
                for (int t = 0; t < 40 && q < 0; t++) {
                    int a = rndint(N); if (!y_[a]) q = a;
                }
                if (p >= 0 && q >= 0) {
                    y_[p] = 0; y_[q] = 1;
                    for (int c = 0; c < N; c++)
                        haty[c] += -sign_tab[c][p] + sign_tab[c][q];
                    for (int i = 0; i < K; i++)
                        alpha_y[i] += 2 * (((p >> i) & 1) - ((q >> i) & 1));
                    moved = 1;
                }
            } else {
                int nrect = (rnd01() < 0.1) ? 2 : 1;
                for (int rr = 0; rr < nrect; rr++) {
                    int i = rndint(K), j = rndint(K);
                    if (i == j) continue;
                    int base = rndint(N) & ~(1 << i) & ~(1 << j);
                    int p[4];
                    int sgn = rect_pattern(y_, i, j, base, p);
                    if (!sgn) continue;
                    for (int t = 0; t < 4; t++) y_[p[t]] ^= 1;
                    /* hat delta: c=-4*sgn? pattern 1001 (sgn=-1) -> -4;
                     * pattern 0110 (sgn=+1) -> +4; only chi_i=chi_j=1 */
                    int cdelta = 4 * sgn;
                    for (int c = 0; c < N; c++)
                        if (((c >> i) & 1) && ((c >> j) & 1))
                            haty[c] += cdelta * sign_tab[c][base];
                    moved = 1;
                }
            }
            if (!moved) continue;
            double newobj = smooth_obj() +
                            (mode_swap ? margin_penalty() : 0);
            if (newobj <= cur || rnd01() < exp(-(newobj - cur) / temp)) {
                cur = newobj;
                accepted++;
                double sm = newobj - (mode_swap ? margin_penalty() : 0);
                if ((sm < best_smooth || step % 2000 == 0) &&
                    margin_equal()) {
                    int mh = min_ham_translate();
                    if (mh >= 6) {
                        best_smooth = sm;
                        best_min_ham = mh;
                        memcpy(ybest, y_, N * sizeof(int));
                    } else if (mh == 0 && sm < 1e-12) {
                        trivial_hits++;
                        rect_shuffle(y_, 20000);
                        compute_hat(y_, haty);
                        int nt; compute_alpha(y_, alpha_y, &nt);
                        cur = smooth_obj() +
                              (mode_swap ? margin_penalty() : 0);
                    }
                }
            } else {
                memcpy(y_, saved_y, N * sizeof(int));
                memcpy(haty, saved_hat, N * sizeof(int));
                memcpy(alpha_y, saved_alpha, sizeof(alpha_y));
            }
        }
        /* final best check */
        {
            double sm = smooth_obj();
            if (sm < best_smooth && margin_equal()) {
                int mh = min_ham_translate();
                if (mh >= 6) {
                    best_smooth = sm; best_min_ham = mh;
                    memcpy(ybest, y_, N * sizeof(int));
                }
            }
        }
        printf("{\"k\":%d,\"target\":\"%s\",\"mode\":\"%s\",\"restart\":%d,"
               "\"steps\":%ld,\"accepted\":%ld,\"trivial_hits\":%ld,"
               "\"N\":%d,\"alpha_x\":[",
               K, targets[target], mode_swap ? "rect_swap" : "rect",
               r, steps, accepted, trivial_hits, Nx);
        for (int i = 0; i < K; i++)
            printf("%d%s", alpha_x[i], i + 1 < K ? "," : "");
        printf("],\"init_smooth\":%.8g,\"best_smooth\":%.8g,"
               "\"best_min_ham\":%d,\"x_support\":[",
               init_smooth, best_smooth, best_min_ham);
        int first = 1;
        for (int a = 0; a < N; a++) if (x_[a]) {
            printf("%s%d", first ? "" : ",", a); first = 0;
        }
        printf("],\"y_best_support\":[");
        first = 1;
        for (int a = 0; a < N; a++) if (ybest[a]) {
            printf("%s%d", first ? "" : ",", a); first = 0;
        }
        printf("]}\n");
        fflush(stdout);
    }
    return 0;
}
