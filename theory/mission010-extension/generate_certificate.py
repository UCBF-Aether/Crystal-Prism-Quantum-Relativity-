#!/usr/bin/env python3
"""Mission 010 generator: 66 extension censuses, collision pipeline."""
import collections, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from extension_core import *
HERE=Path(__file__).resolve().parent
TABLE009=HERE.parent/'crew6078_mission009_reconstruction'/'table.json'
def main():
    fam=families();rows009=json.loads(TABLE009.read_text())['rows']
    cert={'mission':'010 extension orbits','redefinition':'Mission 010 redefined from independent verification at scale to fourth-subsystem extension orbits by Cory explicit order',
      'hypotheses':['H1 family completeness 960/135/1120','H2 Missions 006-009: 22 triple orbits, signature+type+bit reconstruction','H3 stabilizer orbit correspondence for quadruples'],
      'parents':[],'extensions':[],'collisions':{}}
    table={'description':'Mission 010 reconstruction: parent orbit + fourth family + P3 profile hash -> extension orbit. Keyed by invariant profile, never by input quadruple.','rows':[]}
    gid=0
    for row in rows009:
        rep=row['canonical_representative'];a=mask_of(rep['A_roots']);d=mask_of(rep['D_roots']);e=mask_of(rep['E_roots'])
        gens,order=stabilizer_generators(a,d,e)
        assert order==row['stabilizer'],(row['orbit_id'],order,row['stabilizer'])
        cert['parents'].append({'parent_orbit':row['orbit_id'],'signature':row['signature'],'type':row['type'],'bit':row['bit'],
          'stabilizer_order':order,'stabilizer_generators_root_perms':gens,'representative':rep})
        for fname in 'ADE':
            famlist=fam[fname];index=fam[fname+'_index']
            # generator action on family indices
            gen_idx=[[index[act(m,g)] for m in famlist] for g in gens]
            seen=[False]*len(famlist);orbits=[]
            for i in range(len(famlist)):
                if seen[i]: continue
                stack=[i];seen[i]=True;orb=[]
                while stack:
                    u=stack.pop();orb.append(u)
                    for arr in gen_idx:
                        v=arr[u]
                        if not seen[v]: seen[v]=True;stack.append(v)
                orbits.append(orb)
            assert sum(len(o) for o in orbits)==len(famlist)
            orbits.sort(key=lambda o:min(members(famlist[i]) for i in o))
            census_rows=[]
            for orb in orbits:
                gid+=1
                rep_i=min(orb,key=lambda i:members(famlist[i]));x=famlist[rep_i]
                levels=profile_levels(x,a,d,e);hashes=[sha(l) for l in levels]
                assert order%len(orb)==0
                er={'extension_orbit':gid,'parent_orbit':row['orbit_id'],'fourth_family':fname,
                  'size':len(orb),'quadruple_stabilizer_order':order//len(orb),
                  'representative_family_index':rep_i,'representative_roots':members(x),
                  'base_profile':levels[0],'profile_hashes':hashes}
                cert['extensions'].append(er);census_rows.append(er)
                table['rows'].append({'parent_orbit':row['orbit_id'],'fourth_family':fname,
                  'p3_hash':hashes[3],'extension_orbit':gid,'size':len(orb),
                  'quadruple_stabilizer_order':order//len(orb),'representative_roots':members(x)})
            # collision pipeline at each level
            for level in range(4):
                groups=collections.defaultdict(list)
                for er in census_rows: groups[er['profile_hashes'][level]].append(er)
                coll=[v for v in groups.values() if len(v)>1]
                key=f'P{level}'
                cert['collisions'].setdefault(key,[]).extend([
                  {'parent_orbit':row['orbit_id'],'fourth_family':fname,
                   'extension_orbits':[v['extension_orbit'] for v in grp],
                   'sizes':[v['size'] for v in grp],
                   'quadruple_stabilizers':[v['quadruple_stabilizer_order'] for v in grp],
                   'shared_profile_hash':grp[0]['profile_hashes'][level],
                   'shared_base_profile':grp[0]['base_profile'] if level==0 else None,
                   'resolved_at_level':next((L for L in range(level+1,4)
                     if len({v['profile_hashes'][L] for v in grp})==len(grp)),None)}
                  for grp in coll])
            print(row['orbit_id'],fname,len(orbits),'collP0',sum(1 for v in collections.Counter(er['profile_hashes'][0] for er in census_rows).values() if v>1),flush=True)
    cert['totals']={'extension_orbits':gid,
      'by_family':{f:sum(1 for er in cert['extensions'] if er['fourth_family']==f) for f in 'ADE'},
      'collision_classes':{k:len(v) for k,v in cert['collisions'].items()}}
    (HERE/'certificate.json').write_text(json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n')
    (HERE/'table.json').write_text(json.dumps(table,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(cert['totals'],indent=2))
if __name__=='__main__': main()
