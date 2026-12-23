# Export exact point coordinates + multiplicities for E3-E8 staircase projections
# Reuses the same construction as cpqr_staircase_drawings.py (2026-12-22)
import json
exec(open('/home/hatch/workspace/theory/scripts/cpqr_staircase_drawings.py').read().split('fig,axes')[0])
out={}
for name,xy,mult,color in panels:
    if 'U(1)' in name or 'nothing' in name: continue
    n=len(xy)
    out[name]={'color':color,'points':[[round(float(x),10),round(float(y),10)] for x,y in xy],
               'multiplicities':[int(m) for m in mult],'unique_points':n,
               'roots':int(sum(mult)),'chords_all_pairs':n*(n-1)//2}
    print(name,'unique',n,'roots',int(sum(mult)),'chords',n*(n-1)//2)
print('total chords',sum(v['chords_all_pairs'] for v in out.values()))
json.dump(out,open('/home/hatch/workspace/theory/staircase-data/staircase_coordinates.json','w'),indent=1)
print('written staircase_coordinates.json')
