# GPT reference — output triggers, accuracy & particle removal

> Distilled from UserManual §1.9, §4.3, §4.10. This is the single most important axis to get right: the **output trigger** you choose fixes the **`group_by`** key you must later pass to `gdfa`/`gdftrans` (see [`analysis-gdfa.md`](analysis-gdfa.md)).

## The three output triggers

| Command | Syntax | Kind → group name | Writes fields? | Records `t`? | Cost |
|---|---|---|---|---|---|
| `snapshot` | `snapshot(t)` or `snapshot(from,to,step [,CCS])` | time → **`time`** | no | no | cheapest — transparent to the stepper |
| `tout` | `tout(t)` or `tout(from,to,step [,CCS])` | time → **`time`** | **yes** (`fEx..fEz`,`fBx..fBz`) | no | forces solver to land exactly on each time |
| `screen` | `screen(ECS [,pos])` or `screen(ECS,from,to,step [,opts])` | position → **`position`** | no | **yes** | buffers + 5th-order interpolation |

- **time output** (`snapshot`/`tout`): all particle coordinates at a specified **simulation time**. `group_by = time`.
- **position output** (`screen`): each particle's interpolated coordinates as it **crosses a plane in space**, plus its crossing time `t`. `group_by = position`.
- Prefer **`snapshot`** for envelopes/statistics vs time (no field cost); use **`tout`** only when you need the fields at each particle; use **`screen`** for "what does the beam look like at z = L".
- Time and position output mix freely; use as many of each as you like.

**Idioms:**
```
snapshot(0, 4e-9, 0.05e-9) ;   # every 0.05 ns from 0 to 4 ns
screen("wcs","I", 5) ;         # a plane at z = 5 m
screen("wcs","I", 4, 5, 0.1) ; # a series of planes 4..5 m
```

## Output arrays

Always: `ID, x, y, z, rxy` [m], `Bx, By, Bz` (β), `G` (γ), `m, q, nmacro, rmacro`. Screen adds `t` [s]. `tout` adds `fEx..fEz` [V/m], `fBx..fBz` [T]. Spin mode adds `spinx,spiny,spinz,sping`.

`outputvalue("name", expr) ;` writes a named scalar per run (handy for MR/analysis).

## Accuracy & timestep control (§4.3)

GPT uses an adaptive 5th-order embedded RK. Tune with:

| Command | Meaning |
|---|---|
| `accuracy(n)` | global accuracy digits (higher = tighter, slower) |
| `dtmin`, `dtmax` | clamp the adaptive step |
| `dtstart` | initial step |
| `tmax = <t> ;` | hard stop time |
| `tcontinue(t)` | continue tracking to t after last element |

## Particle removal / apertures (§4.10)

`aperture(ECS,R)`, `rmax(ECS,R)`, `xymax`, `zminmax(ECS,zmin,zmax)`, `gminmax`, `stdxyzmax`, `multislit`, `scatterpipe`/`scatterplate`/`scattercone`/… (collectors). Removed particles drop out of subsequent output; use `acceptance(ECS)` to study losses.

_See also [`analysis-gdfa.md`](analysis-gdfa.md) — the `group_by` you pass there must match the trigger you used here._
