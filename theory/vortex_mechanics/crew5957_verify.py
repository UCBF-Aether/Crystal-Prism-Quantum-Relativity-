import json,math
# independent: numeric Fourier of square g on period 2 (u units L=1), RK4 monodromy, scan L*
N=200000; a={}
for n in range(1,10):
    # g=+1 on [0,1), -1 on [1,2); a_n=(2/T)int g cos(n pi u) du, T=2
    s=0.0
    for i in range(N):
        u=(i+0.5)*2/N; g=1.0 if u<1 else -1.0; s+=g*math.sin(n*math.pi*u)  # square starting +1: sine series, |a_n| same
    a[n]=s*2/N
s2=sum((a[n]/(n*math.pi))**2 for n in range(1,10,2))  # truncated, tail ~ sum 16/(pi^4 n^4)
tail=sum(16/(math.pi**4*n**4) for n in range(11,100000,2))
def monodromy_trace(L):
    # RK4 integrate two basis solutions over period 2L, g=+1 first L then -1
    cols=[]
    for q0,v0 in [(1,0),(0,1)]:
        q,v=q0,v0; h=L/4000
        for i in range(8000):
            def acc(uu,qq,g=(1.0 if i*h<L else -1.0)): return -g*qq
            u=i*h
            k1=(v,acc(u,q)); k2=(v+h/2*k1[1],acc(u+h/2,q+h/2*k1[0]))
            k3=(v+h/2*k2[1],acc(u+h/2,q+h/2*k2[0])); k4=(v+h*k3[1],acc(u+h,q+h*k3[0]))
            q+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        cols.append((q,v))
    return cols[0][0]+cols[1][1], cols
tr1,_=monodromy_trace(1.0); tr2,_=monodromy_trace(2.0)
# scan L*
prev=None; Lstar=None
for i in range(100,301):
    L=i/100; tr,_=monodromy_trace(L)
    if prev and prev[1]>-2 and tr<=-2: Lstar=(prev[0],L); break
    prev=(L,tr)
tau=1.372937e-15/299792458.0
res={"a_n_numeric":a,"a1_vs_4pi":a[1]-4/math.pi,"a2":a[2],
 "s_eff_L1_numeric_plus_tail":math.sqrt(s2+tail),"s_eff_exact_1_sqrt6":1/math.sqrt(6),
 "trace_L1_RK":tr1,"trace_L1_exact":2*math.cosh(1)*math.cos(1),
 "trace_L2_RK":tr2,"Lstar_bracket_scan":Lstar,"tau_s":tau,
 "shift_L1":(1/6)/8,"eff_ratio":0.25+1/48}
res["checks"]={"a2_zero":abs(a[2])<1e-4,"s_match":abs(res["s_eff_L1_numeric_plus_tail"]-1/math.sqrt(6))<1e-6,
 "trace_match":abs(tr1-res["trace_L1_exact"])<1e-6,"L1_stable":abs(tr1)<=2,"L2_unstable":abs(tr2)>2,
 "Lstar_in_1.87_1.88":Lstar is not None and Lstar[0]>=1.87 and Lstar[1]<=1.89}
res["all_pass"]=all(res["checks"].values())
print(json.dumps(res,indent=1))
