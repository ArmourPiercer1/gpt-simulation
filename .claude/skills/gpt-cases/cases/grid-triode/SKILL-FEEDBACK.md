# SKILL-FEEDBACK — gpt skill, from the grid-triode case

Every item below cost me time in this build; each is stated as symptom → cause → what the skill should
say. Ordered by cost.

## BEM (GPT-BEM.md / gpt-bem SKILL)

1. **`writeSTL(solid, "f.stl", angle)` writes metres even when the geometry was drawn in mm.**
   Symptom: I could not tell whether BEMsolve/BEMcharges share the mm convention of the drawing.
   Checked by reading the STL bounding box: a slab drawn as `{-0.25,-0.1,-0.1}` mm comes out as
   `±0.00025, ±0.0001` — metres. So the whole BEM chain is SI; only `BEMdraw`'s input is user-scaled.
   Say this in one line: *"draw in mm, everything BEMdraw writes and everything BEMsolve/BEMcharges
   reads is SI metres."*

2. **`BEMmesh` does not refine a coarse flat plane.** Symptom: a 196-facet cathode face came out of
   `BEMmesh -s 20 -l 0.002 -u 0.02` as 12 facets, silently. `-l`/`-u` act only where another electrode
   is near (field-driven refinement), so a lone plane is coarsened, never refined. Consequence: the
   imported field is wrong by factors of 2-4 and ∫E dz does not close (I got 3.5 kV from a 5.07 kV
   model). This deserves an explicit warning — it is the single most damaging silent failure I hit.

3. **`subdivide` + `extrude` makes a mesh `BEMmesh` rejects.** The natural cure for (2) is
   `aarect -> subdivide 2^8 -> extrude h`. `BEMmesh` answers
   `Error: Unsupported mesh topology` and stops. So there is *no* documented route to a finely
   discretised planar electrode → any BEM model with plane electrodes is stuck at 2 triangles/face.
   Either document a working recipe (e.g. build the plane as an `array` of small boxes, or accept a
   `scattermesh` slab) or state the limitation.

4. **`subdivide N` works only on a single face, not on solids**, and `extrude` takes a scalar/range,
   never a vector (`extrude {a,b}` is a range). Both are one-line facts I found by trial.

5. **`BEMsolve` fails on thin slabs with `Error: Excessive triangle-triangle interaction (~92% overlap)`.**
   Symptom: a 20 µm-thick plane electrode produced sliver side faces that the solver reads as
   overlapping. Cure found by experiment: thicken the slab to 0.1 mm. The message does not mention
   thickness or aspect ratio; it should.

6. **`BEMsolve` cost, so the user can plan.** 12 184 triangles took **5 m 27 s** on 4 cores, with
   warnings about 4.5 % "problematic triangles" and a max off-axis matrix coefficient of 0.757. No
   timing guidance exists in the skill; a table (triangles → wall time) would let one size a model
   before drawing it.

7. **There is no `->` line continuation.** A `->` at the start of a continuation line is a syntax error;
   long `BEMcharges(...)` calls must be one physical line. (I hit `Error: syntax error` on a wrapped
   call.) Also: `BEMcharges` does *not* accept a pre-built comma-list variable
   (`elec = "a.stl",1,"b.stl",0 ; BEMcharges(...,elec)`) — the pairs must be literal.

8. **The BEM→GPT field-probe recipe is buried and is the most useful thing in GPT-BEM.md.** What works:
   `setparticles("obs", n, me, 0, 0)` (q = 0 so nothing moves), `setstartline(...)`, `accuracy(1)`,
   `tout(0)`. **0.6 s per probe line** vs 5.5 min for the solve — this is how one *checks* a BEM model
   cheaply, and it should be a headline recipe, not a footnote. Note `tout(0)` prints a harmless
   "Tout at 0.000000e+00 ignored" warning yet still writes the block; `tout(1e-14)` alone is
   `Error: Invalid arguments`.

9. **Probe lines must not pass through a conductor.** My first probe ran along x = 0, i.e. *through the
   wire's axis*, and produced a ±80 MV/m spike that dominated the plot. Sampling inside a conductor is
   not flagged. A one-sentence warning would save a whole diagnostic cycle.

## Space charge / CL

10. **`spacecharge3Dmesh`'s bounding box is not the electrode geometry, and that silently invalidates a
    diode test.** The manual line that matters is easy to miss: `"Cathode"` *by itself* sets a Dirichlet
    plane at **z = 0** and truncates the box at z < 0, so the near plane is always right; the **far** plane
    is at `mean_z + Nstd·σ_z`. Symptoms I hit, all measured: the far plane ended up ≈1 mm past a 0.15 mm
    gap, the field came out flat at ≈−1.0 MV/m (1.6 × ballistic) and `∫E dz` gave −113 V instead of −70 V.
    What the skill should say, in this order:
    - the box is **only** changed by `MeshBoxAccuracy` in practice: **`"MeshBoxAccuracy",0` is silently
      ignored** (the default 0.3 acts). Measured: `MeshBoxSize` 1 / 5 / 20 with `macc = 0` gave far planes of
      1003 / 1006 / 1010 µm (0.7 % apart); the box also grows with the *transverse* bunch size
      (R = 2 mm → 1006 µm, R = 4 mm → 1699 µm). Set `"MeshBoxAccuracy",1e9` and size the box explicitly.
    - `Nstd` must be computed from the **moments of the distribution actually loaded**:
      `Nstd = (d − mean_z)/σ_z`. A uniform fill of 0…d gives √12/2 = 1.732, but a *truncated* CL profile
      (ρ ∝ z^(−2/3) sampled from z = 1 µm) has mean = 45.8, σ_z = 43.4 µm ⇒ Nstd = 2.404. Using 1.732 there
      left the far plane at 120 µm (30 µm short) and **450 of 4000 particles fell outside the solved region**,
      reading exactly the applied −V/d. Detect this: `count(|fEz + V/d| < 1)`.
    - `"BoundaryOpen"` removes the anode induction (∫E dz = −113 V vs −70 V); `"BoundaryXYpipe"` **crashes**
      (`cputime = −1`, empty gdf); `"BoundaryXperiodic"` is "not implemented".
    **`pour` nothing into the deck blindly**: with the box on [0, d] the same prescribed CL column gives
    ∫E dz = −69.79 V (−0.3 %) against −70 V, and E_z = E_CL to 0.4 % at z = 75 µm.
    Also: **`tout` blocks are also named `time`** — only `position` screens carry their own name — so find
    them with `'fEz' in [c['name'] for c in block['children']]`.

11. **The CL field is right where the density is smooth and systematically weak where ρ diverges; refining
    z does not fix it.** Measured on the prescribed CL column (error = (GPT − E_CL)/|E_CL|): +74 % at z = 1 µm,
    +44 % at 5 µm, +32 % at 8 µm, +23 % at 12 µm, +15 % at 20 µm, +7 % at 40 µm, **+0.4 % at 75 µm, −4.4 % at
    120 µm, −1.6 % at 145 µm**, with ∫E dz = −69.79 V. nzb = 40 / 80 / 160 agree to ≤ 1 percentage point, so
    this is **converged and still wrong**: charge is deposited on cell corners, so a z^(−2/3) singularity is
    smeared forward no matter how fine the mesh (Δz = 3.75 µm at nzb = 40, 0.94 µm at 160 — the first cell
    always carries the singular part). Practical rule for the skill: a mesh Poisson solve cannot validate a
    CL *profile* closer than ~25 % of the gap from the cathode; quote z ≳ d/3 and the integral, and do not
    present a 5 % CL validation. Related trap: **a Gaussian transverse profile gives 1.84 × the 1-D field**
    (central density 2 × the πR² average) with the solver working perfectly — for a 1-D comparison the
    transverse profile must be a **uniform slab/square**, and the square's half-width must be small enough
    that `Nstd·σ_x` exceeds it.

12. **A prescribed CL column is dynamically consistent but does not *predict* I_CL.** Launch
    `Q = I_CL·T_em` and let it evolve: the flux Σq v_z/2h through planes at z = 30…145 µm came out
    2.17 A against 2.187 A prescribed (**−0.8 %**, per-plane scatter ±8 % at 4000 macroparticles), all
    particles transited in one `T_em`, and **no virtual cathode** formed (0 reflected). That is a
    consistency check, not a current prediction: `I_CL` entered as an input. The skill should say plainly
    that a Child–Langmuir *current* cannot be validated this way — only a space-charge-limited **emission
    model plus a scan of injected current to locate the knee** would do it, and `spacecharge3Dmesh` has
    no electrode-voltage option at all.

13. **There is no self-consistent emitter.** `setcathode`/`startcathode` are obsolete (→
    `setcurvature`), and nothing sets E = 0 at a surface. Every "emit and see" study is therefore a
    calibration exercise, which should be stated up front: the skill's own guidance ("every stage is a
    number") is right, but the CL *validation* case needs the injection fix above to be worth running.

## Environment / harness

14. **Command-line parameter overrides are silently ignored unless the deck guards them.** Verified minimal
    deck: `if(!defined(Va)) Va = 1.0 ; if(!defined(v_a)) v_a = 2.0 ; outputvalue("read_A",Va) ;
    outputvalue("read_b",v_a) ;`
      - `gpt deck.in Va=5` → read_A = 5.0, read_b = 2.0
      - `gpt deck.in v_a=5` → read_A = 1.0, read_b = 5.0
      - with the guards *removed* (`Va = 1.0 ; v_a = 2.0 ;`) both overrides do **nothing**: 1.0 / 2.0, exit 0,
        no warning. A sweep driven from the shell therefore looks like it ran and produces N identical points.
    This is probably what bit an early version of my diode deck — I first blamed case-aliasing, which is wrong
    (see below), and the real cause was never isolated, but an unguarded assignment is the one mechanism I have
    since reproduced that would explain "my override did nothing". Document it as a hard rule: every parameter
    that a sweep touches must be `if(!defined(x)) x = ...`, and a scan script should assert that two parameter
    values give different results.

15. **Correction — GPT variables are NOT case-insensitive.** I wrote the opposite in an earlier draft and it does
    not reproduce. `Va = 1.0 ; v_a = 2.0 ;` reads back 1.0 and 2.0 with exit 0, and the command-line overrides
    `Va=5` / `v_a=5` hit disjoint variables. So there is no case-aliasing trap; the only surviving advice is the
    mundane "use distinct names, and prefer a prefix for computed quantities" — which is worth nothing as a
    warning. If a deck produces garbage fields, look at units, signs and command-line overrides, not at casing.

16. **Every bash call is a fresh sandbox; `nohup` and `&` are killed when the call returns.** Long runs
    must be started as a managed background job with the command in the job's *foreground*. Related:
    `pkill -f <pattern>` matches the killing shell's own command line and returns exit 143 with no
    output — use `pkill -x gpt`.

17. **`/tmp` is per-command private** (each call gets a fresh mount), so any scratch file written in one
    call is gone in the next. All state has to live in the workspace.

18. **Symlinks are refused by `gpt`**: a `cell.gdf -> ../../bem/cell.gdf` symlink gave
    `Error: "cell.gdf": No such file or directory` although `ls` showed it. Copy the files.

## Silent-corruption traps (all cost hours, none print an error)

19. **A `tout` at exactly `tmax` is silently discarded.** `tout(1e-15)` with `tmax = 1e-15` produced a
    **192-byte gdf with no `time` block**, rc = 0 and a normal log — the run looks fine and there is nothing
    to analyse. Always make `tmax` strictly larger than the last `tout` (e.g. `tout(1e-15); tmax = 2e-15;`).
    Symptom to grep for: every output file the same tiny size.

20. **`setparticles(...)` before `setfile(...)` wipes the loaded beam.** The file loads, no warning, and the
    run proceeds with the `setparticles` beam only. Verified: `setfile` alone → 4000 particles, total charge
    −2.769×10⁻¹⁰ C exactly as written; `setparticles("beam",1,...)` first → the loaded distribution gone.
    Use `setfile` alone.

21. **The sign of `q` in a GDF is not cosmetic.** Electrons need `q = −q_e`. A file written with
    `q = +q_e` runs to completion and produces a space-charge field of the **opposite sign** — the beam looks
    over-focused instead of space-charge-limited, which reads like a physics result rather than a bug.
    Cross-check with `gdfa <file> Q`: it must be negative.

## Good things, worth keeping

- `BEMdraw`'s `if(!defined(x)) x=...` + command-line `x=...` overrides make one geometry file serve a
  whole parameter sweep — that part of the skill's advice is excellent and worked first time.
- `run_diode_scan.sh`-style scan scripts with `if(!defined(...))` defaults: 8 diode runs in 3 min.
- The `aabox`/`cylinder`/`array`/`translate` primitives are enough for the whole cell geometry.
