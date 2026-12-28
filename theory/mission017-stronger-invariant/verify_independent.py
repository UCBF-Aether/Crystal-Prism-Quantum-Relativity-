#!/usr/bin/env python3
"""Independent checks: certificate totals, CE partition, refinement."""
import json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'search'))
from partition_test import layers
checks=[]
def ck(name,cond): checks.append((name,bool(cond))); print(name,'PASS' if cond else 'FAIL')
g=json.load(open(HERE/'search/genuine_results.json'))['totals']
ck('pooled 83 labels', g['pooled_classes']==83 and g['pooled_labels_sep']==83)
ck('genuine 301 final', g['genuine_classes']==301 and g['genuine_final_sep']==301)
ck('outer 1379 detector', g['outer_classes']==1379 and g['outer_detector_sep']==1379)
ck('total 1763', g['pooled_classes']+g['genuine_classes']+g['outer_classes']==1763)
ck('single layers genuine', (g['genuine_B_sep'],g['genuine_hist_sep'],g['genuine_cov_sep'],g['genuine_step2_sep'],g['genuine_triple_sep'])==(75,114,112,120,280))
a=json.load(open(HERE/'search/adversarial_results.json'))
ck('adversarial 180k zero', a['trials']==180000 and a['found']==[])
for name,x,y,k in [('CE1',[2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0],[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0],4),
('CE2',[4,2,2,2,2,2,2,0],[3,3,3,1,3,1,1,1],3)]:
    for t in range(3):
        Lx,Ly=layers([v+t for v in x],k),layers([v+t for v in y],k)
        ck(f'{name} pad{t} E equal Hist differs', Lx['E']==Ly['E'] and Lx['hist']!=Ly['hist'])
        # refinement: B,E from Hist
        ncol=1<<k
        B=[[sum(h[c] for h in Lx['hist'][b]) for c in range(ncol)] for b in range(ncol)]
        E=[sum(sum(v*v for v in h) for h in Lx['hist'][b]) for b in range(ncol)]
        ck(f'{name} pad{t} Hist determines B,E', tuple(map(tuple,B))==Lx['B'] and tuple(E)==Lx['E'])
Lx,Ly=layers([4,2,2,2,2,2,2,0],3),layers([3,3,3,1,3,1,1,1],3)
ck('CE2 B,bispec equal trispec differs', Lx['B']==Ly['B'] and Lx['bispec']==Ly['bispec'] and Lx['trispec']!=Ly['trispec'])
ck('CE2 xhat sign', Lx['xhat'][-1]==4 and Ly['xhat'][-1]==-4)
print(f"{sum(c for _,c in checks)}/{len(checks)} PASS")
assert all(c for _,c in checks)
