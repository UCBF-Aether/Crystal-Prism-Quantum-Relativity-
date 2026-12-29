/* Mission 021 stage4: enumerate canonical translate representatives
 * S subset {0..63}, |S|=M in {2,4,6}, 0 in S, >=1 half margin,
 * canonical = minimal mask among translates by s in S.
 * Emit binary records (p0,p1,p2,p3,ap,mask) to stdout; counts to stderr.
 * Exact key: ap nibbles |alpha_i|/2; p* nibbles r_d/2 (d=1..63),
 * r_d=#{a in S: a^d in S}. Hist equality (x=S or x=complement)
 * implies equal (|alpha|,|hat|^2) hence equal key: no false negatives.
 * Usage: stage4_enum_k6 M */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t coord_mask[6];
static uint64_t trans_tab[64][8][256];

typedef struct { uint64_t p0, p1, p2, p3, ap, mask; } Rec;

static uint64_t translate_mask(uint64_t mask, int s) {
    uint64_t m = 0;
    for (int bp = 0; bp < 8; bp++)
        m |= trans_tab[s][bp][(mask >> (8 * bp)) & 255];
    return m;
}

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: M\n"); return 2; }
    int M = atoi(argv[1]);
    for (int i = 0; i < 6; i++) {
        uint64_t m = 0;
        for (int a = 0; a < 64; a++) if ((a >> i) & 1) m |= 1ULL << a;
        coord_mask[i] = m;
    }
    for (int s = 0; s < 64; s++)
        for (int bp = 0; bp < 8; bp++)
            for (int v = 0; v < 256; v++) {
                uint64_t m = 0;
                for (int b = 0; b < 8; b++)
                    if ((v >> b) & 1) m |= 1ULL << ((bp * 8 + b) ^ s);
                trans_tab[s][bp][v] = m;
            }
    long long tot_enum = 0, tot_half = 0, tot_canon = 0;
    /* choose M-1 from bits 1..63 via Gosper on 63-bit combination g,
     * mask = 1 | (g<<1) would overflow; instead iterate combinations
     * over positions 1..63 directly with Gosper on 64-bit mask with
     * bit0 fixed: use combination of M-1 bits from 63 positions
     * represented in bits 0..62, then expand. */
    int r = M - 1;
    uint64_t g = (r == 0) ? 0 : ((1ULL << r) - 1);
    Rec buf[8192];
    int bufn = 0;
    for (;;) {
        uint64_t mask = 1;
        uint64_t gg = g;
        while (gg) {
            int b = __builtin_ctzll(gg);
            mask |= 1ULL << (b + 1);
            gg &= gg - 1;
        }
        tot_enum++;
        int alpha_abs[6], half = 0;
        for (int i = 0; i < 6; i++) {
            int s = __builtin_popcountll(mask & coord_mask[i]);
            int al = M - 2 * s; if (al < 0) al = -al;
            alpha_abs[i] = al;
            if (al == 0) half = 1;
        }
        if (half) {
            tot_half++;
            int sup[64], ns = 0;
            uint64_t mm = mask;
            while (mm) {
                sup[ns++] = __builtin_ctzll(mm);
                mm &= mm - 1;
            }
            int canon = 1;
            for (int t = 1; t < ns && canon; t++)
                if (translate_mask(mask, sup[t]) < mask) canon = 0;
            if (canon) {
                tot_canon++;
                int rd[64] = {0};
                for (int a = 0; a < ns; a++)
                    for (int b = a + 1; b < ns; b++)
                        rd[sup[a] ^ sup[b]] += 2;
                Rec rec;
                rec.p0 = rec.p1 = rec.p2 = rec.p3 = rec.ap = 0;
                for (int d = 1; d <= 16; d++)
                    rec.p0 |= (uint64_t)(rd[d] / 2) << (4 * (d - 1));
                for (int d = 17; d <= 32; d++)
                    rec.p1 |= (uint64_t)(rd[d] / 2) << (4 * (d - 17));
                for (int d = 33; d <= 48; d++)
                    rec.p2 |= (uint64_t)(rd[d] / 2) << (4 * (d - 33));
                for (int d = 49; d <= 63; d++)
                    rec.p3 |= (uint64_t)(rd[d] / 2) << (4 * (d - 49));
                for (int i = 0; i < 6; i++)
                    rec.ap |= (uint64_t)(alpha_abs[i] / 2) << (4 * i);
                rec.mask = mask;
                buf[bufn++] = rec;
                if (bufn == 8192) {
                    fwrite(buf, sizeof(Rec), bufn, stdout);
                    bufn = 0;
                }
            }
        }
        if (r == 0) break;
        uint64_t c = g & (~g + 1ULL);
        uint64_t rr = g + c;
        if (rr >= (1ULL << 63) || rr == 0) break;
        g = (((rr ^ g) >> 2) / c) | rr;
    }
    if (bufn) fwrite(buf, sizeof(Rec), bufn, stdout);
    fprintf(stderr, "M=%d enumerated=%lld half=%lld canonical=%lld\n",
            M, tot_enum, tot_half, tot_canon);
    return 0;
}
