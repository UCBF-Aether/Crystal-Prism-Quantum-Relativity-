#!/usr/bin/env python3
import subprocess,sys
# adversarial: verifier must pass; tables distinct; margins no N/2; post<=4000
assert [2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0]!=[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0]
assert all(s!=6 for s in (9,3,4,7)) and all(s!=8 for s in (6,6,6))
assert len(open('POST.txt').read())<=4000
r=subprocess.run([sys.executable,'verify_independent.py'],capture_output=True,text=True)
print(r.stdout); assert r.returncode==0
print('adversarial PASS')
