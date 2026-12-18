---
name: gpt-spacecharge
description: Configure and verify 3-D space charge in GPT (spacecharge3Dmesh / tree / P2P / 2D models) — mesh convergence, box size, boundary choice, and the silent Poisson failure. Use when a GPT deck involves Coulomb/space-charge forces, emittance growth from charge, or a mesh-convergence question.
disable-model-invocation: true
---

# gpt-spacecharge — get the space charge right

Space charge is where GPT's defaults are confidently wrong: the out-of-the-box mesh is **+1.8 %** off on the field, and the Poisson solver can fail *silently* while the run still exits 0. Both are cheap to prevent. Syntax sheets: [`spacecharge.md`](../gpt/reference/spacecharge.md), [`distributions.md`](../gpt/reference/distributions.md).

## Which solver

| beam | use | measured error vs exact |
|---|---|---|
| bunched, N ≥ 10⁴, want speed | `spacecharge3Dmesh(…)` | **−0.05 %** at 32 lines/5σ |
| stochastic effects (disorder heating, Boersch), moderate N | `spacecharge3Dtree(0.5)` | −1.4 % |
| ≤ few thousand particles, benchmark | `spacecharge3D()` | −1.8 % |
| truly continuous beam (current in A) | `spacecharge2Dline()` | +9 % on a short bunch — it is the *infinite*-beam answer |
| cylindrically symmetric | `spacecharge2Dcircle()` + `setcharge2Dcircle` | — |
| GPU | `spacechargeP2Pgpu("3D"…)` | — |

There is **no `spacecharge2Dcylinder`**. `tree` and `3D` refuse to start without `setrmacrodist(set,"u",rmacro,0)` (positive `rmacro`, identical for all). Exactly **one** space-charge element per deck, declared before the beamline; a second one is not additive, it is a different model.

## The recipe (copy this)

```
spacecharge3Dmesh( "MeshNbunch",32,32,32, "MeshBoxSize",5, "BoundaryOpen" ) ;   /* no MeshBoxAccuracy */
```

1. **Size the mesh in lines per σ, not lines.** Accuracy is `MeshNbunch/MeshBoxSize`: error ∝ (lines/σ)^−2 (measured p = 1.9 ± 0.2). **Keep ≥ 6 lines per σ** — 30+ lines over a 5σ box. `MeshNbunch` alone means nothing: 32 lines in a 20σ box is 1.6/σ and 4 % wrong.
2. **Fix the box at 5σ; leave `MeshBoxAccuracy` alone.** The default 0.3 quietly enlarges the box, and a bigger box is *worse*: Dirichlet error is +5.6 % at 3σ, −0.05 % at 5σ, +4.7 % at 10σ, +4.1 % at 20σ — the extra volume is wasted on empty space the beam does not sample. Do **not** "fix" it with `"MeshBoxAccuracy",0`: that is accepted but not exact (0.7 % enlargement over a 20× size sweep) and costs 5–20× per solve, and `-1` can look like a hang. To pin the box exactly pass `1e9`; to keep the default, omit the option. Note the box follows the **beam moments** (`mean_z + Nstd·σ_z`), so `Nstd` must match the file the deck loads.
3. **Prefer `"BoundaryOpen"`** unless you are modelling a real pipe. It is exact for free space, insensitive to box size (0.08–0.24 % from 5σ to 20σ), and it never tripped the Poisson solver in 13 runs. Inside a real pipe, Dirichlet at 5σ costs < 0.2 % extra.
4. **Confirm convergence by re-running at ×1.5 lines.** A change < 1 % means converged; otherwise the number you have is a mesh artefact. Do not "confirm" with the picture — with the default mesh the field profile *looks* right at +1.8 %.
5. **Count `No convergence in Poisson solver` in stderr and discard the run.** On large, mostly-empty Dirichlet boxes the solver gives up and continues with a several-% wrong field, **exit 0** — 100 warnings at 64 lines/20σ, 0 with `BoundaryOpen`. The one failure mode with no other symptom.
6. **Read the field back instead of trusting the envelope.** Every `tout()` group carries `fEx..fBz` = the space-charge E [V/m] and B [T] at that particle (validated to 0.03 % against momentum kicks, p10/p90 0.991/1.010). For a static test, launch `q = 0` observers at known radii, `tout(0)`, and compare `fEx` with the analytic field — a 10-line deck that catches a bad mesh before any physics run.

## Failure modes, with the measured number

- **Default mesh: +1.78 % at 0.9a (20 k), +1.04 % at 80 k.** Test defaults by *omitting* the option: a
  deck that assigns its own fallback (`if(!defined(nb)) nb=32`) never exercises them — the
  same deck gave −0.44 % with its own `nb=32, box=20`, +1.77 % with a bare `spacecharge3Dmesh()`.  The default `MeshNbunch` is `N^(1/3)`; more particles buy you lines only as N^(1/3).
- **`MeshBoxSize` too small**: 3σ → **+5.6 %** (image charges from the grounded box). Too large: 10–20σ → **+4–5 %** (mesh coarsening). 5σ is the sweet spot only with the mesh sized in lines/σ.
- **Using the infinite-cylinder formula as a reference**: `ρr/(2ε₀)` is **10.6 % high in slope and 18 % high at 1.5a** for L/2a = 2. Do not grade a short-bunch run against it.
- **`spacecharge2Dline` for a finite bunch**: +9.35 % — the model has no ends; use it only for long bunches.
- **A second space-charge element**: not a refinement, a replacement — `csr1d` already carries the 1-D Coulomb field; never add `spacecharge*` next to it ([`csr.md`](../gpt/reference/csr.md)).
- **Options do not abort, and they never accumulate.** `MeshBoxXYmax`, `BeamScale`, `SolverAcc` run to completion (18 runs, exit 0): clip −3.0 %, no-op < 1e-4, convergence −6e-5. What stalls the solver is a *degenerate* box (zero-charge ring, 0.2 mm cigar). `spacecharge3D()` rejects any option with `gpt: Error: Syntax: spacecharge3D(["[Single|Mixed|Double]Precision"])`.
- **`"jRho"` does not pay**: explicit `"jRho",16` was slower than the default at the same `-j` (7.54 vs 7.08 s). Threads are [`gpt-perf`](../gpt-perf/SKILL.md)'s business, not this element's.

**Derivation, option table, ranking:** [`spacecharge.md`](../gpt/reference/spacecharge.md); mesh-vs-physics trade-offs: [`gpt-numerics`](../gpt-numerics/SKILL.md); a runnable case with the exact finite-cylinder reference: [`space-charge-hc`](../gpt-cases/cases/space-charge-hc/CASE.md).
