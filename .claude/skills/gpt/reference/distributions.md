# GPT reference — particle source & initial distribution

> Distilled from UserManual §1.6, §4.2. Long-tail (every setter + modifier): [`manuals/UserManual-part1.md`](manuals/UserManual-part1.md) (or installed `UserManual.pdf`).

## Workflow: create the set, then sculpt each coordinate independently

```
setparticles("beam", N, me, qe, Qtot [, g]) ;   # N macro-particles at rest at origin
set<coord>dist("beam", "<code>", <params...>) ;  # one call per phase-space projection
```

`setparticles(set,N,m,q,Qtot)` splits `Qtot` evenly ⇒ `nmacro = Qtot/(N*q)` per macro. Use `me,qe,mp` constants. `Qtot=0.0` ⇒ no charge (space charge off / ignored).

## Distribution code (first string arg of every setter)

| Code | Shape | Params |
|---|---|---|
| `"d"` | delta | `center` |
| `"u"` | uniform | `center, L` (full width) |
| `"g"` | gaussian | `center, sigma, [nsig_left, nsig_right]` (truncation) |
| `"l"` | linear ramp | `center, L, hstart, hend` |
| `"c"` | cosine | `center, L, alpha` |
| `"s"` | sphere | `center, R` |
| `"f"` | from file | `"file","x","P(x)",scale,offset` |

**Sampling modifiers** (prefix on the code): default = low-noise **Hammersley** (quasi-random, low emittance noise); `~` = pseudo-random; `randomize;` forces a fresh sequence each run. Prefer default Hammersley for reproducible, low-noise beams.

## Position setters (§4.2.2)

`setxdist`, `setydist`, `setzdist`, `setrxydist` (cylindrical radius), `setphidist` (azimuth, usually `"u",0,2*pi`), `setellipse` (uniform ellipsoid). Convolve/perturb with `addzdist`, `addzoscillation(set,alpha,kz)` (microbunching).

**Uniform disk idiom:** `setrxydist("beam","u",R/2,R); setphidist("beam","u",0,2*pi);` — a Cyl `"u"` launches ∝ radius so the xy-plane comes out uniform.

## Momentum setters (§4.2.3)

`setGdist(set,code,...)` sets γ (energy), adjusting γβz. Also `setGBxdist`, `setGBydist`, `setGBzdist`, `setGBrxydist`, `setGBphidist`, `setGBthetadist`; emittance injectors `setGBxemittance(set,emittance)`, `setGByemittance`; `addGoscillation`, `addxdiv(set,pos,div)` / `addydiv` (add divergence/correlation).

**Mono-energetic beam:** `setGdist("beam","u",gamma,0)` (γ delta at `gamma`).

## Set-level operations (§4.2.1)

- `setfile(set,"parts.gdf")` — read `x,y,z,GBx,GBy,GBz[,t,G,m,q,nmacro,rmacro,...]` from a GDF (e.g. prior GPT output, or `astra2gdf`/`asci2gdf` conversion). Round-trips with easygdf `save_initial_distribution`.
- `settotalcharge(set,Q)`, `setrmacrodist(set,code,...)` (Plummer radius), `setcopy`/`settcopy` (multi-bunch trains), `setoffset`, `setscale`, `settransform(ecs,set)`, `setcurvature` (curved cathode / laser front).
- Photocathode / time-dependent emission: `settdist`, `addtdist`.

_See also [`spacecharge.md`](spacecharge.md), [`coordinates-units.md`](coordinates-units.md)._
