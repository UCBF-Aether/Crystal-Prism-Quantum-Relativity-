# Unified reconstruction algorithm

Input JSON {A_roots,D_roots,E_roots,X_roots,fourth_family}; no parent
label. One engine for all fourth families.
1. Validate counts 72/112/72(/112) and exact family membership; reject
   malformed/non-member inputs with reasons.
2. Compute parent signature/type/bit from (a,d,e); recover parent orbit.
3. Compute all profile blocks from root sets only; complete profile hash
   and minimal key color_energy_nox hash.
4. Look up minimal key in table.json (4,453 rows, keyed by invariant
   profile only); verify row parent/family and complete-profile hash
   agree with computed values (parent-extension compatibility).
Output parent orbit, extension orbit, size, quadruple stabilizer,
canonical representative roots, minimal key, block hashes.
Complexity: one-time family generation ~11 s; per input O(240*16)
popcounts; table ~2 MB JSON. Generator ~74 s; independent verifier
~111 s; adversarial suite ~15 s.
