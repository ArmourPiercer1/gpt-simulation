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
11. **Poisson solver stalls with mostly-empty boxes.** Decks with zero-charge probe rings,
    a 0.2 mm-radius cigar, or `MeshBoxXYmax` either took > 20x longer or aborted (exit 1)
    after endless "No convergence". Anyone who wants the *exterior* field (r > a) must
    expect this; the workaround is undocumented.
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
