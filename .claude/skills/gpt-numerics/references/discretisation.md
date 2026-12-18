> Measured on GPT "Oct 14 2024" (Windows build, WSL interop), electrons unless stated. Every number below comes from a run in `work/num/interp/`; the decks are reproduced at the end.

**File manifests are trilinear.** `map3D_B` error on `x²` is `+t(1−t)Δ²`, max `Δ²/4` at cell centre; measured/predicted = 1.000 at N = 5…129, fitted order **2.0000**. `map2D_E`/`map25D_TM` are bilinear with the identical law; `map1D_B` is a C² cubic spline, ~500× better on a smooth profile (2.4e-6 vs 1.25e-3 at Δ = 1 mm).

**Budget by curvature, not aperture:** `|ΔB|/B₀ = (Δ/σ)²/8` for curvature scale σ (Gaussian check: 1.93e-3 measured vs 1.95e-3 predicted at Δ = σ/8). 1e-3 needs **Δ ≤ σ/11**, 1e-4 needs **σ/36**, **σ/20–σ/25** if the fringe tails must hold 1e-3 (tail relative error is 0.375(Δ/σ)²). A linear gradient — quadrupole body, dipole body — is reproduced **exactly at any Δ**: the error is made only by `B″`, so mesh the fringe, leave the uniform stretch coarse.

**Outside the grid the field is exactly 0, silently, exit 0.** At the last node the value is exact; **+1 µm** outside it is 0, and one coordinate out of range zeroes the whole vector. A uniform 5 mT dipole on `|x| < 10 mm` bends a βz = 0.5 track by 0.117 rad at x = 0, 0.109 rad at x = 9 mm and **0.00000 rad at x = 10.5 mm** — it flies straight through and the run reports success. Check every map extent against the beam envelope.

**Hard edges are a silent accuracy loss, not a stall.** A 0→B₀ step at the grid boundary bends 1.00 % long at default `accuracy()` (0.20 % at `accuracy(6)`) in 0.07 s, exit 0 — identical to a `tanh` taper narrower than one cell. Taper width is physics: a `tanh(w)` edge has `∫s(1−s)dz = w/2`, the fringe integral of an Enge edge with **b1 = 2/w**; set **w = 2/b1** and keep **w ≥ 4Δz** or the taper is invisible (w = 0.02 mm reproduced the hard-edge answer exactly).

**`sectormagnet` fringe deficit is exactly `Δθ = 0.65/(R·b1)` rad**, independent of θ: `deficit·b1 = −37.32°` constant to 0.1 % over b1 = 100…3000 (R = 1 m, θ = 20°). `dl` cures it: 1 mm moves the bend 0.084 deg/mm (not the naive θ/L = 0.057, and the slope drifts 0.092→0.077 over ±6 mm), so `dl = 37.3/(b1·0.084)` mm; one correction leaves ≤ 0.013° at b1 = 100, ≤ 0.003° at 400. The fringe does **no** focusing — `dx'/dx = −sinθ/R` to 0.1 % from b1 = 0 to 400; pole faces do: −0.342, −0.217, −0.088, +0.193 at φ = 0, 5, 10, 20° (1.4× tan φ/R at small φ, far from the linear superposition at 20°), so track rays, don't compose thin-edge formulas.

**Space charge:** `spacecharge3Dmesh` needs **≥16 lines per beam radius for ~10 %, ≥32 for ~5 %** (2→−53.6 %, 4→−27.5 %, 8→−10.2 %, 16→−5.6 %, 32→−4.7 % against an infinite cylinder; the residue is finite bunch length, −1.15 % at L = 200 R). Roughness is mesh-limited, not shot noise: 22 % at N = 1000 → 10.8 % at N = 16 000 (1/√N would give 5.6 %); refine lines, not macroparticles. A sparse bunch is blind: two particles 0.4 mm apart with a 5.6e4 V/m mutual field read **Ex = 0**; one macroparticle reads exactly 0 in every model. `spacecharge3Dtree`/`3D`/`3Dclassic` need `setrmacrodist("beam","u",rmacro,0)`.

**The mesh box is a grounded wall that follows the beam.** Default `Boundaries` is `"DDD DDD"`, default box 5σ = 2.5 R: image effect −0.4 % there, −4.6 % at 2σ (1 R), **−50 % at 1σ**. Offsetting the beam 0→0.4 mm changes ⟨Ex⟩ by 0.000 V/m (box recentres, `MeshBoxXYmax` included) — no way to model an off-centre beam in a fixed pipe; the only knob is box size.

**`overlaptest()`:** local elements may overlap only up to the **neighbour's centre** ([0.15,0.25] vs [0.20,0.30] passes; [0.10,0.30] vs [0.20,0.30] aborts, exit 1, tracking never starts, message names both elements). Silent when clean — use `gpt -v`, which also prints each local element's range. **Maps are global elements and are never checked**: two maps on the same space sum silently (1 mT + 2 mT → 3 mT).

**Manual errata:** §4.7 signatures drop the transform argument — it is `map1D_B("wcs","I","m.gdf","z","Bz",1)`, and omitting `"I"` gives `Error: Unknown coordinate transform: 'm'`. Eq. 4.139 should read `(1−t)`, not `(t−1)`; §4.8.1.9's interpolation formula is garbled; §4.7's "bilinear" is trilinear; §4.6.14 writes `d1` in the table and `dl` in the text.

**Self-test** (`decks/make_map.py` + `decks/map_probe.in`): map `Bz = 1 + 1000·x` on ±10 mm, then `gpt -o p.gdf map_probe.in px=…` must give `fBz` = −8.9 T at px = −9.9 mm, 10.9 T at +9.9 mm and **0** at 10.0001 mm. All three exact means the map, its extent and your units are right.

## Self-test: is my map, its extent, and my units right?

`map.gdf` with `Bz = 1 + 1000·x` on |x| ≤ 10 mm (`easygdf`, one flat row per grid point), then a
static probe at three x:

```
setparticles("beam",1,me,qe,0) ;
setxdist("beam","d",px) ; setydist("beam","d",0) ; setzdist("beam","d",0) ;
setGdist("beam","d",1.0) ;
map3D_B("wcs","I","map.gdf","x","y","z","Bx","By","Bz",1) ;
tout(0) ;
```

`gpt -o p.gdf probe.in px=-0.0099` → `fBz` = −8.9 T; `px=0.0099` → 10.9 T; `px=0.0100001` → **0**
(flying straight through "the magnet"). A linear field is reproduced exactly, so any deviation
is your own bug; the third probe is the silent-out-of-range trap.
