# GPT reference — beamline & field elements

> Distilled from UserManual §4.4–4.7 (part1) and §4.7.14–4.11 (part2). Long-tail (full signatures, fringe-field params): [`manuals/UserManual-part1.md`](manuals/UserManual-part1.md) + [`part2`](manuals/UserManual-part2.md) (or `UserManual.pdf`).

**Every field element starts with an ECS *and a transform string*.** The full call is `element("wcs", "<CST>", args…)`: the first argument is the base frame (`"wcs"` or a named CCS), the second is the **coordinate-system transform** — `"I"` for identity, or letters with parameters (`"z",0.2`, `"zZ",1,45/deg`, `"A",ux,uy,uz,phi`; see [`coordinates-units.md`](coordinates-units.md)). Omitting it is the single most common deck error: `quadrupole("wcs",0.2,0.5)` makes GPT read `0.2` as the transform and die with `gpt: file.in(3): Error: Invalid transformation` — the same message you get from any malformed element call, so it names no culprit. Write `quadrupole("wcs","I",0.2,0.5)`. `sectormagnet`/`isectormagnet` are the exception: their first two arguments are the from/to **frames**, not ECS+CST. A **named CCS** in the ECS slot is only visible to particles that have been transferred into that frame, so an element on a CCS you just declared is silently absent (zero field, exit 0) while the beam is still in wcs. Keywords are effectively case-insensitive in the manual's examples.

## Magnetostatic (§4.6)

| Command | Signature | Use |
|---|---|---|
| `solenoid` | `(ECS, R, I)` | single current loop; analytic everywhere — good for aberration studies |
| `bzsolenoid` | `(ECS, R, L, nI)` | solenoid as a current sheet of length L |
| `bzgauss` | `(ECS, amplitude, width, order)` | Gaussian on-axis Bz + off-axis expansion (order 0–9) |
| `quadrupole` | `(ECS, L, Go [, b1])` | magnetic quad, gradient Go [T/m]; give `b1≈π/r_bore` for 3D Enge fringe, omit for hard-edge |
| `sextupole` | `(ECS, L, G)` | hard-edge sextupole |
| `bmultipole` | `(ECS, zlen, Bdip,Bdl,Bb1, Gquad,Gdl,Gb1, Hsext,Hdl,Hb1, Ooct,Odl,Ob1)` | combined dip+quad+sext+oct, Enge fringes; **every `b1` must be > 0** (`Error: Bmultipole: b1 must be positive`) — pass a dummy nonzero `Bb1` even when only the octupole is set; the fringe scale `1/b1` sets the step size, so `b1 = 1e3` (1 mm fringe) is minutes, not seconds |
| `sectormagnet` | `(fromCCS, toCCS, [finalCCS], R, Bfield, [phiin,phiout,dl,b1,b2])` | sector bend; **moves particles between CCS**; give a nonzero `b1` |
| `isectormagnet` | `(fromCCS, toCCS, [finalCCS], R, Bfield, Bdl,Bb1, Gquad,Gdl,Gb1, Hsext,Hdl,Hb1)` | indexed (combined-function) sector bend |
| `rectmagnet` | `(ECS, a, b, Bfield, dl, b1, b2)` | rectangular magnet with fringe |
| `linecurrent` | `(ECS, x1,y1,z1, x2,y2,z2, I)` or `(ECS,"coil.gdf","x","y","z",I)` | straight segments / coil loops |

**Sector bends** (`sectormagnet` §4.6.14; `isectormagnet` §4.6.5 is the same dipole with multipole components). `Bfield` is the peak field, applied along `unit(ẑ_from × ẑ_to)` for `R > 0` (the field is perpendicular to both z-axes, §4.6.14; a negative `R` reverses the field), so its world direction follows the bend sense — the manual's "maximum field in the negative y-direction" is the `ẑ_from × ẑ_to = −ŷ` orientation. With `R > 0`, positive `Bfield` bends an **electron** toward the toCCS and a **positron** away from it (the force `q·v×B` must point into the bend; flip the sign of `Bfield` for a positron). A sign error bends the wrong way *without warning*, so confirm it from `tout` (`fBy`/`fBx`) in a one-bend run. Keep `R` positive, `R = |me*c*gamma*beta/(q*Bfield)|`; the manual's signed form `-me*c*gamma*beta/(q*Bfield)` ("Mind the SIGN!") is the same magnitude, and a negative `R` reverses the field. `b1` is the Enge fringe coefficient [m⁻¹]: `b1 ≈ 2/gap` is the manual's fallback, particles are removed at `|y| ≥ π/b1` (with the fallback `b1 = 2/gap` that is `≈ 1.6·gap`, so `b1` sets the removal radius too, not just the fringe; a small `b1` is a loose cut, far off-axis), and `b1 = b2 = 0` disables the fringe but leaves a **discontinuous** field: the run does not crash, it fights the step control — measured, a hard-edge `sectormagnet` bends 20.00002° in 0.09 s with exit 0 at `accuracy(4)`, yet prints `gpt: Percentage of failed timesteps: 47.8%` and costs 1.6–2.2× the derivatives of the same bend with `b1 = 100`; a hard-edged *map* bends 1.0 % long at the default `accuracy()` (0.20 % at `accuracy(6)`). So grep `Percentage of failed timesteps` — >20 % means a discontinuity is fighting the controller, and the cure is a fringe (`b1`) or a taper, not a geometry error ([`gpt-numerics`](../../gpt-numerics/references/integrator.md), [`discretisation`](../../gpt-numerics/references/discretisation.md)). For normal pole faces the nominal field region is the wedge bounded by the entry and exit planes, each perpendicular to its z-axis; the z-axes must intersect and must not be parallel. Without `finalCCS` half the magnet sits on each CCS, and both halves are **local** elements that may not overlap other local elements; with `finalCCS` (typically `"wcs"`) the whole magnet is positioned there and the particles stay in that frame.

**Where the magnet sits.** The magnet is positioned at the **intersection of the two z-axes** — the bend apex; §4.6.5 states it for the family: "the position of the magnet is given by the intersection of fromCCS and toCCS, fully analogous to a normal sectormagnet element". Put the toCCS origin there. With `phiin = phiout = 0` and `dl = 0`, the entry and exit planes are then at `entry = apex − R·tan(θ/2)·ẑ_from` and `exit = apex + R·tan(θ/2)·ẑ_to`, so for `R > 0` a line that starts at the wcs origin uses `Lb = R·tan(θ/2)` for its first apex. After a bend without `finalCCS` the particles live in the toCCS, so the next apex is `2Lb + D` further along that frame's z (`D` = drift between the exit and next entry plane), and the next frame is a `ccs` at that origin. **This construction requires θ < 180°.** `Lb = R·tan(θ/2)` diverges at 180° (the deck dies on `Error: Axes point in the same direction`) and turns negative past it, where the apex planes no longer bound the arc: a 200° bend never leaves the field (still on after 80 ns, ~4 turns) and silently keeps bending. For θ ≥ 180° chain two sectors, or use a field map. This runnable two-bend deck is the whole pattern (generic values, one electron), θ = 30°:

```
# Runnable: two same-sign 30 deg bends, 10 MeV electron, R = 1 m. Generic values.
K0 = 10e6 ; G0 = 1 + abs(qe)*K0/(me*c^2) ; GB0 = sqrt(G0^2-1) ;   # gamma, gamma*beta
R = 1.0 ; B = GB0*me*c/(abs(qe)*R) ;                              # |B| = p/(eR)
b1 = 100 ; b2 = 0 ; dl = 0 ; th = 30 ; D = 0.05 ;                  # examples: b1 [1/m], dl [m], th [deg], D drift [m]
Lb = R*tan(th/deg/2) ; S = 2*Lb + D ;                             # apex distance; apex step
setparticles("beam",1,me,qe,0) ; setGdist("beam","g",G0,0,3,3) ; setGBzdist("beam","g",GB0,0,3,3) ;
# apex 1 = (0,0,Lb); entry 1 = apex 1 - Lb*z_from; apex 2 = origin of c1 + S*z_c1
ccs("wcs", 0,0,Lb, cos(th/deg),0,-sin(th/deg), 0,1,0, "c1") ;
ccs("c1" , 0,0,S , cos(th/deg),0,-sin(th/deg), 0,1,0, "c2") ;
sectormagnet("wcs","c1", R, B, 0,0, dl, b1, b2) ;
sectormagnet("c1" ,"c2", R, B, 0,0, dl, b1, b2) ;
accuracy(6) ; tout(0, 4e-9, 0.02e-9, "wcs") ;
```

**Calibrate the bend; do not trust the input angle.** With `b1 > 0` and `dl = 0`, the realised bend is short of θ: at `R = 1 m`, 30°, we measured 29.65° for `b1 = 100` and 29.91° for `b1 = 400` (example values — the deficit depends on `b1`, gap, `R` and θ). Recipe: run one bend, one particle, `tout`; take the exit as the first sample after the last one with `|fB| = hypot(fBx,fBy,fBz)` above ~1e-3 of its peak (after that the particle is drifting, so a fixed time or the end of tracking reads the drift), and compute the bend as the angle between the entry and exit velocity vectors (`Bx,By,Bz`; in the x-z plane that is `atan2(Bx,Bz)`). Adjust `dl` (shifts the effective edge; ≈0.08° per mm of `dl` here) or scale `Bfield` (prefer `dl`: `Bfield` also changes the rigidity), then re-run. Finally re-measure the **assembled chain**: adjacent fringes superpose across the gap, so the total is not the sum of isolated bends (same example: two isolated 30° bends = 59.31°, the chained pair = 59.81°). The manual's half-chicane (§4.6.14.2) is the same mechanism with the rotation sign **alternating** between the two bends; it leaves the beam parallel to its entry, offset by `d`, and is a chicane, not an arc template.

## Electrostatic (§4.5)

`ecyl(ECS,R,L,E)`, `ehole(ECS,R,E1,E0)` (apertured plate between two uniform-field regions — Einzel-lens building block), `erect(ECS,a,b,L,E)`, `ezgauss(ECS,amplitude,width,order)` (Gaussian Ez + analytic off-axis), `pointcharge(ECS,Q)`, `circlecharge(ECS,R,lambda)`, `linecharge`, `platecharge`.

## RF / time-varying (§4.4)

Only `TM*10gauss`/`TE110gauss` carry proper transverse fringe fields; for real cavities use field maps.

| Command | Signature | Mode |
|---|---|---|
| `TM010cylcavity` | `(ECS, L, R, A, phi)` | pillbox accelerating TM010 |
| `TM010gauss` | `(ECS, A, sigma, phi, omega)` | Gaussian accelerating profile |
| `TE011cylcavity` | `(ECS, L, R, A, phi)` | pillbox TE011 |
| `TM110gauss` / `TE110gauss` | `(ECS, A, sigma, phi, omega)` | deflecting modes |
| `trwcell` | `(ECS, Ezef, phi, w, L)` | one traveling-wave cell |
| `trwlinac` | `(ECS, ao, Rs, Po, P, Go, thetao, phi, w, L)` | constant-gradient TW linac |

`phi` = RF phase [rad], `omega`/`w` = angular frequency [rad/s].

## Field maps (§4.7) — imported external fields

Map input **must be GDF**; convert an ASCII table with `asci2gdf` (see [`cli.md`](cli.md)). 1D uses splines; 2D/3D use bi/tri-linear interpolation. The `*fac`/`ffac` argument scales the field; the column-name strings **name** the GDF arrays used as axes and field components. **Laying out a hand-made map file — row pairing, grid rules, dtype, ECS origin, plus a runnable self-test and the ECS-vs-WCS strategy for many-element layouts — is in [`field-maps.md`](field-maps.md).** Maps are global elements, so the stepper can jump over a thin one ([`output.md`](output.md)).

- **1D on-axis:** `map1D_B(ECS,"map.gdf","z","Bz",Bfac)`, `map1D_E(ECS,"map.gdf","z","Ez",Efac)`, `map1D_TM(ECS,"map.gdf","z","Ez",fac,phi,w)`
- **2D cyl-symmetric:** `map2D_B(ECS,"map.gdf","r","z","Br","Bz",Bfac)`, `map2D_E(...,"Er","Ez",Efac)`, `map25D_TM(...,"Er","Ez","Bphi",ffac,k,phi,w)` — `k` is the longitudinal wavenumber [m⁻¹], **0 for a standing wave**; worked 2.5-D self-test in [`field-maps.md`](field-maps.md)
- **3D:** `map3D_E(...,"x","y","z","Ex","Ey","Ez",Efac)`, `map3D_B(...,"Bx","By","Bz",Bfac)`, `map3D_TM(...,Ex..Ez,Bx..Bz,ffac,phi,w)`, `map3D_Ecomplex(...)` (imports CST MW-Studio eigenmodes)

## Drift & geometry (§4.11)

`drift(ECS, L [, R])` — fast local drift with optional aperture radius R. `ccs(ECS, "name")` — define a Custom Coordinate System. `aperture`/`rmax`/`xymax`/`zminmax` — particle removal (see [`output.md`](output.md)).

## Particle removal — two different mechanisms, one silent

Measured on a 100 MeV beam, σ_x = σ_y = 100 µm:

| command | mechanism | consequence |
|---|---|---|
| `aperture(ECS,CST,r)` **(and `rmax`, `zminmax`)** | **end-of-step user function**, not an element | the removal test happens only at the *end* of a step, so a particle crossing the plane between two accepted steps is **not tested and survives**: with free steps, 20001/20001 passed a gap that should have kept 1182/3001; `dtmax ≈ 3 mm` (one gap diameter per step) fixed it. Treat any aperture as needing `dtmax ≈ min(gap, radius)` |
| `multislit(ECS,"z",z0,a,b,L,pitch,N)`, `xymax`, `gminmax` | **true local elements** | no `dtmax` needed — `dtmax 1e-9` vs `1e-13` is bit-identical (0.21 s vs 16 s) |

The tell is `gpt -v`: a run whose only cuts are `aperture`/`rmax`/`zminmax` reports **"0 local, 0 global elements"**. Also `multislit`'s `a`, `b`, `L` are **full** widths (a slit of full width `a` passes `|x| < a/2`), and `N = 1` leaves a spurious half-slit at `|x| = pitch`. `gminmax` only *deletes* particles outside a γ window — it never shifts their energy, so a "collimation" done with it is not an energy cut.

_Advanced field modules — BEM (`BEMcharges`, `map1D_E_Ylm`) and CSR (`csr1d`) — have their own references ([`bem.md`](bem.md), [`csr.md`](csr.md)) and skills ([`gpt-bem`](../../gpt-bem/SKILL.md), [`gpt-csr`](../../gpt-csr/SKILL.md)). Raw manuals: [`manuals/GPT-BEM.md`](manuals/GPT-BEM.md), [`manuals/GPT-CSR.md`](manuals/GPT-CSR.md)._
