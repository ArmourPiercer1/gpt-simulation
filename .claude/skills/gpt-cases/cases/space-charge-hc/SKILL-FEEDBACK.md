# SKILL-FEEDBACK — what the `gpt` skill should change after the space-charge-hc case

Written from the outside (I only used `.claude/skills/gpt/reference/` + the manuals).
Each item is backed by a measurement in `work/space-charge-hc/REPORT.md`.

## A. Wrong or missing facts in the reference

1. **"GPT has no space-charge field probe" is wrong.** Every `tout()` group carries
   `fEx fEy fEz fBx fBy fBz` = the space-charge E [V/m] and B [T] at the particle.
   Verified against momentum kicks: `E/kick` = 1.0003 (mean), 0.99997 (median),
   p10/p90 = 0.991/1.010. This makes the whole "kick the beam and infer E" dance
   unnecessary. Add a 5-line recipe (deck + analysis) to the space-charge reference.

2. **`MeshBoxAccuracy` (default 0.3) overrides `MeshBoxSize`.** Any box scan that does not
   pass `"MeshBoxAccuracy", 0` is measuring the automatic box, not the requested one.
   This cost one full grid in this case.

3. **Default `MeshNbunch` is `N^(1/3)`** (not a fixed number). At 20 k particles that is
   27 lines, i.e. 5.4 lines per sigma for the default 5-sigma box, which gives +1.8 % error
   at r = 0.9a on a *clean* test case. Document the ">= 6 lines per sigma of the box" rule
   and the doubling check.

4. **Reserved variable names** in decks: `q`, `Q`, `a`, `L`, `xymax` are rejected with
   confusing messages (`xymax` -> "syntax error" on that line; `Q`/`q` -> "q and Qtot have
   opposite sign"). List the reserved set.

5. **`setrxydist(set,"u",r0,rmax)`**: with `r0 = a/2, rmax = a` this is uniform *in area*
   (verified: 10 r^2-bins with exactly 2000 particles each). The manual's wording does not
   say this; say it, because it is the standard uniform-cylinder sampler.

6. **`quadrupole(ECS,"z",zpos,L,G)` — `zpos` is the element centre**, not the entrance.
   Measured: zpos = 0.3, L = 0.1 -> the kick runs from ~0.25 to ~0.35, with Enge fringe
   tails beyond both ends. State this; a 0.05 m misplacement is a different lattice.

7. **Element options do not accumulate.** Repeating the element name to add options
   (`sc(...); sc(option...)`) or aliasing into `sc` is not a thing; write an `if/else`
   chain in the deck (GPT decks have no arrays of option strings). Give the pattern.

8. **GDF children**: momentum components are `Bx By Bz` (they are beta, not gamma-beta) and
   `G` is gamma, so `gamma*beta_x = G*Bx`; there is no `GBx` child. Also all `tout()` sets
   are merged into a single block — probe particles must be identified by radius or ID.

9. **`accuracy(9)` is unusable for multi-element tracking.** A 0.42 m, 4-quadrupole slice
   with 10 k particles did not finish one cell in 5.5 min at accuracy 9; at accuracy 5 the
   same deck runs a 2-period, 0.84 m lattice in a few minutes. Recommend accuracy 3-5 for
   lattices and reserve 9 for single-element field measurements.

## B. Failure modes the skill must warn about (all new)

10. **Silent Poisson non-convergence.** `gpt: No convergence in Poisson solver` goes to
    stderr from the *internal iterative solver*; GPT keeps going, exits 0 and writes a
    field that is several % wrong. Counts: `BoundaryOpen` 0 warnings in 13 runs;
    Dirichlet 2-3 at 32 lines/5 sigma; **100** at 64 lines/20 sigma, and that cell is the
    only one that is less accurate than its coarser neighbour. Rule: `grep -c "No
    convergence" stderr` and throw the run away if non-zero. Prefer `BoundaryOpen`.
11. **Poisson solver stalls with *degenerate* boxes, not with `MeshBoxXYmax`.** Zero-charge
    probe rings and a 0.2 mm-radius cigar took > 20x longer or aborted (exit 1) after endless
    "No convergence". `MeshBoxXYmax` itself is fine: measured on a matched FODO beam,
    `MeshBoxXYmax 0.008` (just outside 5 sigma_x) shifts sigma_x by +0.04 %, and
    `MeshBoxXYmax 0.004` (inside the beam) by -3.0 % -- it clips the box correctly and does not
    abort (exit 0, 18 stage-3 runs, 0 "No convergence"). Ordinary option passing to `spacecharge3Dmesh`
    is not a failure mode.
12. **`setrmacrodist(set,"u",rmacro,0)` is mandatory** for `spacecharge3Dtree`,
    `spacecharge3D` and `spacecharge2Dline`: without it GPT dies with "Particle radii must
    be identical and positive" / "plummer radius must be positive". Two of the three
    solvers are unusable out of the box for this reason alone.
13. **`spacecharge2Dline` needs `Qtot` = current in A** (not charge) — the deck looks like
    a unit error and silently gives a meaningless field if you pass a charge.

## C. Analysis-side additions worth a page

14. For a bunch with L/2a ~ 2 the infinite-cylinder formula `rho r/(2 eps0)` is **10.6 %
    high** in slope and 18 % high at r = 1.5a. `spacecharge2Dline` reproduces exactly the
    infinite-cylinder answer (+11.3 % vs the finite reference) — that is the finite-length
    deficit, not a solver error. Write this down: it is the classic way to mis-validate a
    space-charge deck.
15. With 20 k macroparticles the *statistical* floor of the field at r = 0.9a is ~0.5-2 %,
    so mesh-convergence studies below that need more particles or fixed seeds (GPT has no
    `setseed` documented; same-seed particle sets are not reproducible across runs).

## D. Stage-3 additions (periodic FODO benchmark, 6.7 MeV / 75 mA)

16. **`addxdiv` / `addydiv` take *gamma-beta per metre*, not an angle per metre.** Manual eq.
    4.20 is `gamma-beta_x,new = gamma-beta_x,old + div*(x - xc)`. The matched correlation is
    therefore `div = -gamma*beta*alpha/beta = -gamma*beta*alpha*eps/sigma^2`, e.g. +0.1596 for
    `alpha_x = -1.877`, `eps_x = 2.93e-6`, `sigma_x = 2.03 mm`, `gamma*beta = 0.1197`.
    Writing the textbook `div = -alpha/beta` (rad/m) -- which an earlier deck in this case did --
    makes the initial correlation emittance ~1/(gamma*beta)^2 ~ 21x too large and is enough to
    blow the beam up. Symptom: a matched launch that "breathes" from the very first frame in a
    way no SC model reproduces.

17. **Do not calibrate a lattice with single-particle (`setstartpar`) tracking.** One particle
    through the quads acquires spurious kicks that depend on `gamma` chaotically (apparent
    reflection and `G`-dependence that no hard-edge model explains), and the 1-particle GDF block
    contains **two** rows (a reference plus the particle), so moment code silently mixes them.
    Calibrate with a many-particle **centroid** instead: 1000 particles with `<x> = 1 mm`,
    `sigma = 10 um`, read `<x>(s)`, `<x'>(s)`, fit the transfer matrix. That test gives
    `M11 = -1.0879` vs `-1.0872` for the hard-edge model -- 0.2 % -- and is reproducible.
    A covariance fit of a 3-D SC run against a 2-D envelope is *not* a calibration: it biased
    `G_eff` by 5 % here.

18. **`quadrupole` sign convention and defaults.** `quadrupole("wcs","z",zpos,L,G)` is
    **hard-edge** unless `b1` is given (the `b1` argument is the fringe/Enge switch), and `zpos`
    is the **centre**. `G > 0` focuses **x** in the decks shipped here; the manual tutorial's
    "positive G focuses y" is the electron convention and misleads proton decks. Verify with a
    centroid kick before trusting a lattice polarity.

19. **The three "option aborts" (`MeshBoxXYmax`, `BeamScale`, `SolverAcc`) do not abort in
    `spacecharge3Dmesh`.** All three run to completion (exit 0) and have measurable effects:
    `MeshBoxXYmax 0.004` -> -3.0 % in sigma_x (correct clipping), `MeshBoxXYmax 0.008` -> +0.04 %,
    `BeamScale 0.1 10` -> < 1e-4 (the bunch aspect ratio ~5.9 is already inside the range),
    `SolverAcc 1e-6` -> -6e-5 (the default is already converged). The only failure found is a
    **syntax error**: any option passed to `spacecharge3D()` (point-to-point) is rejected with
    `gpt: Error: Syntax: spacecharge3D(["[Single|Mixed|Double]Precision"])`. Document the option
    table per solver, because this is the likely origin of the "aborts on every deck" folklore.

20. **Passing `MeshBoxAccuracy` is not the same as omitting it, and a non-positive value is
    expensive.** On the 49-frame FODO deck the same physics ran 13 s with the option omitted
    (default 0.3) and > 90 s at 500 particles with `MeshBoxAccuracy,0`; with `MeshBoxAccuracy,-1`
    a 2000-particle run did not finish in 12 min. Omit the option when you want the default --
    don't pass `-1` as a placeholder. With 49 output frames the per-solve cost is multiplied by
    49, so "1 s per solve" advice must be read as per-frame, not per-run.

21. **The 3-D ellipsoid envelope coefficient is 20 % weaker than the coasting 2-D one.** For a
    uniformly filled ellipsoid `sigma_i = a_i/sqrt(5)`, so the rms envelope term is
    `2 K f_i N_i / (5 (sigma_x + sigma_y))` (f ~ 0.96-0.97, N the depolarisation factors), not
    `2K/(a b)` with `a = 2 sigma`. Using the 2-D form (or `a = 2 sigma` in the KV form)
    overestimates the SC defocusing and produces a "matched" launch that is visibly mismatched.
    Provide the ellipsoid form in the reference next to the KV one.

22. **Weak SC at LEDA emittances is a fact, not a bug.** A symmetric FODO at 61.85 deg/period
    with `eps = 2.93/3.23 mm mrad` at 75 mA has matched tunes 57.7/57.8 deg, i.e. eta = 0.93.
    The strong-SC regime (eta ~ 0.5) needs ~0.1-0.2 mm mrad at this current. A case that claims
    "strong space charge" at mm-mrad emittances is claiming the wrong thing; the benchmark value
    is in the *method* (matched launch + per-period envelope comparison), not in eta.

23. **A finite bunch length limits how well any 2-D-like envelope model can match tracking.**
    `c = 26.8 mm` against `Lq = 100 mm` and `L = 840 mm` gives a bounded +-10 % x-plane
    breathing and a few-% rms-emittance oscillation that does not grow over 6 periods
    (period-6 sigma = 2.0317 mm vs 2.0311 mm at launch). Do not "fix" this by re-tuning the
    launch: it is slice-dependent 3-D SC, and the honest statement is "5 % mean, 11 % max".
