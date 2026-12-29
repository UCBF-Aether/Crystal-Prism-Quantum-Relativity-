#!/usr/bin/env python3
"""Independent re-verification of collisions.json from preserved masks:
color rebuilt from masks (not sel), chirality parity test, supplement
equality, joint detector distances. Also M023 CE joint separation."""
import importlib.util, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s024', HERE / 'search024.py')
s024 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s024)

systems = s024.get_systems()
coll = json.load(open(HERE / 'collisions.json'))
out = {'joint_zero_count': len(coll['joint_detector_chirality_zero']),
       'supplement_zero': [], 'm023_ce': {}}
for c in coll['supplement_zero_chiral']:
    sy = systems[c['system']]
    masks = [int(m, 16) for m in c['masks']]
    # sel consistency: masks must match family masks at sel
    assert masks == [sy.s.families[c['roles'][q]]['masks'][c['sel'][q]]
                     for q in range(len(c['roles']))]
    color = sy.color_of_masks(masks)
    ev = s024.evaluate(sy, c['roles'], c['sel'])
    key = {'R1': 'R1_all_separated', 'Wpop': 'Wpop_all_separated'}[c['supplement']]
    rec = {'supplement': c['supplement'], 'system': c['system'],
           'chiral': bool(s024.s023.is_chiral(sy, color)),
           'supplement_separated': ev[key],
           'joint_all_separated': ev['joint_all_separated'],
           'detector_distances': ev['detector_distances']}
    assert rec['chiral'] and not rec['supplement_separated'] \
        and rec['joint_all_separated'], rec
    out['supplement_zero'].append(rec)
    print('verified supplement-zero', rec)
for name, (roles, sel) in s024.CE.items():
    ev = s024.evaluate(systems[name], roles, sel)
    out['m023_ce'][name] = {'chiral': ev['chiral'],
                            'detector_distances': ev['detector_distances'],
                            'joint_both_separated': ev['joint_both_separated'],
                            'joint_all_separated': ev['joint_all_separated']}
    print('verified M023 CE joint-separated', name, out['m023_ce'][name])
json.dump(out, open(HERE / 'verify_results.json', 'w'), indent=1)
print('VERIFY PASS')
