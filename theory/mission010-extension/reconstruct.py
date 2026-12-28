#!/usr/bin/env python3
"""Mission 010 reconstruction: quadruple -> parent orbit + extension orbit.
Uses invariant profiles only; no input-keyed labels."""
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from extension_core import *
HERE=Path(__file__).resolve().parent
TYPE={(30,):'A5',(20,2):'A4+A1',(20,):'A4',(6,6,2):'A2+A2+A1',(12,2):'A3+A1',
(6,6):'A2+A2',(12,):'A3',(6,2,2):'A2+A1+A1',(6,2):'A2+A1',(2,2,2):'A1+A1+A1'}
EXPECTED={'A':72,'D':112,'E':72}
class InvalidInput(ValueError): pass
def validate(name,idxs):
    if not isinstance(idxs,list) or any(not isinstance(i,int) or isinstance(i,bool) for i in idxs):
        raise InvalidInput(f'{name}: root indices must be a list of integers')
    if any(i<0 or i>239 for i in idxs): raise InvalidInput(f'{name}: root index out of range')
    if len(set(idxs))!=len(idxs): raise InvalidInput(f'{name}: duplicate roots')
    if len(idxs)!=EXPECTED[name]: raise InvalidInput(f'{name}: expected {EXPECTED[name]} roots, got {len(idxs)}')
    m=mask_of(idxs)
    if m not in families()[name+'_index']: raise InvalidInput(f'{name}: not an admissible family member')
    return m
def parent_orbit(a,d,e):
    core=a&d&e;pat=pattern(core)
    if pat not in TYPE: raise InvalidInput('base triple type not admissible')
    sig=[pop(a&d),pop(a&e),pop(d&e)];left=pattern((a&d)&~core);bit=int(max(left)>=15)
    rows=json.loads((HERE.parent/'crew6078_mission009_reconstruction'/'table.json').read_text())['rows']
    for r in rows:
        if r['signature']==sig and r['type']==TYPE[pat] and r['bit']==bit: return r['orbit_id'],sig,TYPE[pat],bit
    raise InvalidInput('base profile not attainable')
def reconstruct(a_i,d_i,e_i,x_i,fourth):
    if fourth not in 'ADE': raise InvalidInput('fourth family must be A, D, or E')
    a=validate('A',a_i);d=validate('D',d_i);e=validate('E',e_i);x=validate(fourth,x_i)
    parent,sig,typ,bit=parent_orbit(a,d,e)
    levels=profile_levels(x,a,d,e);hashes=[sha(l) for l in levels]
    table=json.loads((HERE/'table.json').read_text())['rows']
    match=[r for r in table if r['parent_orbit']==parent and r['fourth_family']==fourth and r['p3_hash']==hashes[3]]
    if len(match)!=1: raise InvalidInput(f'P3 profile matched {len(match)} extension orbits')
    r=match[0]
    return {'parent_orbit':parent,'parent_signature':sig,'parent_type':typ,'parent_bit':bit,
      'fourth_family':fourth,'base_profile':levels[0],'profile_hashes':hashes,
      'extension_orbit':r['extension_orbit'],'extension_orbit_size':r['size'],
      'quadruple_stabilizer_order':r['quadruple_stabilizer_order'],
      'canonical_representative_roots':r['representative_roots'],
      'ambiguity':'extension orbit identified relative to parent triple orbit, not the original quadruple'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',nargs='?')
    ap.add_argument('--demo',type=int,help='extension orbit id demo')
    args=ap.parse_args()
    try:
        if args.demo:
            cert=json.loads((HERE/'certificate.json').read_text())
            er=next(r for r in cert['extensions'] if r['extension_orbit']==args.demo)
            parent=next(p for p in cert['parents'] if p['parent_orbit']==er['parent_orbit'])
            rep=parent['representative']
            out=reconstruct(rep['A_roots'],rep['D_roots'],rep['E_roots'],er['representative_roots'],er['fourth_family'])
        elif args.input:
            data=json.loads(Path(args.input).read_text())
            out=reconstruct(data['A_roots'],data['D_roots'],data['E_roots'],data['X_roots'],data['fourth_family'])
        else: ap.error('give input JSON or --demo N')
    except (InvalidInput,KeyError,StopIteration) as exc:
        print(json.dumps({'error':str(exc)}),file=sys.stderr);return 2
    print(json.dumps(out,indent=2));return 0
if __name__=='__main__': sys.exit(main())
