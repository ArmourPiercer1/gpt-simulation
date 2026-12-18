# GPT reference — space-charge models

> Distilled from UserManual §1.5 + §4.8 (part 2) and direct measurement. Add exactly **one** space-charge element, before the beamline. It acts only if the beam carries charge (`Qtot≠0` in `setparticles`, or `settotalcharge`).

## Choosing a model (measured accuracy, same 20 k particles, error at r = 0.9a vs an exact finite cylinder)

| Command | Signature | Scaling | Granular? | Measured error | Use when |
|---|---|---|---|---|---|
| `spacecharge3Dmesh` | `([opt,params]…)` | ~O(N^1.1) | no | **−0.05 %** at 32 lines/5σ | **Workhorse.** PIC/Poisson on an adaptive multigrid in the rest frame; millions of particles |
| `spacecharge3Dtree` | `(theta [,opts])` | O(N log N) | yes | −1.41 % at `theta=0.5` | Stochastic effects (disorder heating, Boersch) |
| `spacecharge3D` | `([precision])` | O(N²) | yes | −1.77 % (3 k particles, `rmacro` 0.25 mm) | Pairwise relativistic P2P; benchmark quality, ≤ few thousand particles |
| `spacecharge3Dclassic` | `([precision])` | O(N²) | yes | — | Non-relativistic P2P |
| `spacecharge2Dcircle` | `([precision])` | O(N²) | no | — | Cyl-symmetric beam (particle = charged ring); pair with `setcharge2Dcircle(set,Q)` |
| `spacecharge2Dline` | `([precision])` | O(N²) | no | +9.35 % | Continuous / very long beams (particle = line charge); `Qtot` ⇒ beam **current [A]**. For an L/2a = 2 bunch the excess is the finite-length deficit, not solver error |
| `spacechargeP2Pgpu` | `(mode [,platform,device] [,precision])` | O(N²) | — | — | GPU P2P; `mode` ∈ `"3D"/"3Dclassic"/"2Dcircle"/"2Dline"` |

`precision` ∈ `"SinglePrecision"` / `"MixedPrecision"` / `"DoublePrecision"`. There is **no `spacecharge2Dcylinder`** — it is `spacecharge2Dcircle` (rings), plus `spacecharge3Dcircle`. Both `spacecharge3Dtree` and `spacecharge3D` refuse to start without `setrmacrodist(set,"u",rmacro,0)` (positive, identical)`.

## `spacecharge3Dmesh` options — real names and what they do

- **`"MeshNbunch", Nx,Ny,Nz`** — number of mesh lines slicing the *bunch* in each direction. This (with the box size) is the accuracy knob.
- **`"MeshBoxSize", Nstd`** (default 5) — minimum box size in σ per dimension; **`"MeshBoxAccuracy"`** (default 0.3) enlarges it further. `"MeshBoxXYmax"`, `"MeshNtotal"`, `"MeshNfac"`, `"MeshNpow"`, `"MeshAdapt"`, `"MeshMaxAspect"` tune the grid; `"jRho"` (default 8) sets charge-deposition threads and never helped (explicit `"jRho",16` was slower at the same `-j`).
- **The box is in beam coordinates, not electrode coordinates.** The far plane sits at `mean_z + Nstd·σ_z`, with `Nstd` computed from the moments of the file the deck actually loads (`Nstd = (d − mean_z)/σ_z`: 1.732 uniform fill, **2.404** for a truncated Child–Langmuir fill). `"Cathode"` alone already pins a Dirichlet plane at z = 0. The box also grows with the transverse beam (R 2 → 4 mm moved the far plane 1006 → 1699 µm in one sweep), so re-check it after any source change.
- **`"BoundaryOpen"`** (exact free space) / `"BoundaryXYpipe"` / `"BoundaryZperiodic"` / `"BoundaryXperiodic"` / `"BoundaryYperiodic"` — the default is Dirichlet (grounded box).
- `"SolverMethod"` (`MG`/`MGCG`/`CG`/`SOR`), `"SolverAcc"`, `"BeamScale"`, `"Fieldfactor"`, `"Cathode"` (image charge in the cathode plane; combine with a tree model + `"Fieldfactor",-1`, manual §4.8.2.2), `"SolverStartZero"`.

## The convergence rule (measured)

Error is set by **mesh lines per σ of the box**, i.e. `MeshNbunch/MeshBoxSize` — not by `MeshNbunch` alone. Uniform proton cylinder, 20 k macroparticles, 5σ box, error at 0.9a: **nb 8 → −18.3 %, 16 → −4.9 %, 21 → −1.7 %, 32 → −0.05 %, 48 → +0.5 %** (the 20 k sampling floor). Measured order **p = 1.9 ± 0.2**, i.e. genuinely second order.

- **Rule: ≥ 6 lines per σ of the box** (32 lines over 5σ) and confirm with a ×1.5 re-run moving < 1 %.
- **GPT's own defaults miss it**: `MeshNbunch` defaults to `N^(1/3)` (27 lines at 20 k) for **+1.78 %** at 0.9a (+1.04 % at 80 k). The manual's "just use the defaults" advice is wrong at the 1 % level.
- **Box size is not monotone** (Dirichlet, 32 lines): 3σ **+5.6 %**, 5σ −0.05 %, 10σ **+4.7 %**, 20σ **+4.1 %** — a bigger box coarsens the mesh inside the beam. `BoundaryOpen` is box-insensitive (0.08–0.24 % from 5σ to 20σ).
- **Silent Poisson failure.** On large, mostly empty Dirichlet boxes with a fine mesh the iterative solver gives up, prints `No convergence in Poisson solver` to stderr, and **continues with a several-% wrong field, exit 0**. Seen 100× at 64 lines/20σ, 2–3× at 32/5σ, 0× in all 13 `BoundaryOpen` runs. Count the warning and discard the run.
- `"MeshBoxXYmax"`, `"BeamScale"` and `"SolverAcc"` are **not** abort triggers: on a matched beam all three complete (exit 0, 18 runs, 0 warnings) with the right sign and size — `MeshBoxXYmax 0.008` (just outside 5σx) +0.04 %, `0.004` (inside the beam) −3.0 %, `BeamScale 0.1 10` < 1e-4, `SolverAcc 1e-6` −6e-5. What stalls the solver is a **degenerate box** (zero-charge probe ring, 0.2 mm cigar): > 20× slower or exit 1 after endless `No convergence`.
- **`"MeshBoxAccuracy",0` is neither exact nor cheap.** Accepted, but the box still came out 0.7 % enlarged over a 20× `MeshBoxSize` sweep (it does not mean "pin the box"), while solve cost rose 5–20× (28.5 s vs 1.4 s per step; `-1` did not finish in 12 min) and looks like a hang. To pin the box use a large value (`1e9`: the far plane lands where asked); otherwise **omit** the option.
- **`spacecharge3D()` (P2P) rejects any option**: `gpt: Error: Syntax: spacecharge3D(["[Single|Mixed|Double]Precision"])`. Only the mesh and tree solvers take keyword options, and options never accumulate across repeated calls — write one call or an `if/else` chain.
- The infinite-cylinder formula `ρr/(2ε₀)` is **10.6 % high in slope and 18 % high at 1.5a** for L/2a = 2 — never use it as a 1 % reference for a short bunch. `spacecharge2Dline` reproduces the infinite-cylinder answer (+11.3 % here): that is the finite-length deficit, not solver error.
- **Matched-envelope coefficient (3-D ellipsoid):** for a uniformly filled ellipsoid `σ_i = a_i/√5`, so the rms SC term is `2K f_i N_i/(5(σx+σy))` — 20 % weaker than the coasting 2-D `2K/(ab)`. The 2-D form overestimates the defocusing and a "matched" launch comes out visibly mismatched.
- **`addxdiv`/`addydiv` take γβ per metre**, not an angle: `γβ_x += div·(x−xc)` (manual eq. 4.20), so a matched launch needs `div = −γβ·α·ε/σ²` (e.g. +0.1596), not `−α/β`. The textbook form inflates the initial correlation emittance by ~1/(γβ)² ≈ 21× and blows the beam up.

## Reading the field back

Every `tout()` group carries `fEx..fBz` — the **space-charge** E [V/m] and B [T] at each particle. Validated against momentum kicks to 0.03 % (mean ratio 1.0003, p10/p90 0.991/1.010), so a space-charge field profile is a direct check, not an inference.

**Defaults for a first run:** `spacecharge3Dmesh("MeshNbunch",32,32,32,"MeshBoxSize",5,"BoundaryOpen")` is 3 orders better than `spacecharge3Dmesh();` — omit `MeshBoxAccuracy` (see above) and pay per **output frame**, not per run: a 49-frame deck multiplies every solve by 49 (13 s vs > 90 s when `MeshBoxAccuracy,0` was added). Drop to `spacecharge3D()` for a small high-fidelity benchmark. Turn space charge **off** for optics/aberration studies (`Qtot=0`).

_BEM image charges / conductor boundaries — see [`bem.md`](bem.md) and the [`gpt-bem`](../../gpt-bem/SKILL.md) skill._
