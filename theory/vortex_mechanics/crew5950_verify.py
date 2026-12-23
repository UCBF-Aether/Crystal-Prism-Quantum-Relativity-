#!/usr/bin/env python3
"""Independent rerun Crew 5950: Decimal-free, different route (MeV-fm units)."""
import json, math
s=json.load(open(__file__.replace('_verify.py','_summary.json')))
hbarc=197.3269804  # MeV fm
a_fm=1.372937; me=0.51099895; al=1/137.035999084
checks={}
checks['box_MeV']=abs(math.pi*hbarc/a_fm - s['T2']['modes_MeV']['box_L=a_pi_hbarc/a'])<1e-4
checks['N_needed']=abs(math.pi*hbarc/a_fm/me - s['T4']['N_needed_box'])<1e-3
checks['alpha_hbarc_2a_ratio']=abs((al*hbarc/a_fm/2)/me - s['T4']['that_over_me'])<1e-6
checks['wyler_inv']=abs((8*math.pi**4/9)*(math.pi**5/(16*120))**-0.25 - s['T3']['wyler_alpha_inv'])<1e-9
checks['invariant_headon']=abs(2*0.255499475 - s['T1']['E=0.255499475,th=180'])<1e-12
checks['identity_product_1']=abs(s['T4']['identity_ratio_product']-1)<1e-12
checks['no_combo_within_1pct']=all(v['n_within_1pct']==0 for k,v in s['T3'].items() if isinstance(v,dict))
print(checks); assert all(checks.values()); print('VERIFY PASS', len(checks))
