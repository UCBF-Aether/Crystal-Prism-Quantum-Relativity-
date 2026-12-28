# Algorithm

Input: JSON {"A_roots":[...],"D_roots":[...],"E_roots":[...]} sorted or
unsorted root indices 0..239 under the fixed ordering.

1. Validate: integer indices, range, no duplicates, counts 72/112/72,
   exact family membership. Reject with reason otherwise.
2. Compute signature, core type, L, bit b from root sets only.
3. Look up (signature,type,b) in the 22-row table.json. This is a
   profile-keyed map derived and certified once, not an input-keyed
   orbit label: two inputs with the same profile necessarily share an
   orbit (Theorem), and the algorithm never sees an orbit label for the
   input itself.
4. Emit certificate: input encoding + SHA-256, computed profile, orbit
   ID, orbit size/stabilizer, canonical representative, ambiguity note,
   verification witness (equivalent profile witness by default;
   constructive Weyl word with --witness).

Complexity: preprocessing builds families once (~11 s, 2,215 subsystem
masks) and loads a 22-row table (~60 KB with representatives). Per input
after preprocessing: O(240) bit operations for intersections plus
component labelling on at most 56 leftover/core roots; certificate a few
KB. Witness construction adds A-family BFS plus stabilizer BFS over at
most 45,360 block pairs; measured seconds-scale, optional.

CLI: python3 reconstruct.py input.json [--witness]
     python3 reconstruct.py --demo-orbit N [--witness]
