# GPT reference — coordinate systems, units, particle state

> Distilled from UserManual §1.4, §1.6–1.7. Long-tail: [`manuals/UserManual-part1.md`](manuals/UserManual-part1.md) (or installed `UserManual.pdf`).

## Units — SI everywhere, with three conventional exceptions

All parameters are **SI** (m, s, kg, C, V/m, T) unless a command says otherwise. Conventional non-SI quantities you will meet:

| Quantity | Unit | Note |
|---|---|---|
| Energy | **eV** | `E = (G-1)*me*c^2/|qe|`; deck often sets `Eo` in eV and derives `G` |
| Transverse emittance | **m·rad** | quote as π·mm·mrad by ×1e6 (`nemixrms`, `nemiyrms`, `nemirrms`) |
| Longitudinal emittance | **eV·s** | `nemizrms` |

Useful built-in constants in the deck language: `c`, `pi`, `deg`, `me`, `mp`, `qe`, `eps0`, `mu0`. Constants `m`,`q` default to `me`,`qe`. Note `deg = 180/pi`, so **radians = degrees/deg** — e.g. `45/deg` is 45° in radians.

## Particle state (per macro-particle)

- **Position** `x,y,z` [m]; `rxy = sqrt(x²+y²)` [m].
- **Momentum**, internal: normalized **`GBx,GBy,GBz` = γβx,γβy,γβz** (dimensionless). In **output** the same state is written as normalized velocity **`Bx,By,Bz` = βx,βy,βz** plus **`G` = γ** (Lorentz factor). So a deck sets `GB*`; output/analysis reads `B*` and `G`.
- **`m`** [kg], **`q`** [C] per elementary particle; **`nmacro`** = elementary particles per macro-particle; **`rmacro`** [m] = macro-particle radius (space-charge softening).
- Screen output additionally records **`t`** [s] (crossing time). `tout` additionally records fields `fEx..fEz` [V/m], `fBx..fBz` [T]. Spin mode (`gpt -s`) adds `spinx,spiny,spinz,sping`.

_Charge only matters when a space-charge element is present; otherwise `Qtot` is ignored (e.g. `setparticles(...,0.0)` ⇒ `nmacro=0`)._

## Coordinate systems

- **WCS** — World Coordinate System, the base right-handed Cartesian frame. Name: `"wcs"`.
- **ECS** — Element Coordinate System. **First argument of almost every field element.** The element's field is authored at its own origin; the ECS places/orients it in the world.
- **CCS** — Custom Coordinate System, a named frame for beamlines that bend. Benders (`sectormagnet`, `isectormagnet`) move particles **from one CCS to another**; screens/tout/snapshot can output relative to a CCS. Define with `ccs(...)`.

### The `"wcs","z",pos` idiom (ECS spec)

Base frame name, then a **transform string** + its parameters. Transform letters **concatenate, applied right-to-left**:

| Letter | Meaning |
|---|---|
| `"I"` | identity (place at base origin) |
| `"x"/"y"/"z", d` | translate along that axis by `d` [m] |
| `"X"/"Y"/"Z", phi` | rotate about that axis by `phi` [rad] |
| `"A", ux,uy,uz, phi` | rotate `phi` about arbitrary axis (ux,uy,uz) |
| `"L"/"G"` | force local / global |

Examples (all real GPT idioms):
- `quadrupole("wcs","z",0.2, 0.1, 3.90)` — quad centred 0.2 m downstream, length 0.1 m, gradient 3.90 T/m.
- `quadrupole("wcs","zZ",1, 45/deg, ...)` — a rolled (skew) quad: shift to z=1, then roll 45°.
- `screen("wcs","I",5)` — screen plane at z=5 m.

_See also [`elements.md`](elements.md), [`output.md`](output.md)._
