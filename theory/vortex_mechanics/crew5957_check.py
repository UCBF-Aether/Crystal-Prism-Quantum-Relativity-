import json, math
a=1.372937e-15; c=299792458.0; hbar=1.054571817e-34; eV=1.602176634e-19
tau=a/c; Om=math.pi/tau
out={"crew":5957,"date":"2026-12-23","tau_s":tau,"f_tick_Hz":1/tau,
 "Omega_fund_rad_s":Om,"hbar_c_over_a_MeV":hbar*c/a/eV/1e6,"h_over_tau_MeV":2*math.pi*hbar/tau/eV/1e6}
# T1 series
def s2_square(L,N=200000):
    Op=math.pi/L; return sum((4/(math.pi*n)/(n*Op))**2 for n in range(1,N,2))
def s2_tri(L,N=200000): # triangular +-1, a_n=8/(pi^2 n^2) odd
    Op=math.pi/L; return sum((8/(math.pi**2*n*n)/(n*Op))**2 for n in range(1,N,2))
out["T1"]={}
for L in [0.5,1.0,1.5,2.0]:
    out["T1"][str(L)]={"s_square_series":math.sqrt(s2_square(L)),"s_square_L_sqrt6":L/math.sqrt(6),
      "s_sinusoid_L_pi":L/math.pi,"s_triangular_series":math.sqrt(s2_tri(L)),
      "A_eff_square":s2_square(L)/4,"basin_s":L/math.sqrt(6),"well_depth_s4_8":(L/math.sqrt(6))**4/8}
# T2 Floquet analytic + boundary
def tr(L): return 2*math.cosh(L)*math.cos(L)
lo,hi=1.0,3.0
for _ in range(200):
    mid=(lo+hi)/2
    if tr(mid)>-2: lo=mid
    else: hi=mid
out["T2"]={"trace_L1":tr(1.0),"stable_L1":abs(tr(1.0))<=2,"L_star":lo,"trace_Lstar":tr(lo),
 "trace_L2_zoneedge":tr(2.0),"stable_L2":abs(tr(2.0))<=2,
 "omega0_max_rad_s":lo/tau,"hbar_omega0_max_MeV":hbar*lo/tau/eV/1e6,
 "s_at_Lstar":lo/math.sqrt(6),"kappa_cos_equiv_L1":1/(math.pi)**2}
# T3 ratio
out["T3"]={"shift_L1":1/48,"eff_ratio_bare_quarter_L1":13/48,"bare_needed_eff_quarter_L1":11/48,
 "bare0_ratio_L1":1/48,"L_needed_bare0_to_quarter":math.sqrt(12),
 "s_at_that_L":math.sqrt(12)/math.sqrt(6),"shift_max_in_floquet_window":lo**2/48,
 "shift_max_s_le_0.5":0.25/8,"a2_square":0.0,"a1_square":4/math.pi}
# T5 ODE RK4 nonlinear q''=-g q -0.5 q^3? sign: 5954 q''=-delta cos q +1/2 q^3 (escape term)
def ode(L,q0,ticks=400,nonlin=True):
    # u=omega0 t; tick length in u is L; g flips each tick, start g=+1
    h=L/200; q,v=q0,0.0; mx=abs(q); steps=int(ticks*L/h)
    for i in range(steps):
        def acc(uu,qq):
            g=1.0 if int(uu//L)%2==0 else -1.0
            return -g*qq+(0.5*qq**3 if nonlin else 0.0)
        u=i*h
        k1q,k1v=v,acc(u,q); k2q,k2v=v+h/2*k1v,acc(u+h/2,q+h/2*k1q)
        k3q,k3v=v+h/2*k2v,acc(u+h/2,q+h/2*k2q); k4q,k4v=v+h*k3v,acc(u+h,q+h*k3q)
        q+=h/6*(k1q+2*k2q+2*k3q+k4q); v+=h/6*(k1v+2*k2v+2*k3v+k4v)
        mx=max(mx,abs(q))
        if abs(q)>10: break
    return {"max_abs_q":mx,"q_end":q,"bounded_lt_1":mx<1}
out["T5"]={"L1_q0_0.1":ode(1,0.1),"L1_q0_0.39":ode(1,0.39),"L1_q0_0.6_outside_basin":ode(1,0.6),
 "L2_q0_0.1_linear":ode(2,0.1,nonlin=False),"L1_q0_0.1_linear":ode(1,0.1,nonlin=False)}
# basin threshold scan (nonlinear, L=1)
lo,hi=0.1,0.6
for _ in range(24):
    mid=(lo+hi)/2
    if ode(1,mid)["bounded_lt_1"]: lo=mid
    else: hi=mid
out["T5"]["basin_q0_threshold_L1"]=[lo,hi]
out["T5"]["basin_scan"]={}
for L in [0.2,0.5,1.0,1.5]:
    lo,hi=0.01,1.2
    for _ in range(20):
        mid=(lo+hi)/2
        if ode(L,mid)["bounded_lt_1"]: lo=mid
        else: hi=mid
    out["T5"]["basin_scan"][str(L)]={"q0_threshold":lo,"s_avg":L/math.sqrt(6),"ratio_thresh_over_s":lo/(L/math.sqrt(6))}
out["grade_inputs"]={"L_derived_from_canon_equation":False,"ratio_derived":False,
 "L1_stable":out["T2"]["stable_L1"],"s_L1_in_enrich_bracket_0.3_0.5":0.3<1/math.sqrt(6)<0.5}
out["grade"]="PARTIAL"
print(json.dumps(out,indent=1))
open("crew5957_summary.json","w").write(json.dumps(out,indent=1))
