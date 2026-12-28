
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
