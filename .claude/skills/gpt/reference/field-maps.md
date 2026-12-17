# GPT reference — authoring field maps & placing many field elements

> Distilled from UserManual §4.7 (map elements) and §4.6.14.1 (CCS transfer). Signatures: [`elements.md`](elements.md); converters and analysis tools: [`cli.md`](cli.md).

A hand-written map fails silently: the file loads, the run exits 0, and the field is wrong — values paired with the wrong coordinates, a component left at zero, too few rows for the grid. Settle the layout once with a self-test before any physics.

## The layout the signatures do not state

A map is one GDF block whose children are the axis arrays and the field arrays, each a **flat row table** of `N = N1·N2·N3` entries.

| Rule | Detail |
|---|---|
| **row pairing** | one row per grid point, and every array raveled the **same way** from one `meshgrid(..., indexing="ij")`. The expensive mistake is generating coordinates one way and values another (transposed meshgrid): the map loads, interpolates, and is wrong at every point except the symmetric ones. GPT rebuilds the grid from the columns, so no particular axis has to be outermost — but the rows must still form a tensor nesting (a scattered row list is rejected: `map3D_B: XYZ data does not contain linearly increasing tensor grid`). |
| **grid** | complete tensor grid, gridlines strictly ascending per axis. **3D may be non-equidistant**; **2D/2.5D is specified as uniform to ±10⁻³ Δ** (the reader infers `rmin/rmax/Δ` from the columns and the manual says the points are checked against that tolerance), but **this build does not enforce the check**: a line displaced by 10 % of Δ was accepted and read at its true position (0.9Δ → 263 158; 0.999Δ → 250 125). So a non-uniform 2D/2.5D grid loads and is used, but it is outside the spec — do not rely on GPT to reject one. The one grid GPT rejects is non-monotonic or duplicated, loudly: `map25D_TM: RZ data does not contain linearly increasing tensor grid` (same message with `XYZ data` from `map3D_B`). |
| **dtype** | every array must be floating point and exactly `N1·N2·N3` long. A short array fails with `Invalid length of "Er": Contains 3 points where 6 are required`; an integer map fails earlier with `... does not contain linearly increasing tensor grid`. |
| **frame** | coordinates are in the **element's ECS**, not the world. Generate in world coordinates and instantiate with `("wcs","I")` when you do not want to reason about rotations. The base frame must be `"wcs"` (or a transform string on it) unless the *particles* have been transferred into that CCS: a map on a named CCS is invisible to a beam still in wcs and reads **zero field with exit 0** ([`coordinates-units.md`](coordinates-units.md)). |
| **strings** | the strings **name** the arrays in the file: GPT looks each one up by name (`Cannot load array "x"` if absent), so child order does not matter. Swapping two strings reinterprets the same file, and the array length must be exactly `N1·N2·N3`. |

## Self-test: write a map, read one point back

Make a throw-away map whose field value encodes the coordinates (`Bz = 1000x + 100y + 10z`), then probe one point with **three different** coordinates:

```python
import numpy as np, easygdf
x = np.array([0., 1., 2.]) ; y = np.array([0., 1.]) ; z = np.array([-1., 1.])
X, Y, Z = np.meshgrid(x, y, z, indexing="ij")          # X[i,j,k] = x[i], ...
Bz = 1000*X + 100*Y + 10*Z
cols = {"x": X, "y": Y, "z": Z, "Bx": np.zeros_like(Bz),
        "By": np.zeros_like(Bz), "Bz": Bz}
easygdf.save("map.gdf", blocks=[{"name": "map", "value": 0.0, "children": [
    {"name": k, "value": v.ravel().astype(float), "children": []} for k, v in cols.items()]}])
```

```
setparticles("beam",1,me,qe,0) ;
setxdist("beam","d",2) ; setydist("beam","d",1) ; setzdist("beam","d",-1) ;
setGdist("beam","d",1.000001) ;
map3D_B("wcs","I","map.gdf","x","y","z","Bx","By","Bz",1) ;
tout(0) ;
```

`fBz` must read **2090 T** (= 1000·2 + 100·1 + 10·(−1)). Both usual mistakes are silent: values computed on a transposed meshgrid (x and y swapped) read **1190 T**, (y,z) swapped read **1910 T**, exit 0 — and swapping the *coordinate columns* instead is accepted as well, reading **0 T** as soon as the mislabelled axis no longer covers the probe point (out of range is not an error). Choose three **different** coordinates: a probe at `(1,1,0)` reads 1100 T under every permutation and proves nothing. Keep this deck beside the generator: it costs a second.

`(r,z)` maps take the same treatment — one row per grid point from a single meshgrid, all arrays present even when a component is zero (a missing one fails with `Cannot load array "Ephi"`). A map is a **global** element, so a thin mapped field can be stepped over — bound the step ([`output.md`](output.md)).

## 2.5-D maps and the RF phase

`map25D_TM(ECS,"map.gdf","r","z","Er","Ez","Bphi",ffac,k,phi,w)` reads a cylindrically symmetric TM field on an `(r,z)` grid; the strings name the columns exactly as for `map3D_B`, and the element's z axis is the symmetry axis. Trailing arguments:

| Arg | Meaning |
|---|---|
| `ffac` | field scale — scan this instead of regenerating the file |
| `k` | longitudinal wavenumber [m⁻¹]; **`0` for a standing wave** (the usual cavity case) |
| `phi` | RF phase [rad] |
| `w` | angular frequency [rad/s]; `0` freezes the field in time |

`Er`,`Ez` are multiplied by `cos(w·t − k·z + phi)` and `Bphi` by `−sin(…)`. Self-test it with a static 10 mm gap at 1 MV/m: the kinetic energy must rise by 10 keV (G: 1.0198 → 1.0394) with `phi = 0` and not at all with `phi = pi/2` — and note the sign, `Ez < 0` accelerates an electron travelling in +z.

```python
import numpy as np, easygdf
r = np.array([0., 0.02, 0.04]) ; z = np.array([0., 0.005, 0.01])
R, Z = np.meshgrid(r, z, indexing="ij")
cols = {"r": R, "z": Z, "Er": np.zeros_like(R),
        "Ez": np.full_like(R, -1e6), "Bphi": np.zeros_like(R)}
easygdf.save("gap.gdf", blocks=[{"name": "gap", "value": 0.0, "children": [
    {"name": col, "value": v.ravel().astype(float), "children": []} for col, v in cols.items()]}])
```

```
setparticles("beam",1,me,qe,0) ;
setzdist("beam","d",0) ; setGBzdist("beam","d",0.2) ;
map25D_TM("wcs","I","gap.gdf","r","z","Er","Ez","Bphi",1,0,0,0) ;
dtmax = 1e-13 ;
snapshot(0,4e-10,5e-11) ;
```

`G` goes 1.0198 → 1.0394 (ΔK = 10.0 keV) with `phi = 0` as written; replace that `phi` with `pi/2` and it stays 1.0198 while the particle drifts straight through. The probe is on the axis (`r=0`), where only `Ez` acts. Turn on `w` only after the static pair passes.

## Placing many field elements

- **One element, one ECS.** The ECS is a rigid transform of the element's own frame, so an element whose field direction must follow the beam needs a different rotation per instance. Most "the field points the wrong way" bugs are an ECS rotation that was reasoned about instead of measured.
- **World-coordinate maps for layouts that turn by more than a few degrees.** Author each field in world coordinates and instantiate with `("wcs","I")`: the file carries its own orientation, so there is no rotation argument left to get wrong. The price is that fields **add** wherever their supports meet — at a shared boundary GPT's interpolation blends the two magnets, and a beam crossing near it sees a field belonging to the neighbour. Keep the supports disjoint (or generate one map that contains both, partitioned so every cell belongs to exactly one element and cells outside every support are zero) — and check the isolated element *and* the pair ([`elements.md`](elements.md) `sectormagnet` is the alternative when the geometry is a pure bend).
- **CCS chaining when you want bend-local parameters.** Declare frames with `ccs(...)`, let `sectormagnet(fromCCS,toCCS,[finalCCS],…)` bend and transfer in one step, and use `ccsflip` when only the frame must change. Passing `finalCCS` (usually `"wcs"`) positions the whole magnet there and leaves the particles in that frame, which avoids the half-on-each-CCS bookkeeping.
- **Verify the first instance before adding the second.** Energy unchanged across a bend, exit direction = entry + bend angle, and one explicit 2-element check against the geometry you drew. A chain that is wrong at the first element stays wrong at the last and reads like a physics error.

_See also [`elements.md`](elements.md) (`sectormagnet` fringe and CCS rules), [`output.md`](output.md) (step size over thin fields), [`cli.md`](cli.md) (`asci2gdf`, `easygdf`)._
