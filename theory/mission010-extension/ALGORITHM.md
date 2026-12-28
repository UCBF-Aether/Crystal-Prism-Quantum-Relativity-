# Reconstruction algorithm

Input JSON {A_roots,D_roots,E_roots,X_roots,fourth_family}.
1. Validate counts 72/112/72 and exact family membership; reject with reasons.
2. Parent orbit from Mission 009 signature+type+bit.
3. Compute P0-P3 profiles from root sets only; hash P3.
4. Look up (parent, fourth family, P3 hash) in table.json (4,453 rows).
Output extension orbit, size, quadruple stabilizer, canonical
representative roots, base profile, profile hashes.
Complexity: one-time family generation ~11 s; per input O(240*16)
popcounts for degree sequence plus table lookup. Certificate/table
storage ~6.6 MB JSON. Generator ~2 min; independent verifier ~2 min.
