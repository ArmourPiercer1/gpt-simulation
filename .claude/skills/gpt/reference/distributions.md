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
| `"u"` | uniform | `center, L` (full width — **not** min/max) |
| `"g"` | gaussian | `center, sigma, nsig_left, nsig_right` — all four required; truncation args are **positive magnitudes** in σ |
| `"l"` | linear ramp | `center, L, hstart, hend` |
| `"c"` | cosine | `center, L, alpha` |
| `"s"` | sphere | `center, R` |
| `"f"` | from file | `"file","x","P(x)",scale,offset` |

Truncation is applied as `[center − left·σ, center + right·σ]`, so `("g",0,5e-4,4,4)` is ±4σ and `("g",0,5e-4,10,10)` is effectively untruncated. The parameter count is fixed: three arguments give `Error: Gaussian distribution: "g",center,sigma,left,right`, and a **negative** span makes GPT spin (`Error: Too many iterations in iiGaussian`, repeated once per particle). For a radial distribution keep `left < center/σ` so no radius goes negative.

**Sampling modifiers** (prefix on the code): default = **Hammersley**, a low-discrepancy set with **no shot noise** (emittance error −3.7 % at N = 100, −0.3 % at N = 1000; every coordinate is correlated with every other); `~` = pseudo-random, but the **same** sequence on every run (bit-identical) until `randomize(seed)`; `*` = randomize the order of the set. Hammersley is the right default for a clean, reproducible envelope study — it is the wrong choice whenever shot noise *is* the physics (N_macro ≈ N_real: a cold uniform bunch tracked with `spacecharge3D` grows 60 % less emittance on Hammersley than on `~`, and its FFT has no white-noise floor). See [`gpt-numerics`](../../gpt-numerics/references/randomness.md) for the measurements and the ensemble recipe.

## Position setters (§4.2.2)

`setxdist`, `setydist`, `setzdist`, `setrxydist` (cylindrical radius), `setphidist` (azimuth, usually `"u",0,2*pi`), `setellipse` (uniform ellipsoid). Convolve/perturb with `addzdist`, `addzoscillation(set,alpha,kz)` (microbunching).

**Uniform disk idiom:** `setrxydist("beam","u",R/2,R); setphidist("beam","u",0,2*pi);` — a Cyl `"u"` launches ∝ radius so the xy-plane comes out uniform. **Trap:** the radial coordinate is signed and then folded, so `center = 0` gives a **ring** at `width/2` (measured: 40000 particles at exactly r = d/2, σ = 0), not a disk — the centre must be half the width. For a filled *square* use `setxdist`/`setydist("u",center,width)`, which is uniform on `[c−w/2, c+w/2]`.
**`addxdiv`/`addydiv(set,pos,div)` take γβ per metre, not rad/m** (manual eq. 4.20: `γβ_x += div·(x−xc)`); a matched beam needs `div = −γβ·α·ε/σ²`.

## Momentum setters (§4.2.3)

`setGdist(set,code,...)` sets γ; `setGBxdist`, `setGBydist`, `setGBzdist`, `setGBrxydist`, `setGBphidist` (azimuth from +x), `setGBthetadist` (polar angle from +z); emittance injectors `setGBxemittance(set,emittance)`, `setGByemittance`; `addGoscillation`, `addxdiv(set,pos,div)` / `addydiv` (divergence).

**Mono-energetic beam:** `setGdist("beam","u",gamma,0)` (γ delta at `gamma`).

**Emittance injectors scale, they do not create.** `setGBxemittance(set,emit)` multiplies the existing `γβx` spread by `emit / sqrt(⟨x²⟩⟨γβx²⟩ − ⟨x·γβx⟩²)`, so on a zero-emittance (delta) distribution it fails with `Error: Initial imittance is zero. Scaling impossible`. Build the correlation first — a Gaussian spot `σx` times a Gaussian divergence `σx' = ε/σx` — then optionally re-scale; and place `setGB*emittance` **before** `setGdist`.

**γ is derived, not independent:** γ = √(1 + (γβx)² + (γβy)² + (γβz)²). Each setter writes only its own coordinate and `setGdist` rebalances γβz for whatever transverse momentum exists *at that moment* — so the order of energy and momentum calls is a real decision:

- `setGdist(G0)` **then** `setGBxdist(GB0)` leaves γβz untouched and γ becomes √(G0²+GB0²): measured G 10.78 → 15.22 for γβx = γβz = 10.74, with β split evenly between x and z. Exit 0, no warning.
- Setting a component *without* `setGdist` is self-consistent — the momentum fixes γ (`setGBxdist(GB0)` gives γ = √(1+GB0²) and β = (0.9957,0,0)).

So either set γ last (and let it derive the missing component) or set the components and omit `setGdist`. "Set the energy" is not "fix the energy": confirm it with `outputvalue`/`tout` and read `G` back.

**Aiming the beam, keeping γ.** `setGBthetadist` + `setGBphidist` after the energy rotate the existing |p| and leave γ exactly unchanged (measured: G unchanged to 1e-9; θ=60°, φ=90° → β = (0.000, 0.862, 0.498)). They also **overwrite every particle's polar angle**, so a divergence added before them is flattened — add the divergence while the beam is still on +z, then rotate the whole set rigidly with `settransform` (below).

**Divergence only works near +z.** `addxdiv`/`addydiv` rebuild γβz from the remaining components, so they require the beam to keep a +z component. Aimed across the axis they abort — `Error: Not able to maintain gamma`, on the offending line — measured at θ=90° (θ = 0…89° ran). The order that works: energy → `addydiv` while the beam is on +z → then rotate it into place rigidly, because `setGBthetadist` would flatten the divergence:

```
K0 = 5e6 ; G0 = 1 + abs(qe)*K0/(me*c^2) ;   # gamma from kinetic energy [eV]
setparticles("beam",201,me,qe,0) ;
setxdist("beam","d",0) ; setydist("beam","u",0,4e-3) ; setzdist("beam","d",0) ;
setGdist("beam","d",G0) ;                   # energy first: |p| set, travels +z
addydiv("beam",0,1.0) ;                     # divergence [rad/m], beam still on +z
settransform("wcs","Y",pi/2,"beam") ;       # rigid rotation: +z becomes +x
accuracy(8) ; tout(0) ;
```

`G` stays G0 exactly; β = (0.9957, |βy| ≤ 2e-4 from the divergence, 0). `settransform` is a coordinate transform, so positions rotate with the momenta — use it at the source or account for the moved origin.


## Set-level operations (§4.2.1)

- `setfile(set,"parts.gdf")` — read `x,y,z,GBx,GBy,GBz[,t,G,m,q,nmacro,rmacro,...]` from a GDF (e.g. prior GPT output, or `astra2gdf`/`asci2gdf` conversion). Round-trips with easygdf `save_initial_distribution`.
- `settotalcharge(set,Q)`, `setrmacrodist(set,code,...)` (Plummer radius), `setcopy`/`settcopy` (multi-bunch trains), `setoffset`, `setscale`, `settransform(ecs,set)`, `setcurvature` (curved cathode / laser front).
- Photocathode / time-dependent emission: `settdist`, `addtdist`.

_See also [`spacecharge.md`](spacecharge.md), [`coordinates-units.md`](coordinates-units.md)._
