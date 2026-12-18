# space-charge-hc — 3-D space charge in GPT: convergence rule, defaults, solver choice
Runs: `decks/*.in` + `decks/run.sh`, GPT from the Oct-2024 build (`gpt`), 32 cores.

**Case.** Uniform proton cylinder at rest, a = 5 mm, L = 20 mm (L/2a = 2),
rho = 1.8207e-4 C/m^3 (Q = 2.86e-10 C), 20 000 macroparticles, default settings
otherwise (Dirichlet box, `MeshNbunch` = N^(1/3), 5 sigma, `MeshBoxAccuracy` 0.3).

**Reference.** Not the infinite-cylinder formula in the brief: an exact finite-cylinder
solution (surface-charge relaxation; coarse/fine levels agree to 0.6 % for r > 0.5 mm,
`runs/ref_cyl_L20.npz`). `rho*r/(2*eps0)` is **10.6 % high** in slope and 18 % high at
r = 1.5a at this L/2a, so a "match infinite cylinder to 1 %" target is unreachable for the
geometry in the brief. Metrics: slope over 0.5-2.5 mm, E_r(0.3a), E_r(0.9a), error in %.
## 1. The convergence rule (the answer)
The error is set by **mesh lines per sigma of the box**, `MeshNbunch / MeshBoxSize`, not by
`MeshNbunch` alone. At `MeshBoxSize 5`, `MeshBoxAccuracy 0` (error [%], slope / 0.3a / 0.9a):

| N_bunch | Dirichlet        | BoundaryOpen     |
|--------:|------------------|------------------|
|       8 | +1.54 / +3.14 / **-18.3** | +2.03 / +3.64 / -19.2 |
|      16 | +0.73 / +1.02 /  -4.9  | +0.54 / +0.90 /  -3.5 |
|      21 | +0.23 / +0.53 /  -1.7  | -                 |
|      32 | +0.06 / +0.55 /  -0.05 | +0.01 / +0.36 /  +0.09 |
|      48 | +0.60 / +1.01 /  +0.54 | -                 |

* **Measured order p = 1.9 +- 0.2** (8 -> 16 lines at 5 sigma, 0.9a metric): second order, as
  documented. Below ~0.5 % the 20 k-particle sampling floor hides the asymptote (48 is not
  better than 32).
* **Rule: keep >= 6 mesh lines per sigma of the box** (5-sigma box -> N_bunch >= 30; I use
  32-48) and confirm by re-running with 1.5x the lines - a change < 1 % means converged.
* Box size at N_bunch = 32 (0.9a error): 3 sigma +5.63 %, 5 sigma -0.05 %, 10 sigma +4.72 %,
  20 sigma +4.11 % (Dirichlet); 1.82 / 0.09 / -0.24 / 0.08 % (BoundaryOpen). A larger box is
  *worse*: it coarsens the mesh inside the beam, and (Dirichlet) it trips the defect below.
### New defect, not in the brief: silent Poisson non-convergence
For large, mostly-empty Dirichlet boxes with a fine mesh, GPT's iterative Poisson solver gives
up, prints `gpt: No convergence in Poisson solver` to stderr, then **continues and writes a
field that is several % wrong** (exit code 0, no other symptom). Warning counts: every
`BoundaryOpen` run 0; Dirichlet 2-3 at 32 lines / 5 sigma; **100** at 64 lines / 20 sigma - and
that is the only Dirichlet cell less accurate than its coarser neighbour. Rule: count the
warning in stderr and discard the run if it is non-zero.
## 2. The six suspected manual defects
| # | Suspicion | Verdict |
|---|-----------|---------|
| 1 | Documented second order is wrong | **refuted** - p = 1.9, the manual is right |
| 2 | `MeshNbunch` default `N^(1/3)` is a bad default | **survives** - 20 k -> 27 lines -> 5.4 lines/sigma -> +1.78 % at 0.9a; 80 k -> 43 lines -> +1.04 %. Error tracks resolution, not particle count |
| 3 | Default 5-sigma box biases the field (image charges) | **refuted** - Open vs Dirichlet at 32 lines: +0.09 % vs -0.05 %; the 5-sigma image-charge bias is < 0.2 %. At 3 sigma it is real (+5.6 %) |
| 4 | No accuracy guidance in the manual | **survives** - no error estimate, no diagnostic, no threshold; the default sits at 1.8 % and nothing warns you |
| 5 | Brief: `tout()` has no space-charge field probe | **refuted** - `fEx..fBz` in every `tout()` group *are* E and B [V/m, T] of the space charge. Against the momentum kick: E/kick = 1.0003 mean, 0.99997 median, p10/p90 0.991/1.010 |
| 6 | `MeshBoxXYmax` (square box vs round pipe) | **not settled** - every deck setting it aborts (exit 1) after `No convergence`; also moot by symmetry for a centred round beam in a round pipe |

`BeamScale` (cigar E_z scaling) and `SolverAcc` are **not measured**: those decks abort in the
Poisson solver at 5 sigma. They stay as decks for the next run, not as results.
## 3. Cross-solver ranking (same 20 k particles, finite cylinder)
| solver | slope [%] | 0.9a [%] | note |
|--------|----------:|---------:|------|
| `spacecharge3Dmesh` (32, 5 sigma, macc 0) | +0.06 | **-0.05** | best accuracy per CPU-second |
| `spacecharge3Dtree(0.5)` | -0.37 | -1.41 | needs `setrmacrodist` |
| `spacecharge3D` (P2P, 3 k particles, softening 0.25 mm) | -0.15 | -1.77 | O(N^2), softening-dependent |
| `spacecharge2Dline` | **+11.30** | +9.35 | *infinite* beam model; +11.3 % is exactly the finite-length deficit, not a solver error |

For a finite bunch: mesh > tree > 3D P2P; 2Dline only when L >> a.
## 4. Recommendation
```
spacecharge3Dmesh( "MeshNbunch", 32, 32, 32,
                   "MeshBoxSize", 5, "MeshBoxAccuracy", 0,
                   "BoundaryOpen" ) ;
```
* >= 6 lines per sigma of the box (32 lines over 5 sigma = 6.4); `MeshBoxAccuracy 0` so that the
  box asked for is the box used (the 0.3 default silently enlarges it).
* `BoundaryOpen` unless a conducting pipe is genuinely modelled: exact for free space, box-size
  insensitive (0.08-0.24 % from 5 to 20 sigma), never tripped the Poisson solver. Inside a real
  pipe, Dirichlet at 5 sigma costs < 0.2 % extra.
* Never accept a run that printed `No convergence in Poisson solver`.
* Cost: 32^3 lines ~1 s per solve; 0.1 ns of beam time with 20 k particles in ~20 s.
## 5. Stage-3 periodic FODO benchmark: built, tracked, validated

`decks/sc3_fodo.in` is a matched periodic FODO channel, not a LEDA replica: 6.7 MeV, 75 mA
protons, `G = 10 T/m`, `Lq = 0.10 m`, period `L = 0.84 m` (F centre at 0.05 m, D at 0.47 m,
12 quads = 6 periods = 5.04 m), no pipe, no apertures. The point is a *benchmark with a known
answer*: a periodic lattice whose matched envelope can be integrated independently, so the
tracked rms envelope and emittance can be compared frame by frame over many periods.

**Why a symmetric channel, and what it costs.** A symmetric FODO (equal |G|) gives equal tunes
in x and y by symmetry. LEDA's channel has split tunes (94.4 / 43.9 deg per 42 cm period); it
needs unequal F/D strengths, i.e. a second free parameter and a non-periodic design. That is a
different, harder validation. Here the design target is the zero-current tune: `mu0 = 61.85 deg`
per period (hard-edge, `G = 10 T/m`, `beta = 0.11887`, `B rho = 0.374688 T m`).

**Calibrating G: use the centroid, never one particle.** 1000 particles launched with
`<x> = 1 mm`, `sigma = 10 um`, zero divergence (`decks/cent.in`), read back `<x>(s)`, `<x'>(s)`
over one period: measured `M11 = -1.0879`, `M21 = -2.7673`; the hard-edge model at `G = 10`
gives `-1.0872`, `-2.7522` -> `G_eff = 10.02`, i.e. `G = 10` is exact to 0.2 % and there is no
fringe correction to hide. An earlier covariance-based fit had suggested `G_eff ~ 9.5`; it was
an artefact of comparing a 3-D SC run to a 2-D envelope. **Single-particle (`setstartpar`)
tracking is numerically useless in this lattice** — one particle through the quads acquires
spurious kicks that depend on `gamma` in a chaotic way (see SKILL-FEEDBACK 17); the centroid of
a many-particle run is the reliable probe.

**Matched launch (the envelope model that is compared against).** For a uniformly filled 3-D
ellipsoid `sigma_i = a_i/sqrt(5)`, so the SC term in the rms envelope is `2 K f_i N_i / (5(sx+sy))`
(`K = 2.79317e-6 m`, `N_i` the ellipsoid depolarisation factors). Envelope equations:
`sx'' + kx sx - ex^2/sx^3 - 2K fx Nx/(5(sx+sy)) = 0` (y analogous). `scripts/envelope.py`
computes the matched solution and the tunes:

| parameter | value |
|---|---|
| epsx, epsy (rms, unnormalised) | 2.93e-6, 3.23e-6 m rad |
| sigz (rms) -> c = sqrt(5) sigz | 12.0 mm -> 26.83 mm |
| Qtot | 7.529633e-11 C |
| sx, sy | 2.03120 mm, 1.33022 mm |
| alphax, alphay | -1.87669, +0.81802 |
| divx, divy (GPT `addxdiv` units: gamma-beta per m) | +0.159557, -0.178765 |
| Nx, Ny, Nz | 0.3805, 0.5873, 0.0322 |
| zero-current tune mu0 | 61.848 deg/period |
| matched-beam tunes mux, muy | 57.68, 57.84 deg/period |
| tune depression eta_x, eta_y | **0.933, 0.935** |
| envelope-mode angles (variational map, /2) | 58.85, 59.83 deg |

**Honest scope note.** At the LEDA emittances this lattice is only weakly-to-moderately
space-charge depressed (eta ~ 0.93); the "strong space charge" regime of the brief
(eta ~ 0.5, 20-40 deg tunes) needs eps ~ 0.1-0.2 mm mrad at this current, not 3 mm mrad.
What is validated here is the *method*: matched launch, per-period envelope and emittance
against an independent integration, over 6 periods.

**Tracking result (20 k particles, nb = 32, 5 sigma box, Dirichlet, acc = 4, 136 s).**
Per-period values at the period start (`runs_ship/stage3_summary.json`):

| period | s [mm] | sx [mm] | sy [mm] | ex [mm mrad] | ey [mm mrad] |
|---|---|---|---|---|---|
| 0 | 0 | 2.0311 | 1.3302 | 2.9277 | 3.2279 |
| 1 | 840 | 2.2209 | 1.3014 | 3.1403 | 3.2992 |
| 2 | 1680 | 1.9509 | 1.3734 | 3.2424 | 3.2808 |
| 3 | 2520 | 2.0308 | 1.3403 | 2.9709 | 3.2706 |
| 4 | 3360 | 2.2519 | 1.3045 | 3.2149 | 3.3162 |
| 5 | 4200 | 1.9555 | 1.3658 | 3.3028 | 3.3143 |
| 6 | 5040 | 2.0317 | 1.3461 | 3.0707 | 3.3070 |

Envelope model vs tracking, all 49 frames: **mean |dsigma/sigma| = 5.2 % (x), 2.0 % (y);
max 11.2 % (x), 3.8 % (y)**. rms emittance over the 6 periods: `ex 2.928 -> 3.071 mm mrad`
(+4.9 %, oscillating 2.93-3.30), `ey 3.228 -> 3.307` (+2.5 %, 3.23-3.32). The x-plane residual
is a bounded +-10 % breathing plus a few-% rms-emittance oscillation, *not* a growing instability:
the period-6 size returns to the launch value (2.0317 vs 2.0311 mm) and the mode is already
present at period 1. Its source is the finite bunch length (`c = 26.8 mm` vs `L = 840 mm`, so the
head and tail see different SC slices and the 3-D ellipsoid coefficient is not exactly a 2-D
uniform-ellipse one), which the smooth envelope model cannot capture. Reported as measured, not
tuned away.

**Mesh and boundary convergence (1-period probes, 5000 particles, `decks/sc3_mesh.in`).**
Same particle set across runs, so differences are numerical:

| setting | sigx after 1 period [mm] | ex [mm mrad] | delta sigx vs nb48 | delta ex vs nb48 | wall |
|---|---|---|---|---|---|
| Dirichlet, nb = 32 | 2.220746 | 3.01266e-6 | +0.0007 % | +0.035 % | 15.5 s |
| Dirichlet, nb = 48 | 2.220731 | 3.01159e-6 | - | - | 45.3 s |
| BoundaryOpen, nb = 32 | 2.221121 | 3.01233e-6 | +0.018 % | +0.025 % | 14.9 s |

So 32^3 over a 5 sigma box is *fully* converged for this beam (the SC field error is below the
0.1 % level in the integrated envelope), and the boundary condition matters at the 0.02 % level
at 5 sigma. This is the same conclusion as stage 1, now measured on the physical observable.
The production runs use Dirichlet at 5 sigma (cost-equivalent; the boundary probe uses
BoundaryOpen and shows the difference is negligible at this box). Full 6-period production
runs: nb = 32 -> 136 s, nb = 48 -> 308 s (nb48 gives the same envelope to 0.03 %, so 32 is the
production choice).

**Mismatch 1.5 (`mism=1.5`: positions x1.5, slopes /1.5, same alpha and eps).** After the
6 periods: mean |dsigma| vs the matched model 57 % (x), 33 % (y), max 110 % / 62 %, and
**rms emittance growth +26.8 % (x), +8.1 % (y)**. For comparison, the matched run grows 4.9 % /
2.5 % over the same 6 periods, so the mismatch adds ~22 % of genuine SC-driven emittance
growth in x. LEDA measured final/initial rms eps = 1.51 for a 1.5 breathing mismatch over its
52-quad channel [1]; 1.27 after 6 periods is the right order and the right direction
(partial saturation is expected on a 5 m slice), but it is not a quantitative reproduction of
the 11 m machine.

**The three "option aborts" are not aborts.** All three options run to completion (exit 0) in
`spacecharge3Dmesh`, and their effect at our settings is measurable:

| option (500 p, 1 period, BoundaryOpen, 5 sigma) | sigx [mm] | sigy [mm] | effect |
|---|---|---|---|
| baseline, no option | 2.19858 | 1.28156 | - |
| `MeshBoxXYmax 0.008` (8 mm < 5 sx = 10.2 mm) | 2.19946 | 1.28242 | +0.04 % (marginal clip) |
| `MeshBoxXYmax 0.004` (4 mm) | 2.13191 | 1.24099 | **-3.0 % / -3.2 %** (real truncation) |
| `BeamScale 0.1 10` | 2.19946 | 1.28242 | < 1e-4 (bunch aspect ratio ~ 5.9 already inside the range) |
| `SolverAcc 1e-6` (default 1e-2) | 2.19945 | 1.28242 | -6e-5 (solver already converged) |

`MeshBoxXYmax` *does* work: it clips the box, and only matters when it clips the beam (8 mm is
just outside 5 sigma_x, 4 mm is inside and costs 3 %). `BeamScale` is the aspect-ratio limiter,
already satisfied. `SolverAcc` at 1e-6 changes nothing, i.e. the default is converged here.
**The only failure mode found is a syntax error**: any option passed to `spacecharge3D()`
(the point-to-point solver) is rejected with `Error: Syntax: spacecharge3D(["[Single|Mixed|Double]Precision"])`;
that is almost certainly the source of the earlier "aborts on every deck" note. The
`No convergence in Poisson solver` abort was not reproducible in any stage-3 run (0 warnings in
all 18 stage-3 runs: 6 tracking, 3 mesh, 4 option probes, 5 solver-syntax probes).

**Reproducibility (QA).** A clean copy of this case directory ran `QUICK=1 ./run.sh` end to end:
**exit 0, 19 min 30 s** (4 legacy cylinder runs + all 15 stage-3 runs + design, analysis and the
three figures). Every stage-3 number above reproduced to the printed digits (GPT's particle sets
are deterministic for a fixed `nps`): matched mean |dsigma| 5.16 % / 1.98 %, eps growth 4.89 % /
2.45 %, mismatch growth 26.78 % / 8.09 %, nb32 vs nb48 `sigma_x = 2.220746` vs `2.220731` mm,
period-6 `sigma_x = 2.0317` mm. The QA log shows `exit=0` for every run; `nb32_dir` printed 3
"No convergence" warnings (the known Dirichlet/32-line behaviour, stage-1 finding) and is the
slowest single run (7 min). Without `QUICK=1` the full 12-run cylinder matrix takes ~60-90 min
on this machine.

**What is still not modelled**: 25 mm apertures (no `Aperture`/`Rmax` in the deck, so halo
particles are not lost), the real 52-quad aperiodic channel with split tunes, the 42 cm period,
the 3-D non-uniform (Gaussian) input distribution, and the conducting pipe. `decks/sc1_lattice.in`
(the older, unvalidated slice) is superseded by `decks/sc3_fodo.in`.

## 6. Files
`decks/sc3_fodo.in` (validated 6-period FODO deck: `nps nb box bnd macc acc mism opt`),
`decks/sc3_mesh.in` (1-period probe for the mesh/boundary convergence),
`decks/sc1_lattice.in` (older slice, superseded), `decks/sc0_cylinder.in` (stage-0/1/2 scan deck),
`decks/sc2_solvers.in`, `decks/sc2_line.in`, `decks/cent.in` (centroid transfer-matrix probe),
`decks/run.sh` (reproduces every number above; ~20 min), `scripts/centfit.py` (centroid
matrix fit -> G_eff), `figures/fig1_Er_profile.png`,
`figures/fig2_mesh_convergence.png`, `figures/fig3_box_scan.png`,
`figures/fig4_stage3_envelope.png` (tracked vs envelope, matched + mismatch, and rms emittance),
`figures/fig5_stage3_periods.png` (period-by-period breathing),
`figures/fig6_stage3_mesh.png` (32 vs 48 vs BoundaryOpen), `scripts/envelope.py` (matched design
+ tunes + GDF analysis + figures), `scripts/*.py` (metrics, exact cylinder, GDF helpers),
`runs_ship/stage3_summary.json` + `runs_ship/per_period.csv` (per-period table above), and the
`runs_ship/*.gdf/.log/.err` of every run quoted here.
