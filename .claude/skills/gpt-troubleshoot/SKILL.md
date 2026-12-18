---
name: gpt-troubleshoot
description: Diagnose a GPT run that fails or, worse, succeeds with the wrong answer — verbatim message to cause to fix, the silent failure modes (zero field in an invisible frame, particles outside a map, output that is never written, steps that jump a thin element), and the one-line probe that tells the two apart. Use when gpt exits non-zero, when a warning appears, when the beam vanishes or does not gain energy, when two runs disagree, or before believing any result you have not cross-checked.
---

# GPT diagnosis

GPT's failure mode is rarely a crash. It is a run that exits 0 and produces a number made of
nothing: an element invisible to the beam, a particle outside every map, a step over a thin
field. Work from the symptom, not from the message list.

## Triage: symptom → first probe

| symptom | first probe | if it fires |
|---|---|---|
| beam vanished (`numpar` → 0, later `nan`) | `gdfa … time numpar` ; look for the step where it drops | an aperture/`rmax`/`zminmax` cut it, or the frame changed under it |
| no energy gain, or gain ≠ design | `gdfa … time avgG` and print `fBz`/`fEz` at the beam | the field element is invisible (§invisible frame) or the particle missed the map |
| field zero but the element is there | `tout(0)` at the element position, read `fEx..fBz` | wrong ECS/CCS, or the particle is outside the map extent |
| bends the wrong way | one particle, one bend, `fBy` sign | field sign vs charge sign (`sectormagnet` bends a positron away from `toCCS`) |
| result changes between two runs | compare particle arrays, not md5 (`cputime` in the header) | Hammersley vs `~`, or `randomize` placed mid-deck |
| run is slow | grep `Percentage of failed timesteps` | a discontinuity is fighting the step control |
| `nan` in an analysis column | check the group has particles (`numpar`) | empty group divides by zero |

## Verbatim messages

| message | cause | fix |
|---|---|---|
| `Error: Invalid transformation` | the **second argument** of an element is a coordinate-system transform and was not: usually the `"I"` was omitted (`quadrupole("wcs",0.2,0.5)`), or a number/string sits where the CST belongs | write `element("wcs","I",args…)`, or `("wcs","z",0.2,…)`; check the element's arity against [`gpt/reference/elements.md`](../gpt/reference/elements.md) |
| `Error: syntax error` | missing `;`, unbalanced quote/paren, `=` where the element wants a call | the reported line number is where it gave up, not always where the typo is |
| `Error: CCS "c9" not defined (yet)` | element or `drift` used a frame declared later, or a typo in the name | declare `ccs(...)` before its first use |
| `Error: Axes point in the same direction` | `sectormagnet`/`isectormagnet` from/to frames are parallel — including the degenerate θ = 180° (`Lb = R·tan(θ/2)` → ∞) | give a real bend angle, < 180° |
| `Error: "map.gdf": No such file or directory` | map path relative to the **run** directory, not the deck's | run from the deck's directory or use an absolute path in a script |
| `Error: aperture: Aperture radius cannot be negative.` | sign error in an aperture/`rmax` | fix the value |
| `Error: The particle set beam already exists` | `setparticles` called twice with the same name | rename or call it once |
| `Error: Uniform distribution: "u",center,L` | a distribution was given the wrong argument list | `"u",center,L` for `setRxydist`/`setGBxdist`; see the manual's per-element syntax line |
| `Error: Variable "px" unknown` | deck variable not defined (often meant as `gpt … px=1e-3` on the command line) | define it, or pass it as `key=value` |
| `Error: q and Qtot have opposite sign` | `setparticles(…,Qtot)` with Qtot of the wrong sign for the particle | for an electron, Qtot must be negative |
| `Warning: Empty particle set` (rc 0) | `setparticles(…,0,…)` or everything was cut before the first output | the run "succeeds"; every later statistic is `nan` |
| `gpt: Percentage of failed timesteps: 47.8%` (+ `Performance warning: 5 iterations at avg(xyz)=…`) | a discontinuity in the field (hard-edge element, unsmoothed map) is fighting the adaptive step | add the fringe (`b1`), taper the map edge over ≥ 4 cells, or accept the 1.6–2.2× cost and check the answer against `accuracy` |
| `gpt: Step size too small at t=…` | a singularity, or a negative/absurd `dtmax` | fix the field near that `(x,y,z)`; check `dtmax` sign |
| `gpt: Coordinate system "wcs" contains local elements with identical origin at z=…` | two **local** elements start at the same z (`drift` is local too) | harmless warning, but it also means the elements overlap — verify the field is the sum you expect |
| `Error: Not able to maintain gamma` / `Too many iterations in iiGaussian` / `Initial imittance is zero. Scaling impossible` | distribution or element parameter inconsistent (σ = 0, emittance scaling by a zero) | fix the offending parameter; these do abort |

## Silent failures — the ones that cost a week

1. **An element in a frame the beam is not in is dead.** Zero field, exit 0, no warning. Only
   `sectormagnet`/`isectormagnet`, `ccsflip` and a non-`"wcs"` `settransform` move particles
   between frames. Probe with `tout(0)` at the element.
2. **Outside a map the field is exactly 0.** One coordinate beyond the last node zeroes the
   whole vector and the particle flies straight through. Check every map extent against the
   envelope, in the map's own frame.
3. **`tout(t1,t2,…)` with `t1 > t2` writes no time blocks** — the run succeeds, the analysis
   finds nothing. Likewise a command-line override the deck overwrites (`Va = 1.0 ;` beats
   `gpt deck.in Va=5`) leaves a whole sweep silently identical: guard with `if(!defined(Va))` and
   print `outputvalue` once.
4. **An `aperture`/`rmax`/`zminmax` cut is an end-of-step test, not an element.** A particle that
   crosses the plane between two accepted steps is never tested and survives — 20001/20001 passed
   a gap that should have kept 1182/3001. Bound it with `dtmax ≈ min(gap, radius)`; `gpt -v`
   printing "0 local, 0 global elements" is the tell. `multislit`/`xymax`/`gminmax` are real local
   elements and need no such care.
5. **A step can jump a thin global element** (map, space-charge region, BEM charges): cure is `dtmax`; `accuracy` cannot see a field that was never evaluated.
6. **`accuracy(n)` with one argument is inert in a purely accelerating field** and
   `accuracy(3)` ≡ `accuracy(4)` — the number you changed did nothing.
7. **`setreduce` keeps the charge but randomises the subset**, destroying the sampling structure. Change `N` in the deck instead.
8. **The default sampler has no shot noise.** A discreteness claim (halo, heating, FFT above the noise floor) needs `~` + `randomize`, and an ensemble.
9. **Nothing comes out and nothing is reported.** Two causes, same empty file. (a) *A particle that
   never reaches the trigger* — one reflected at a magnet fringe or stopped by an aperture is tracked
   for ever: `gpt -v` shows `t` climbing to 1e7 s with `dt` → 300 s. Bound the volume with
   `zminmax(ECS,CST,z0,z1)`/`rmax` (measured: unbounded → nothing after 12 min, bounded → 20 s). (b)
   *A run that dies silently* — a too-fine `dtmax` or `MeshNfac 8` vanished after ~10 min with a
   0-byte `.gdf`, no message, no exit status. Wrap full runs in `timeout` and check the file size.
10. **`gdf2a` may not be installed** (`command not found`) even when `gpt` is; convert with
   `easygdf` instead.

## Minimal probes (each is seconds)

```text
# is the field really there?  (q = 0 observer at the element, then read fEx..fBz)
setparticles("beam",1,me,qe,0) ; setGdist("beam","d",2.0) ;
setxdist("beam","d",0) ; setzdist("beam","d",0.5) ; tout(0) ;
# where did the beam lose particles?
gdfa -o cut.gdf run.gdf time numpar
# is the run converged, or just running?  (rerun stricter; any difference > your claim = not converged)
gpt -o a.gdf deck.in ; gpt -o b.gdf deck.in accuracy=8 dtmax=1e-13
```

_Related: [`gpt-numerics`](../gpt-numerics/SKILL.md) for the quantitative laws behind items 4–7,
[`gpt-run`](../gpt-run/SKILL.md) for run mechanics, [`gpt-input`](../gpt-input/SKILL.md) for syntax._
