# GPT reference — output triggers, accuracy & particle removal

> Distilled from UserManual §1.9, §4.3, §4.10. This is the single most important axis to get right: the **output trigger** you choose fixes the **`group_by`** key you must later pass to `gdfa`/`gdftrans` (see [`analysis-gdfa.md`](analysis-gdfa.md)).

## The three output triggers

| Command | Syntax | Kind → group name | Writes fields? | Records `t`? | Cost |
|---|---|---|---|---|---|
| `snapshot` | `snapshot(t)` or `snapshot(from,to,step [,CCS])` | time → **`time`** | no | no | cheapest — transparent to the stepper |
| `tout` | `tout(t)` or `tout(from,to,step [,CCS])` | time → **`time`** | **yes** (`fEx..fEz`,`fBx..fBz`) | no | forces solver to land exactly on each time |
| `screen` | `screen(ECS [,pos])` or `screen(ECS,from,to,step [,opts])` | position → **`position`** | no | **yes** | buffers + 5th-order interpolation |

- **time output** (`snapshot`/`tout`): all particle coordinates at a specified **simulation time**. `group_by = time`. Each `time` block's `value` is that time; a `time` block has **no `t` child** (`KeyError: 't'` is the classic symptom) — only `position` blocks carry a `t` column.
- **position output** (`screen`): each particle's interpolated coordinates as it **crosses a plane in space**, plus its crossing time `t`. `group_by = position`.
- Prefer **`snapshot`** for envelopes/statistics vs time (no field cost); use **`tout`** only when you need the fields at each particle; use **`screen`** for "what does the beam look like at z = L".
- Time and position output mix freely; use as many of each as you like.

**Idioms:**
```
snapshot(0, 4e-9, 0.05e-9) ;   # every 0.05 ns from 0 to 4 ns
screen("wcs","I", 5) ;         # a plane at z = 5 m
screen("wcs","I", 4, 5, 0.1) ; # a series of planes 4..5 m
```

## `snapshot` does not bound the step

`snapshot` is transparent to the integrator: it does not bound the step at all. `tout` forces the step to *end* on each output time, so it does bound the step to the output interval — but that is an accident of the output cadence, not a resolution guarantee, and it costs field output. Neither trigger bounds the step to a field's thickness. Global elements (field maps, space charge, BEM charges) have no hard entry/exit, so if a region is thinner than a *free-flight* step the particle can cross it between two accepted steps: the run exits 0, prints no warning, and the beam can come out with little or no gain. The manual gives the remedy for this exact failure — "`dtmax` can be used to avoid particles 'jumping over' small global elements. Default ∞."

Rule: whenever an element's field exists over a thickness **L** (RF gap, short magnet, fringe, thin lens), set `dtmax ≈ t_cross/(20…50)` with `t_cross = L/(βc)` — or `dtmaxt(t0,t1,dtmax)` around that stretch only, which is far cheaper. Verify from physics, not from the trajectory picture: the energy must change by the analytic amount across a known accelerating element, and a known bend must deflect by its nominal angle. A run that "works" with zero effect is the failure, not the evidence.

## Output arrays

Always: `ID, x, y, z, rxy` [m], `Bx, By, Bz` (β), `G` (γ), `m, q, nmacro, rmacro`. Screen adds `t` [s]. `tout` adds `fEx..fEz` [V/m], `fBx..fBz` [T]. Spin mode adds `spinx,spiny,spinz,sping`. `writedG()` adds **`dG` = Δγ** (a Lorentz-factor *change*, not a relative one: divide by γ, or use `ΔE[MeV] = dG·0.511`); it must be declared before the output triggers. `aberrations(…)` adds the aberration-fit block.

**A `screen` at the beam's own starting `z` catches only about half the particles** (measured 10002/20000 at z = 0) — start the beam upstream of the first screen, or ignore that screen. Charge from an output file is `abs(q·nmacro).sum()`, not the `Qtot` you passed (screens subsample). For longitudinal position use `−c·(t − median(t))` (equivalently `z − median(z)`); raw `z` folds the bunch's drift into its length.

`outputvalue("name", expr) ;` writes a named scalar per run (handy for MR/analysis).

## Accuracy & timestep control (§4.3)

GPT uses an adaptive 5th-order embedded RK. Tune with:

| Command | Meaning |
|---|---|
| `accuracy(n)` | global accuracy digits (higher = tighter, slower) |
| `dtmin`, `dtmax` | clamp the adaptive step; `dtmax` is the reliable cure for a thin global element (above) |
| `dtstart` | initial step |
| `tmax = <t> ;` | hard stop time |
| `tcontinue(t)` | continue tracking to t after last element |

## Particle removal / apertures (§4.10)

`rmax(ECS,R)`, `aperture(ECS,R)`, `xymax(ECS,a,b)`, `zminmax(ECS,zmin,zmax)`, `gminmax`, `stdxyzmax`, `multislit`, `scatterpipe`/`scatterplate`/`scattercone`/… (collectors). **An ECS is a base frame plus a transform** ([`coordinates-units.md`](coordinates-units.md)): a bare `"wcs"` is not one, and `rmax("wcs",3)` fails with `gpt: Error: Invalid transformation`. Write `rmax("wcs","I",3)` (identity), `aperture("wcs","z",pos,R)`, `zminmax("wcs","I",zmin,zmax)`. Removed particles drop out of subsequent output; use `acceptance(ECS)` to study losses.

While *building* a deck, always add a generous `rmax`/`zminmax`: a beam that escapes the machine keeps tracking through nothing, so the run looks healthy while the physics is fiction. Removal is per-particle and silent — so every analysis of a build-up run should also report the survivor count and the last time output with particles, not just the mean energy. Get it from `gdfa … numpar` (alive count per group) or the number of rows in the block (compare with the initial particle count), **not** from `nmacro > 0`: `nmacro` is the elementary-particles-per-macro weight and is 0 for every live particle when `Qtot = 0` ([`coordinates-units.md`](coordinates-units.md)).

_See also [`analysis-gdfa.md`](analysis-gdfa.md) — the `group_by` you pass there must match the trigger you used here._
