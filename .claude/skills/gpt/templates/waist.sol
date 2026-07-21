# gdfsolve spec: find a waist at z=1 m by driving CSalphax=CSalphay=0 (root-finding).
# Pairs with gdfsolve_waist.in.  Root-finding (a zero) is faster/more robust than
# minimizing stdx/stdy (an optimum) — see reference/scan-optimize.md.

[VARIABLES]
Q1 = 3 ;              # start value
Q1.absdelta = 0.01 ;  # initial step (the #1 knob to tune)
Q1.min = 0 ;          # keep Q1 positive

Q2 = -3 ;
Q2.absdelta = 0.01 ;
Q2.max = 0 ;          # keep Q2 negative

[CONSTRAINTS]
CSalphax = 0 ;        # horizontal waist ...
CSalphax.position = 1 ;   # ... at z = 1 m (deck has a screen there)
CSalphax.abstol = 0.05 ;

CSalphay = 0 ;        # vertical waist
CSalphay.position = 1 ;
CSalphay.abstol = 0.05 ;
