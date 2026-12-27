# Crew 6008C prereg (diagnostic, seen anchors from 6007B)
Question: derive aperture excess turn-on for R200 from field/vortex
profile, not R500 formula reused at R200 (6007B upgrade).
Anchors: Perseus, sample mean, low-fgas group (6007B inputs, seen).
Candidates frozen before final run:
 A 6007B reuse: B=1+N_enc*mult(N_enc), N_enc=R/Ra0(<R).
 B fixed-total saturated: Vf,mult from total baryons Mb(<R200),
   B-1=mult*Vf^2*R/(G*Mb(<R)), T=1.
 C B x turn-on T(R)=(1-exp(-(R/r0)^beta))^2, r0=Ra0,tot and
   r0=0.355*Ra0,tot (6003C Bullet scale, named setting).
 D C(r0=0.355Ra0,tot) x suppression S=min(1,N_enc^-1/4).
   Exponent 1/4 is a candidate, NOT claimed derived; sensitivity
   p=0,1/8,1/4,1/3,1/2 reported. Seen-anchor diagnostic only.
Bar for SUPPORT: D |err|<=15% both apertures all 3 anchors AND
beats A on median/mean/worst across 6 legs. Else PARTIAL.
Ledger untouched regardless.
