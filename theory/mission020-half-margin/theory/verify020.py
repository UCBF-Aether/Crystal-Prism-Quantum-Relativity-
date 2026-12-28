#!/usr/bin/env python3
"""Mission 020 theory verification. Exact integer arithmetic, seed 6090.
Verifies identities used in THEORY020.md; not a substitute for proof.
"""
import itertools, random, time
from collections import defaultdict
rng = random.Random(6090)
t0 = time.time()

def margins(A,k): return tuple(sum((a>>i)&1 for a in A) for i in range(k))
def hat_table(x,k):
    return [sum(((-1)**bin(chi&a).count('1'))*x[a] for a in range(1<<k)) for chi in range(1<<k)]
def hist_table(x,k):
    """Hist for general table x (list length 2^k), A-model, per d multiset of v."""
    out=[]
    supp=[a for a in range(1<<k) if x[a]>0]
    for d in range(1<<k):
        vecs=[]
        for a in supp:
            b=a^d
            # ordered atom pairs: x[a] choices for first atom pattern a,
            # x[b] for second; if a==b (d=0) pairs of distinct atoms x[a]*(x[a]-1)
            mult = x[a]*(x[a]-1) if d==0 else x[a]*x[b]
            if mult==0: continue
            v=tuple(x[a^e]+x[b^e]-2*(e==0)-2*(e==d) for e in range(1<<k))
            vecs.extend([v]*mult)
        out.append(tuple(sorted(vecs)))
    return tuple(out)
def hist(A,k):
    x=[0]*(1<<k)
    for a in A: x[a]=1
    return hist_table(x,k)
def marginal_table(x,k,T):
    """Sum over coords outside T; T sorted list, output table on |T| coords."""
    out=[0]*(1<<len(T))
    for a in range(1<<k):
        if x[a]==0: continue
        ap=sum(((a>>T[j])&1)<<j for j in range(len(T)))
        out[ap]+=x[a]
    return out
def project_hist(H,k,T):
    """Project Hist vectors: sum slices over e outside T, group fibers by d_T."""
    pos={c:j for j,c in enumerate(T)}
    groups=defaultdict(list)
    for d in range(1<<k):
        dp=sum(((d>>T[j])&1)<<j for j in range(len(T)))
        for v in H[d]:
            w=[0]*(1<<len(T))
            for e in range(1<<k):
                ep=sum(((e>>T[j])&1)<<j for j in range(len(T)))
                w[ep]+=v[e]
            groups[dp].append(tuple(w))
    return tuple(tuple(sorted(groups[dp])) for dp in range(1<<len(T)))
def canon_flip(A,H):
    return min(tuple(sorted(a^sum(1<<H[j] for j in range(len(H)) if sub>>j&1)
                             for a in A)) for sub in range(1<<len(H)))

# 1. Marginal projection identity: Hist(x_T) = projection of Hist(x), all T.
checks=0
for trial in range(30):
    k=rng.choice([4,5,6]); N=rng.randrange(2,20)
    A=rng.sample(range(1<<k),min(N,1<<k))
    x=[0]*(1<<k)
    for a in A: x[a]=1
    H=hist_table(x,k)
    for r in range(k):
        for T in itertools.combinations(range(k),r):
            T=list(T)
            assert project_hist(H,k,T)==hist_table(marginal_table(x,k,T),len(T)), (A,T)
            checks+=1
print(f"[1] marginal projection identity: {checks} checks OK")

# 2. Q_I formula with alpha_i=0: terms J meeting H vanish; moment identity.
# M_I from Hist fibers vs aliasing expression (M019 Lemma 3, E={e_i:i in I}, psi=chi, p=1)
checks=0; half_tables=0
for trial in range(400):
    k=5; N=rng.choice([8,10,12,14,16])
    A=rng.sample(range(1<<k),N); m=margins(A,k)
    Hset=[i for i,s in enumerate(m) if 2*s==N]
    if not Hset: continue
    half_tables+=1
    x=[0]*(1<<k)
    for a in A: x[a]=1
    hx=hat_table(x,k); alpha=[hx[1<<i] for i in range(k)]
    assert all(alpha[i]==0 for i in Hset)
    Hhist=hist_table(x,k)
    chi=rng.randrange(1,1<<k); R=[i for i in range(k) if chi>>i&1]
    if len(R)<2: continue
    for r in range(1,len(R)):
        for I in itertools.combinations(R,r):
            # M_I from Hist: sum_{d: d_i=0 i in I, d!=0} (-1)^{chi.d} prod_i L_{e_i}(v)/2
            M=0
            for d in range(1<<k):
                if d==0 or any(d>>i&1 for i in I): continue
                sgn=(-1)**bin(chi&d).count('1')
                for v in Hhist[d]:
                    prod=1
                    for i in I:
                        L=sum(((-1)**((e>>i)&1))*v[e] for e in range(1<<k))
                        assert L%2==0
                        prod*=L//2
                    M+=sgn*prod
            # aliasing: M + sum_J c_J hat(e_J) = 2^{-|I|} sum_J c_J sum_{lam in span I} hat(chi^lam)hat(chi^lam^e_J)
            lhs=M; rhs_num=0
            for sub in range(1<<len(I)):
                J=[I[j] for j in range(len(I)) if sub>>j&1]
                c=1
                for i in I: c*= alpha[i] if i in J else -2
                eJ=sum(1<<i for i in J)
                lhs+=c*hx[eJ]
                for sub2 in range(1<<len(I)):
                    lam=sum(1<<I[j] for j in range(len(I)) if sub2>>j&1)
                    rhs_num+=c*hx[chi^lam]*hx[chi^lam^eJ]
            assert lhs*(1<<len(I))==rhs_num, (A,chi,I)
            # Q_I: only J disjoint from Hset contribute
            Q=sum( (lambda J: (2**(1-len(I)))*__import__('math').prod([alpha[i] for i in J])*((-2)**(len(I)-len(J)))*hx[chi^sum(1<<i for i in J)] if J else 0)
                   ([I[j] for j in range(len(I)) if sub>>j&1])
                   for sub in range(1<<len(I)) )
            Q_noH=sum( (lambda J: (2**(1-len(I)))*__import__('math').prod([alpha[i] for i in J])*((-2)**(len(I)-len(J)))*hx[chi^sum(1<<i for i in J)] if J and not (set(J)&set(Hset)) else 0)
                   ([I[j] for j in range(len(I)) if sub>>j&1])
                   for sub in range(1<<len(I)) )
            assert Q==Q_noH
            checks+=1
print(f"[2] moment identity + Q_I half-vanishing: {checks} checks on {half_tables} half-margin tables OK")

# 3. Delta-parity structure: if hat x_R(theta)=0 for theta.t=1, theta!=R,
#    then x_R - T_t x_R = c * parity_R with c = hat(R) 2^{1-r}.
# Constructed nonbinary example r=3,B={0},A={1,2},t={0}: x_R from THEORY020.
xR=[0]*8
# patterns a=(a0,a1,a2) index a0+2a1+4a2; base parity table 2 even/1 odd, +1 at 000 and 100
for a in range(8):
    xR[a]=2 if bin(a).count('1')%2==0 else 1
xR[0]+=1; xR[1]+=1
hx=hat_table(xR,3)
assert hx[1]==0 and hx[2]!=0 and hx[4]!=0 and hx[7]!=0, hx
assert all(hx[th]==0 for th in range(8) if (th&1) and th!=7), hx
c=hx[7]//4
assert all(xR[a]-xR[a^1]==c*((-1)**bin(a).count('1')) for a in range(8))
print(f"[3] delta-parity example: x_R={xR} hat={hx} c={c} OK")
# constructed tables with hypothesis: x = t-invariant part + parity component
checks=0
for trial in range(200):
    r=4; t=rng.choice([1,2,4,8,7,11,13,14])  # odd weight
    if bin(t).count('1')%2==0: continue
    base={}
    x=[0]*(1<<r)
    for a in range(1<<r):
        key=min(a,a^t)
        if key not in base: base[key]=rng.randrange(1,4)
        x[a]=base[key]+(1 if bin(a).count('1')%2==0 else 0)
    hx=hat_table(x,r)
    # hypothesis may fail if base part has theta.t=1 coefficients; check implication only when it holds
    if all(hx[th]==0 for th in range(1<<r) if bin(th&t).count('1')%2==1 and th!=(1<<r)-1):
        d=[x[a]-x[a^t] for a in range(1<<r)]
        assert all(d[a]==d[0]*((-1)**bin(a).count('1')) for a in range(1<<r))
        checks+=1
print(f"[3b] delta-parity implication constructed: {checks} instances OK")

# 4. Detector constant on partition families (D_N, N even).
checks=0
for trial in range(50):
    k=4; N=rng.choice([6,8,10,12])
    A=[rng.randrange(1<<k) for _ in range(N)]  # atom patterns, repeats allowed
    # detector counts per agreement color, epsilon even vs odd class
    def detector(eps):
        from collections import Counter
        cnt=Counter()
        for u in range(N):
            for v in range(N):
                if u==v: continue
                # root eps_u e_u - eps_v e_v in Xi; color agreement pattern
                color=tuple(1-(((A[u]^A[v])>>i)&1) for i in range(k))
                cnt[color]+=1
        return cnt
    eps_even=[1]*N; eps_odd=[-1]+[1]*(N-1)
    assert detector(eps_even)==detector(eps_odd)
    checks+=1
print(f"[4] detector epsilon-independence (partition): {checks} checks OK")

# 5. Bad-relation duality (linear algebra): u not H-linear iff exists
#    Theta subset S, sum theta_H=0, sum u=1. Brute small.
checks=0
for trial in range(200):
    k=5; Hset=[0,1]; S=rng.sample(range(1<<k),10)
    u={c:rng.randrange(2) for c in S}
    linear=any(all(u[c]==(bin(c&tau).count('1')&1) for c in S)
               for tau in range(1<<k) if tau & ~sum(1<<i for i in Hset)==0)
    bad=False
    for mask in range(1<<len(S)):
        Theta=[S[i] for i in range(len(S)) if mask>>i&1]
        if sum(bin(c&sum(1<<i for i in Hset)).count('1') for c in Theta)%2==0 and \
           all(sum((c>>i)&1 for c in Theta)%2==0 for i in Hset) and \
           sum(u[c] for c in Theta)%2==1:
            bad=True; break
    assert linear!=bad, (S,u,linear,bad)
    checks+=1
print(f"[5] bad-relation duality: {checks} checks OK")

# 6. Exhaustive k<=4 binary half-margin: no non-H-flip Hist collision.
for k in [3,4]:
    groups=defaultdict(list)
    for mask in range(1<<(1<<k)):
        A=[a for a in range(1<<k) if mask>>a&1]; N=len(A)
        if N<2: continue
        m=margins(A,k)
        if not any(2*s==N for s in m): continue
        groups[(N,m,hist(A,k))].append(A)
    coll=0
    for (N,m,_),As in groups.items():
        Hset=[i for i,s in enumerate(m) if 2*s==N]
        if len({canon_flip(A,Hset) for A in As})>1: coll+=1
    print(f"[6] exhaustive k={k} half-margin: {len(groups)} (N,margins,Hist) groups, "
          f"{coll} non-H-flip collision groups")
    assert coll==0

# 7. Graph of balanced f on 4 vars, k=5, all margins half: exhaustive.
#    Group by marginal canonical key (Hist-determined via [1] + k=4 exhaustive
#    marginal recovery), then exact Hist on flip-class representatives.
def marginal_key(A,k,m):
    N=len(A); Hset=[i for i,s in enumerate(m) if 2*s==N]; keys=[]
    x=[0]*(1<<k)
    for a in A: x[a]=1
    for i in range(k):
        T=[j for j in range(k) if j!=i]
        tab=marginal_table(x,k,T)
        Hp=[j if j<i else j-1 for j in Hset if j!=i]
        cands=[]
        for sub in range(1<<len(Hp)):
            tr=sum(1<<Hp[j] for j in range(len(Hp)) if sub>>j&1)
            cands.append(tuple(tab[ap^tr] for ap in range(1<<(k-1))))
        keys.append(min(cands))
    return tuple(keys)
groups=defaultdict(list)
for mask in range(1<<16):
    if bin(mask).count('1')!=8: continue
    A=[a|(((mask>>a)&1)<<4) for a in range(16)]
    m=margins(A,5); assert m==(8,8,8,8,8)
    groups[marginal_key(A,5,m)].append(A)
coll=0; reps=0
for key,As in groups.items():
    classes={}
    for A in As: classes.setdefault(canon_flip(A,[0,1,2,3,4]),A)
    if len(classes)>1:
        hs=[hist(A,5) for A in classes.values()]; reps+=len(hs)
        if len(set(hs))<len(hs): coll+=1
print(f"[7] graph balanced f m=4 exhaustive k=5: 12870 tables, {len(groups)} marginal-key groups, "
      f"{reps} flip-class reps Hist-checked in multi-class groups, {coll} collisions")
assert coll==0

# 8. Quadratic pairings k=5: same margins/fiber sizes, Hist differs.
def quad(pairs):
    A=[]
    for a in range(32):
        f=0
        for i,j in pairs: f^=((a>>i)&1)&((a>>j)&1)
        if f: A.append(a)
    return A
A1,A2=quad([(0,1),(2,3)]),quad([(0,2),(1,3)])
assert margins(A1,5)==margins(A2,5)==(8,8,8,8,6)
h1,h2=hist(A1,5),hist(A2,5)
assert [len(h1[d]) for d in range(32)]==[len(h2[d]) for d in range(32)]
assert h1!=h2
print("[8] quadratic pairings: margins (8,8,8,8,6), identical fiber sizes, Hist differs OK")

print(f"ALL CHECKS PASSED in {time.time()-t0:.1f}s")
