import numpy as np, math, itertools
from collections import Counter, deque
exec(open('/home/hatch/workspace/theory/staircase-data/a4_e3.py').read())
# unique E3
rare3=min(e3sigs,key=lambda s:e3sigs[s])
e3=[S for S in e3subs if signature(np.isin(np.arange(240),list(S)))==rare3][0]
print('unique E3 roots:')
for i in sorted(e3): print(' ',R[i])
# does it contain colour A2 roots r0,r1?
print('contains r0',index[tuple(r0)] in e3,'contains r1',index[tuple(r1)] in e3)
# A2 factor of E3: roots with dot -1 pairs
for i in sorted(e3):
    for j in sorted(e3):
        if abs(R[i]@R[j]+1)<1e-9: print('A2 pair',R[i],R[j])
