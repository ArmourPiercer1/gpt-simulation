# GPT reference — beamline & field elements

> Distilled from UserManual §4.4–4.7 (part1) and §4.7.14–4.11 (part2). Long-tail (full signatures, fringe-field params): [`manuals/UserManual-part1.md`](manuals/UserManual-part1.md) + [`part2`](manuals/UserManual-part2.md) (or `UserManual.pdf`).

**Every field element's first argument is an ECS** (`"wcs","z",pos, ...`) — see [`coordinates-units.md`](coordinates-units.md). Keywords are effectively case-insensitive in the manual's examples.

## Magnetostatic (§4.6)

| Command | Signature | Use |
|---|---|---|
| `solenoid` | `(ECS, R, I)` | single current loop; analytic everywhere — good for aberration studies |
| `bzsolenoid` | `(ECS, R, L, nI)` | solenoid as a current sheet of length L |
| `bzgauss` | `(ECS, amplitude, width, order)` | Gaussian on-axis Bz + off-axis expansion (order 0–9) |
| `quadrupole` | `(ECS, L, Go [, b1])` | magnetic quad, gradient Go [T/m]; give `b1≈π/r_bore` for 3D Enge fringe, omit for hard-edge |
| `sextupole` | `(ECS, L, G)` | hard-edge sextupole |
| `bmultipole` | `(ECS, zlen, Bdip,Bdl,Bb1, Gquad,Gdl,Gb1, Hsext,Hdl,Hb1, Ooct,Odl,Ob1)` | combined dip+quad+sext+oct, Enge fringes |
| `sectormagnet` | `(fromCCS, toCCS, [finalCCS], R, Bfield, [phiin,phiout,dl,b1,b2])` | sector bend; **moves particles between CCS** |
| `isectormagnet` | `(fromCCS, toCCS, [finalCCS], R, Bfield, Bdl,Bb1, Gquad,Gdl,Gb1, Hsext,Hdl,Hb1)` | indexed (combined-function) sector bend |
| `rectmagnet` | `(ECS, a, b, Bfield, dl, b1, b2)` | rectangular magnet with fringe |
| `linecurrent` | `(ECS, x1,y1,z1, x2,y2,z2, I)` or `(ECS,"coil.gdf","x","y","z",I)` | straight segments / coil loops |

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

Map input **must be GDF**; convert an ASCII table with `asci2gdf` (see [`cli.md`](cli.md)). 1D uses splines; 2D/3D use bi/tri-linear interpolation. The `*fac`/`ffac` argument scales the field; column-name strings tell GPT which GDF arrays are which axis/component.

- **1D on-axis:** `map1D_B(ECS,"map.gdf","z","Bz",Bfac)`, `map1D_E(ECS,"map.gdf","z","Ez",Efac)`, `map1D_TM(ECS,"map.gdf","z","Ez",fac,phi,w)`
- **2D cyl-symmetric:** `map2D_B(ECS,"map.gdf","r","z","Br","Bz",Bfac)`, `map2D_E(...,"Er","Ez",Efac)`, `map25D_TM(...,"Er","Ez","Bphi",ffac,k,phi,w)`
- **3D:** `map3D_E(...,"x","y","z","Ex","Ey","Ez",Efac)`, `map3D_B(...,"Bx","By","Bz",Bfac)`, `map3D_TM(...,Ex..Ez,Bx..Bz,ffac,phi,w)`, `map3D_Ecomplex(...)` (imports CST MW-Studio eigenmodes)

## Drift & geometry (§4.11)

`drift(ECS, L [, R])` — fast local drift with optional aperture radius R. `ccs(ECS, "name")` — define a Custom Coordinate System. `aperture`/`rmax`/`xymax`/`zminmax` — particle removal (see [`output.md`](output.md)).

_Advanced field modules — BEM (`BEMcharges`, `map1D_E_Ylm`) and CSR (`csr1d`) — have their own references ([`bem.md`](bem.md), [`csr.md`](csr.md)) and skills ([`gpt-bem`](../../gpt-bem/SKILL.md), [`gpt-csr`](../../gpt-csr/SKILL.md)). Raw manuals: [`manuals/GPT-BEM.md`](manuals/GPT-BEM.md), [`manuals/GPT-CSR.md`](manuals/GPT-CSR.md)._
