#!/usr/bin/env python3
"""Adversarial: outer pair Aut-layers equal, detector differs; CE2 H equal."""
import json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'search'))
import evaluate_layers as ev
from evaluate_genuine import detector
from partition_test import layers
r=json.load(open(ev.M015/'results.json'))
c=[x for x in r['configs'] if x['config_id']==89][0]
reps=c['expanded_collision_rows'][:2]
sy=ev.Sys('D6')
lays=[sy.layers([int(x,16) for x in row['masks_hex']]) for row in reps]
assert lays[0]['B']==lays[1]['B'] and lays[0]['hist']==lays[1]['hist']
assert lays[0]['energy']==lays[1]['energy']
d=[detector(sy,[int(x,16) for x in row['masks_hex']],sy.s.families['A5_a']['masks']) for row in reps]
assert d[0]!=d[1], 'detector must separate outer pair'
print('outer pair: B/Hist/E equal, detector differs PASS')
Lx,Ly=layers([4,2,2,2,2,2,2,0],3),layers([3,3,3,1,3,1,1,1],3)
assert Lx['B']==Ly['B'] and Lx['E']==Ly['E'] and Lx['hist']!=Ly['hist']
print('CE2: H equal, Hist differs PASS')
print('adversarial all PASS')
