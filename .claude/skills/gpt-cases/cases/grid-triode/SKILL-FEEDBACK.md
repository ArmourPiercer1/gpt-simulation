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

10. **`spacecharge3Dmesh` + the image-charge plane does not reproduce planar Child–Langmuir at high
    aspect ratio.** With a 10 mm × 10 mm × 0.15 mm box and a launch sheet at z = 1–2 µm the field at the
    cathode collapses to ≈0 at every charge level while the transmitted current saturates at 1.7×I_CL —
    the pile-up, not the CL solution. The skill presents the §4.8.2.2 image-charge pair as the way to do
    a diode; it should add that (a) emission must start with the CL profile
    (`v = v_a(z/d)^{2/3}`, ρ ∝ z^{1/3}) rather than from rest, and (b) `spacecharge3Dmesh` needs an
    explicit `"MeshNtotal"` with a resolved z-mesh near the cathode. Also: **`tout` blocks from
    `time` outputs are also named `time`** — only `position` screens carry their own name — so the way to
    find them is `'fEz' in [c['name'] for c in block['children']]`.

11. **There is no self-consistent emitter.** `setcathode`/`startcathode` are obsolete (→
    `setcurvature`), and nothing sets E = 0 at a surface. Every "emit and see" study is therefore a
    calibration exercise, which should be stated up front: the skill's own guidance ("every stage is a
    number") is right, but the CL *validation* case needs the injection fix above to be worth running.

## Environment / harness

12. **Command-line parameter overrides are silently ignored unless the deck guards them.** Verified minimal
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

13. **Correction — GPT variables are NOT case-insensitive.** I wrote the opposite in an earlier draft and it does
    not reproduce. `Va = 1.0 ; v_a = 2.0 ;` reads back 1.0 and 2.0 with exit 0, and the command-line overrides
    `Va=5` / `v_a=5` hit disjoint variables. So there is no case-aliasing trap; the only surviving advice is the
    mundane "use distinct names, and prefer a prefix for computed quantities" — which is worth nothing as a
    warning. If a deck produces garbage fields, look at units, signs and command-line overrides, not at casing.

14. **Every bash call is a fresh sandbox; `nohup` and `&` are killed when the call returns.** Long runs
    must be started as a managed background job with the command in the job's *foreground*. Related:
    `pkill -f <pattern>` matches the killing shell's own command line and returns exit 143 with no
    output — use `pkill -x gpt`.

15. **`/tmp` is per-command private** (each call gets a fresh mount), so any scratch file written in one
    call is gone in the next. All state has to live in the workspace.

16. **Symlinks are refused by `gpt`**: a `cell.gdf -> ../../bem/cell.gdf` symlink gave
    `Error: "cell.gdf": No such file or directory` although `ls` showed it. Copy the files.

## Good things, worth keeping

- `BEMdraw`'s `if(!defined(x)) x=...` + command-line `x=...` overrides make one geometry file serve a
  whole parameter sweep — that part of the skill's advice is excellent and worked first time.
- `run_diode_scan.sh`-style scan scripts with `if(!defined(...))` defaults: 8 diode runs in 3 min.
- The `aabox`/`cylinder`/`array`/`translate` primitives are enough for the whole cell geometry.
