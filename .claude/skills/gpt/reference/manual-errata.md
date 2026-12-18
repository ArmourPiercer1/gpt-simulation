# GPT reference — manual errata and clarifications

> Places where the shipped manuals (`manuals/UserManual-part1.md`, `part2.md`, `Aberrations.md`,
> `GPT-CSR.md`, `GPT-BEM.md`, `ProgRef.md`) are wrong, incomplete, or silently out of date for the
> Oct-2024 build. Each row was verified by a run or a direct measurement; the last column says what
> to do instead. Cite the manual section, not this file, in a report — this file is the correction.

| manual says | reality (measured) | do this |
|---|---|---|
| §4.7 element signatures: `map1D_B("map.gdf","z","Bz",1)` | the **coordinate transform string** is a required second argument; without it `Error: Unknown coordinate transform: 'm'` (the file name is parsed as a transform) | `map1D_B("wcs","I","map.gdf","z","Bz",1)` |
| Eq. 4.139 in the fringe-field derivation reads `(t−1)` | sign is wrong; the Enge profile is `1/(1+exp((1−t)·…))` | use `(1−t)` |
| §4.8.1.9 field-expansion formula | typeset garbled in the shipped markdown | read the code path in §4.8.1.7 instead |
| "bilinear interpolation" of GDF field maps (§4.6) | interpolation is **trilinear**; the on-axis value is exact only at a node, and the error inside a cell is `(Δ/σ)²/8` | keep `Δ ≤ σ/3` ([`field-maps.md`](field-maps.md)) |
| §4.6.14 uses `d1` for one derivative and `dl` for another | inconsistent; both appear for the same symbol | trust the worked example, not the symbol |
| part1:7131 "`Qtot` is ignored when there is no space-charge element" | `nmacro = Qtot/(N·q)` is set regardless — `Qtot` always sets the macroparticle weight, so a `Qtot=0` deck has zero-charge macroparticles but a valid weight | pass the real `Qtot` even for optics-only decks if you will quote charge |
| part1:796 "shot noise is reduced to 1/N" | true only for the *first* projection; the full phase-space noise scales as `N^−1.05` | quote the estimator you used ([`randomness.md`](../../gpt-numerics/references/randomness.md)) |
| §4.8.1.10 aspect-ratio scaling of the space-charge mesh | the advice ("the number of lines is automatically adapted to the aspect ratio") does not reproduce; error follows **lines per σ of the box** | size the mesh in lines/σ yourself ([`spacecharge.md`](spacecharge.md)) |
| `spacecharge3Dmesh` defaults are "sensible" and the manual gives no accuracy target | defaults are `MeshNbunch = N^(1/3)`, `MeshBoxSize 5`, `MeshBoxAccuracy 0.3` → **+1.78 %** field error at 0.9a with 20 k particles | `"MeshNbunch",32,32,32,"MeshBoxSize",5,"BoundaryOpen"` → −0.05 % |
| `MeshBoxAccuracy 0` means "no enlargement" (set it for box scans) | it is not exact (0.7 % box enlargement over a 20× size sweep) and costs 5–20× per solve — with a 49-frame deck it turned 13 s into > 90 s and `-1` never finished | omit the option; to pin the box pass `1e9` |
| part1:8317 vs the parameter table at part1:3119: `dtmax 150` | the table's shorthand does not parse (`Error: syntax error`); the statement is `dtmax=expression ;` | write `dtmax = 1e-12 ;` |
| the parameter table lists `dtmaxt` as a statement `dtmaxt 150` | same: it is `dtmaxt(tstart,tend,dtmax) ;` | use the call form |
| §4.8.1.1 `MeshBoxSize` is "the box size" | the box is pinned by the **beam moments**: the far plane sits at `mean_z + Nstd·σ_z`, so `Nstd` must match the file actually loaded, and the transverse size follows the beam | compute `Nstd = (d−mean_z)/σ_z` ([`spacecharge.md`](spacecharge.md)) |
| `spacecharge3D()` takes the same options as the mesh solver | any option is a hard syntax error: `spacecharge3D(["[Single|Mixed|Double]Precision"])` | options only on mesh/tree solvers |
| space-charge field can only be inferred from trajectories | every `tout()` group carries `fEx..fBz` = the space-charge E and B | read them; validated to 0.03 % |
| `MeshBoxXYmax`, `BeamScale`, `SolverAcc` are documented options (an earlier note in this skill said they abort) | they do **not** abort: 18 runs, exit 0, 0 warnings; they behave as documented (clip −3 %, no-op, convergence ±6e-5). Degenerate boxes cause the stalls | use them; expect no crash |
| `BEMmesh` "conditions the mesh" — no caveat about flat faces | a flat electrode face keeps **2 triangles**, and the field is then 2–4× wrong (∫E·dz = 3.5 kV vs 5.07 kV applied) | build plane electrodes from boxes; gate on ∫E·dz ([`bem.md`](bem.md)) |
| `writedG` writes "the energy loss" | it writes **Δγ** (Lorentz-factor change); no unit or definition appears anywhere in the manual or ProgRef | `ΔE[MeV] = dG·0.511` ([`csr.md`](csr.md)) |
| `CSRprecision` is the accuracy knob | it is history *storage*: 3→6 changes the loss by 0.02 %; **`Points`** moves it 2 % | tune `Points`; confirm with a `dtmax` halving ([`csr.md`](csr.md)) |
| `csr1d` "includes the effect of the beam pipe" | it takes no gap/half-height argument; `scatterpipe` is a surface a divergence-free beam never crosses — a 20 mm → 1.5 mm chamber test is **bit-identical** | no shielded CSR result is obtainable |
| `Aberrations.md` §2 calls `C1` "the defocus" and never lists output names | in a solenoid the linear map is `x = C1x′ − 2·rot1100·y′`, so the focus is `√(C1²+(2·rot1100)²)`; chromatic orders are `C1_1`, `C1_2` (`C1_c` does not exist); the printed `C3` is `4·dz/α²` with the Scherzer sign reversed | read [`aberrations.md`](aberrations.md) before quoting a coefficient |
| `aberrations(order)` cost is unmentioned | it dominates: 0.19 s → 26 s at order 5, 52 s with five screens (200 particles) | fit the lowest sufficient order |
| `cli.md`/the skill list `gdfa`, `asci2gdf`, `gdf2a`, `gdf2vtp` | several builds ship **none** of them (`command not found`); `gpt`, `mr` are the only guaranteed binaries | read GDF in Python ([`analysis-gdfa.md`](analysis-gdfa.md)) |
| `multislit(a,b,L,…)` argument meaning | `a`, `b`, `L` are **full** widths; `N=1` leaves a spurious half-slit at `|x| = pitch` | halve before comparing with a slit radius |
| §1.5 second-order convergence of `spacecharge3Dmesh` | **correct** — measured p = 1.9 ± 0.2 | trust the order, not the default mesh |

_Contributions welcome: add a row only with a reproducible command and the observed output._

| `tout(t)` placed at exactly `tmax` | the frame is silently dropped: a **192-byte gdf with no `time` block**, exit 0, normal log | keep `tmax` strictly larger than the last `tout` |
| `setfile` and `setparticles` can be combined to add particles to a loaded beam | `setparticles` **before** `setfile` wipes the loaded beam with no warning (4000 → nothing) | call `setfile` alone |
| `aperture`/`rmax`/`zminmax` clip the beam | they are **end-of-step user functions**, not elements: with free steps a particle crossing between two accepted steps is never tested (40000/40000 passed a radius that should keep ≤16 %). `gpt -v` reporting "0 local, 0 global elements" is the tell | add a step bound `dtmax = … ;` sized `≈ min(gap,radius)/(βc)`, or count rays on a screen instead |
| `setrxydist(set,"u",center,width)` samples a disk | the radial coordinate is **signed** and folded: `center=0` gives a ring at `width/2` (all particles at exactly r = width/2, σ = 0) | for a filled disk use `center = R/2, width = R`; for a filled square use `setxdist`/`setydist` |
