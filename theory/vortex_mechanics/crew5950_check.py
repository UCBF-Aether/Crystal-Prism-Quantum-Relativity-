#!/usr/bin/env python3
"""Crew 5950: 2-photon convergence / folded light mass / alpha at point.
Prereg: crew5950_prereg.md (written before compute)."""
import json, math
c=299792458.0; h=6.62607015e-34; hbar=h/(2*math.pi)
e=1.602176634e-19; eps0=8.8541878128e-12
a=1.372937e-15; tau=a/c
alpha_inv=137.035999084; alpha=1/alpha_inv
me_MeV=0.51099895; MeV_J=1.602176634e-13
out={}
# T1 invariant mass, E in MeV
def M(E1,E2,deg): return math.sqrt(max(0.0,2*E1*E2*(1-math.cos(math.radians(deg)))))
out['T1']={f"E={E},th={d}":M(E,E,d) for E in (0.255499475,0.51099895,1.0) for d in (0,90,180)}
out['T1']['unequal_headon_1_0.1']=M(1.0,0.1,180)
out['T1']['single_photon_M']=0.0
# E per photon head-on to make M=m_e, and M=2m_e (pair threshold total)
out['T1']['E_each_for_M_me']=me_MeV/2; out['T1']['E_each_for_M_2me']=me_MeV
# T2 voxel modes
hbarc_a_MeV=hbar*c/a/MeV_J
modes={'box_L=a_pi_hbarc/a':math.pi*hbarc_a_MeV,'sphere_R=a_pi_hbarc/a':math.pi*hbarc_a_MeV,
 'shell_circ_2pia_hbarc/a':hbarc_a_MeV,'nyquist_h/(2tau)':h/(2*tau)/MeV_J,
 'tick_h/tau':h/tau/MeV_J,'hbar/tau':hbar/tau/MeV_J}
out['T2']={'tau_s':tau,'hbarc_over_a_MeV':hbarc_a_MeV,
 'modes_MeV':modes,'modes_over_me':{k:v/me_MeV for k,v in modes.items()}}
# trapping: bounces for lifetime t, reflectivity R per bounce: R^(t/tau)=1/e => R=exp(-tau/t)
for t in (1.0,3.156e7,4.35e17):
    out['T2'][f'bounces_t={t:g}s']=t/tau
    out['T2'][f'one_minus_R_needed_t={t:g}s']=tau/t  # R=exp(-tau/t), loss/bounce
# T3 alpha audit
gs={'1':1,'1/2':.5,'2':2,'pi':math.pi,'1/pi':1/math.pi,'2pi':2*math.pi,
 '1/(2pi)':1/(2*math.pi),'4pi':4*math.pi,'1/(4pi)':1/(4*math.pi)}
out['T3']={}
for name,E in modes.items():
    S=me_MeV/E; combos=[]
    for k in (1,2):
        for gn,g in gs.items():
            pred=E*alpha**k*g; combos.append((abs(pred/me_MeV-1),f"alpha^{k}*{gn}",pred,pred/me_MeV))
    combos.sort()
    out['T3'][name]={'S_needed':S,'best3':[{'combo':n,'pred_MeV':p,'ratio_me':r,'err_pct':100*(r-1)} for _,n,p,r in combos[:3]],
                     'n_combos':len(combos),'n_within_1pct':sum(1 for x in combos if x[0]<0.01)}
out['T3']['alpha_identity_e2/(4pi_eps0_hbar_c)']=e*e/(4*math.pi*eps0*hbar*c)
out['T3']['alpha_meas']=alpha
wyler=(9/(8*math.pi**4))*(math.pi**5/(2**4*math.factorial(5)))**0.25
out['T3']['wyler_alpha']=wyler  # (9/(8pi^4))*(...)^1/4 is alpha; inverse is (9/8)pi^4*(...)^1/4
out['T3']['wyler_alpha_inv']=1/wyler
out['T3']['wyler_ppm_off']=(1/wyler/alpha_inv-1)*1e6
# T4 fold count
N=modes['box_L=a_pi_hbarc/a']/me_MeV
out['T4']={'N_needed_box':N,'N_times_alpha':N*alpha,'2pi':2*math.pi,
 'candidates':{n:{'N':v,'ratio_to_needed':v/N,'m_pred_over_me':N/v}
   for n,v in {'1/alpha':1/alpha,'pi/alpha':math.pi/alpha,'2pi/alpha':2*math.pi/alpha,
               '4pi/alpha':4*math.pi/alpha,'1/alpha^2':1/alpha**2}.items()}}
# identity check: alpha*hbar*c/(2a) vs m_e  <=> a vs r_e/2, r_e=alpha*hbar/(m_e c)
me_kg=me_MeV*MeV_J/c**2; r_e=alpha*hbar/(me_kg*c)
out['T4']['alpha_hbarc_over_2a_MeV']=alpha*hbarc_a_MeV/2
out['T4']['that_over_me']=alpha*hbarc_a_MeV/2/me_MeV
out['T4']['r_e_m']=r_e; out['T4']['a_over_(r_e/2)']=a/(r_e/2)
out['T4']['identity_ratio_product']=(alpha*hbarc_a_MeV/2/me_MeV)*(a/(r_e/2))  # =1 algebraically
# T5 bookkeeping numbers: pair threshold, voxel photon vs threshold
out['T5']={'pair_threshold_MeV':2*me_MeV,'box_mode_over_threshold':modes['box_L=a_pi_hbarc/a']/(2*me_MeV),
 'charge_2photon':0,'spin_2photon':'integer (Landau-Yang: no spin-1 state)'}
out['grade']='NOT SOLVED (identity + rhyme; see build md)'
print(json.dumps(out,indent=1))
with open(__file__.replace('_check.py','_summary.json'),'w') as f: json.dump(out,f,indent=1)
