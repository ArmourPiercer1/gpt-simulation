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
## 5. Stage-3 lattice slice: designed, not validated
LEDA at 6.7 MeV / 75 mA (split tunes 94.4 / 43.9 deg per 0.42 m period, 52 quads, 25 mm
apertures). Equal-strength quads give equal tunes by symmetry, so a symmetric FODO slice can
reproduce only one plane. Design computed and run: lambda = I/(beta c) = 2.104e-9 C/m,
Q = 5.383e-11 C in sigma_z = 10.2 mm, beta = 0.11887, B rho = 0.3747 T m, periodic Twiss at the
F-quad entrance beta0 = 0.5566 m, alpha0 = +2.56, sigma_x = 1.28 mm, sigma_y = 1.34 mm,
K = 2.79e-6, k_sc^2 = 1.7 m^-2, eta_x = 0.94 (LEDA is 0.73, unreachable at this emittance).
94.4 deg per period needs G = 32.9 T/m over 0.10 m quads (kL = 8.8), far outside LEDA's quad
strengths; that run blew up (emittance x100) and is **not trustworthy**. `decks/sc1_lattice.in`
is the deck; do not ship a figure from it. Missing: split tunes, 52-quad aperiodicity and end
cells, real 25 mm apertures, real quad lengths, eta_y = 0.73.
## 6. Files
`decks/sc0_cylinder.in` (scan deck: nps, nb, box, bnd, macc, tout1), `decks/sc1_lattice.in`
(unvalidated FODO slice), `decks/sc2_solvers.in`, `decks/sc2_line.in`, `decks/run.sh` (reproduces
the tables), `figures/fig1_Er_profile.png`, `figures/fig2_mesh_convergence.png`,
`figures/fig3_box_scan.png`, `scripts/*.py` (metrics, exact cylinder, GDF helpers),
`runs/ref_cyl_L20.npz`, `trace.md`.
