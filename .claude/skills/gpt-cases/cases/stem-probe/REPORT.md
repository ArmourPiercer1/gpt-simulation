# stem-probe — what GPT actually says about a single-loop solenoid objective

**Geometry.** 200 keV electrons, point source at the origin, `solenoid("wcs","z",zlens,Rcoil,I)`
= one current loop (analytic field *everywhere*, [G1] §4.6.16), `aberrations(N,"MinR2",0.99)` per
screen. Nominal case: Rcoil=5 mm, zlens=300 mm, I=4100 A → f_eff=8.14 mm, v=8.37 mm.
λ(200 kV)=2.508 pm; β=0.6968.

## 1. Falsifiable targets

| # | target | measured | verdict |
|---|---|---|---|
| T1 | C3>0 at every excitation | ray trace: marginal focus **always** nearer the lens (dz/dα²<0 at I=2900…5900) ⇒ positive spherical aberration. GPT's printed `C3` carries the **opposite sign** (see §2) and at fixed R it even flips sign | **sign convention FAILS**, physics holds |
| T2 | C3∝f, exp 1.0±0.2, C3/f=O(1) | scaled lens (k=0.5,1,2: R,z,I fixed) → |C3|/f = 10634…10674, i.e. **exp = 1.00 ± 0.01**; but C3/f = **1.06×10⁴**, not O(1) | exp **PASSES**, C3/f **FAILS by ~10⁴** |
| T3 | α_opt=(λ/C3)^¼=4.7 mrad for C3=5 mm, ±20% | (λ/C3)^¼ reproduces 4.7 mrad analytically; the true minimum of (C3α³/4)⊕(0.61λ/α) is (0.813λ/C3)^¼, i.e. **3.65 mrad** for C3=5 mm (−22%). For the *measured* C3=86 m: α_opt=0.45 mrad, r=3.9 nm | formula PASSES, machine anchor unreachable, exact opt is 22% below |
| T4 | C5α⁵ turn-up, crossover at ~30 mrad | −dz/α² = 21.50, 21.85, 24.21, 16.40 m at α=2,5,10,20 mrad: the α⁴ term is **+2.8×10⁴ m⁻¹** (same sign as C3, i.e. it makes the probe *worse*), equal in size to the α³ term at a **crossover of 27.6 mrad** — but the measured 20 mrad point is already 16 mrad below the extrapolation, so the crossover is **not observable**: the polynomial model dies first (dz=−6.6 mm against v=8.4 mm) | **PARTIAL** — C5 sign/scale yes, crossover not reachable |
| T5 | Cc=∂C1/∂δ, 1.2 mm, Δf=2.0 nm @200 kV | ray trace: dz_f/dδ=(−8.97±0.05) mm per unit δ=ΔE/E at f=8.14 mm → **Cc/f=1.10**; Δf=5.8 nm for 0.33 eV. 1.2 mm ⇒ f≈1.1 mm | **PASSES** as a ratio (Cc≈1.1 f); absolute 1.2 mm needs a 7× shorter lens |
| T6 | hexapole: C3<0, |C3|∝G², A2∝G | two-hexapole ±G drift cell, point source, screens at 0.12/0.13 m: **C3<0** at every G>0, and |C3| = 0.253/2.16/23.5 m at G=100/300/1000 → **exp = 2.02±0.05**; a *single* hexapole gives A2 = 0.137/0.393/1.306 m at G=100/300/1000 → **exp = 0.98±0.01**; the pair's own A2 fits at 1.08 with ±20 % scatter (the residual is a small difference of two large kicks), so |C3|/A2² is strength-independent only when A2 is taken from its measured linear law (65±7 m⁻¹ at the 0.13 m plane). **Exponents PASS**, but the drift-cell *absolute* values are not physical (§4a) | PASS on the two laws, with a documented caveat |
| T7 | octupole, round beam: A3∝O·L, C3≈0 | A3 **is** measurable at O=2×10⁵…10⁶ T/m³ (|A3|=1.56/3.32/5.84×10⁴ m at the 0.3083 m plane, nps=4000, `aberrations(3)`) but grows as **O^0.82**, not O; the fit's R² falls 0.9996→0.9925 over that range and the printed `C3` collapses to 0.00, so the third-order model is already saturated | **PARTIAL** — A3 exists, linearity fails |
| T8 | octupole, astigmatic: C3 appears, 45° flips sign | 9-screen scan, `bmultipole` octupole (O=5×10⁵, L=8 mm) at 0.296 m, quadrupole (L=10 mm) at 0.285 m, roll 0/45°. Round-beam control (Go=0) gives **A3≠0, C3=0** at the defocus plane. With Go=2 or 4 the fit's **C3 is dropped as insignificant** (C3=0 exactly) while `Astigr` jumps to ≈1×10⁵ m and R² falls 0.999→0.994; **no sign flip is resolvable** | **FAILS** — see §4b |
| T9 | I_p∝α²d² | acceptance counted on the rays (no aperture): a circular stop of Rp=0.15 mm passes **n/N = 0.2031/0.0508/0.0128** for a cone half-angle α = 1/2/4 mrad → **exp = −1.997 ± 0.002**; and 0.2827/0.0709/0.0178 for a source side d = 0.5/1/2 mm → **exp = −1.996 ± 0.002**. Multiplying (acceptance ∝ α²) by the source area (∝ d²) gives **I_p ∝ α²d²** with both exponents inside 0.2 % of 2 | **PASSES** (±10 % target), see §4c |

## 2. Two things the brief gets wrong (measured, not argued)

**(a) The defocus of a solenoid is complex.** In a magnetic lens the linear map is
`x = C1·x′ − 2·rot1100·y′`, `y = C1·y′ + 2·rot1100·x′`. Minimising `C1` alone puts you at a
plane where `rot1100≠0`, i.e. still defocused, and `C3` is read ~1–3 m wrong. Recipe used
everywhere here: minimise `q = sqrt(C1² + (2·rot1100)²)` by linear fits of `C1(z)`, `rot1100(z)`
over the 5 best of a 9-screen scan, iterate twice, then read `C3`,`C5`,`A2`,`A3` at that plane.
With a point source GPT prints *"No spread in transverse position. Distortion and OffAxis
orders set to zero"* and **omits `acMagnification`** — the coefficient column is then raw.

**(b) GPT's `C3` is exactly 4·dz/α², i.e. minus the Scherzer-convention coefficient.** Three geometrically
similar lenses (k=0.5,1,2 ⇒ f=4.07, 8.14, 16.28 mm) give fitted `C3` = −43.45, −86.57,
−173.33 m against ray-traced `dz/α²` = −10.62, −21.30, −42.52 m: the ratio `C3_fit/(dz/α²)` is +4.03, +4.01, +4.02. So the
printed `C3` reproduces `r = C3·α³/4` **with the sign of the textbook `C3` reversed**:
undercorrected (marginal focus nearer the lens, dz<0) prints as `C3<0`. Under geometric scaling `|C3|/f` is constant to 0.4% (exp 1.00), which is
the *only* clean way to test T2 — at fixed R and swept I the fitted C3 runs −298→+218 m while
the ray trace stays negative (fig. 2b): **the fit is not a lens invariant when the lens shape
changes with excitation.**

## 3. Probe size and the diffraction gap

`r(α) = C3α³/4 ⊕ 0.61λ/α` with C3=86 m, f=8.14 mm: minimum **r=3.9 nm at α_opt=0.45 mrad**
(fig. 2a). The diffraction term is added by hand — GPT is a ray tracer and cannot produce it;
therefore the *diffraction-limited branch* of the brief (the 70 pm probe, the α²d² brightness
limit) is **not reachable in this model**, only the geometric branch plus an analytic
convolution. Nothing here contradicts the brief's claim that a 5 mm-C3 objective reaches
4.7 mrad/70 pm; it just cannot be reached with a single current loop, whose C3/f is ~10⁴.

## 4. T6, T8, T9: what was measured, and the three traps behind it

### 4a. T6 — the hexapole laws are clean, the drift-cell *scale* is not

Cell: point source, two hard-edge `sextupole` at z=0.05/0.08 m (L=10 mm) driven **antisymmetrically**
(±G, `sgn=−1`) or symmetrically, screen at 0.12 and 0.13 m. The fitted laws at the 0.13 m plane:

| G | C3 [m] | C3−C3(G=0) | A2 [m] | R² |
|---|---|---|---|---|
| 0 | +0.0325 | 0 | 0 | 1.0000 |
| 100 | −0.2657 | −0.2982 | −0.0674 | 1.0000 |
| 200 | −1.2165 | −1.2490 | −0.1995 | 1.0000 |
| 300 | −2.6677 | −2.7002 | −0.3005 | 1.0000 |
| 700 | −14.055 | −14.088 | −0.5616 | 1.0000 |
| 1000 | −29.229 | −29.262 | −0.9747 | 1.0000 |

Least squares over G=100,200,300,700,1000 (G=500 is a fit outlier at both screens — its A2 lands
near 0.23 m instead of ~0.45 m): **|C3| ∝ G^2.02**, **A2 ∝ G^1.08**. The pair's A2 is a residual of
two large, nearly equal kicks, so it is the noisy quantity; a *single* hexapole (sgn=0) removes the
cancellation and gives the cleanest A2: **0.1368/0.3931/1.3063 m at G=100/300/1000, exp 0.98 to
1 %**. So `A2 ∝ G¹`, `|C3| ∝ G²`, `C3 < 0` for the antisymmetric pair — all three T6 claims
reproduce to better than the ±15 % target.

**The trap:** in a *drift-only* cell (no lens, virtual image) GPT's `aberrations` coefficients are
**not physical**. The same point-source drift cell measured through a narrow annulus and through a
wide annulus gives A2 that differ by 2× at G=100, while `acAdjustedR2` is 1.0 and the quoted errors
are ~1e-8. A pure drift even reports `C3 = z/4` and `A3 = z/12` with all multipoles off — an
intrinsic artefact of fitting a virtual image. The **G-scaling laws above survive** (they are ratios
at fixed geometry), but **no absolute C3 or A2 may be quoted from a drift cell**. Every absolute
number must be measured at a real image (after the objective), which is what §1–§3 do.

The same rule explains a second failure: a 4f collimation telescope (L1 at 0.05, L2 at 0.15) put a
waist *inside* the hexapole pair, so both hexapoles sat in a sub-100 µm beam and returned C3=0 at
G=1000 — the corrector was simply not illuminated.

### 4b. T8 — the octupole/astigmatism coupling does not show up as a fitted `C3`

`05_octupole_astig.in` puts a rotatable `quadrupole("wcs","zZ",zq,roll,Lq,Go)` upstream of the
octupole and scans nine screens across the focus. Round-beam control (Go=0): A3 = −9561 m and
**C3 = 0.00** at the defocus plane — T7's "a single octupole cannot correct C3" reproduces.
With Go=2 and Go=4, roll=0 or 45°:

* the fit **drops C3 entirely** (C3 ≡ 0, i.e. "insignificant") at every plane with R²>0.99;
* `Astigr` grows to ≈±1×10⁵ m and alternates sign across the focus, absorbing the effect;
* R² degrades 0.9994 → 0.994 at the planes where A3 survives;
* the surviving A3 *does* change with roll (−12844 vs −6517 m at z=0.3085 for Go=2), so the
  astigmatism is present and does couple to the octupole — but into the **astigmatism/coma**
  columns, not into `C3`.

So the case's `A3 → C3 ± S3` sign-flip prediction is **not reproduced by GPT's order-3 fit**. Either
the coupling lives at higher order, or the fit's basis (C3, A3, Astig, coma) is degenerate once a
line focus is present. A cleaner test would fit the *azimuthal* dependence of the spot directly
(`xymax`/`rms` vs roll) rather than the polynomial coefficients.

### 4c. T9 — the current law holds, measured on the rays (and the `aperture` trap)

GPT has no current and no calibrated stop, so the acceptance was measured **on the rays**: one
deck per geometry, then count how many of the 40000 particles land inside a circle of radius
Rp = 0.15 mm on the screen (`decks/analyze_current.py`). A filled *square* source of side d and a
filled *square* cone of half-angle α were used because those distributions are what GPT makes
cleanly (§4d); for Rp below both d/2 and α·z the circular stop sits entirely inside the square, so
the exact prediction is π Rp²/d² and π Rp²/(4 α² z²).

| geometry | values | measured n/N | prediction | fit |
|---|---|---|---|---|
| cone half-angle α | 1, 2, 4 mrad | 0.20310, 0.05080, 0.01275 | 0.20306, 0.05077, 0.01269 | **α^−1.997** |
| source side d | 0.5, 1, 2 mm | 0.28273, 0.07093, 0.01777 | 0.28274, 0.07069, 0.01767 | **d^−1.996** |

Every point is within 0.5 % of the geometric value and the two exponents are within 0.2 % of −2, so
the transmitted fraction is the product (acceptance solid angle)×(source area) and
**I_p ∝ α²d²** — the T9 target, at ±10 %, is met. What this does *not* test is the brightness B
itself (GPT carries no source brightness); the law is verified as geometry, which is all the case
asks of the finite-emittance branch.

**The trap that cost the first attempt.** The natural implementation, a `solenoid`+`aperture` deck,
returned **n = N = 40000 for every radius**, including one that should keep ≤16 %. Two documented
facts explain it. (i) `aperture` (like `rmax`, `zminmax`) is an **end-of-step user function**, not
an element: under free stepping a particle that crosses the aperture plane between two accepted
steps is never tested. (ii) The cure is a step bound, and it must be written with an `=`:
`dtmax = 1e-12 ;` works, while the manual's own table (`UserManual-part1` §"dtmax 150") does not
parse — `dtmax 1e-12 ;` and `dtmax(1e-12)` both give `Error: syntax error`. That is an errata row
worth adding to the skill.

With `dtmax = 1e-12 ;` the aperture does act, but it then tests the step end nearest the plane, so
the step length (βc·dtmax ≈ 0.2 mm at 200 keV) must be well below the aperture radius — a reusable
rule of **dtmax ≈ min(gap, radius)/(βc)**, i.e. ~1e-12 s for a 0.2 mm scale. Even then the reading
is a step-end sample, not an exact plane crossing, which is why the ray count is the better tool.
A third trap surfaced while building the source: `setrxydist("u",0,d)` is a **ring** at radius d/2,
not a disk; filled sources come from `setxdist/setydist("u",center,width)`, which is uniform on
[center−width/2, center+width/2].

### 4d. Costs and element facts established along the way

* **`aberrations(N)` is the expensive part of a deck, not the elements.** Same deck, 200
  particles, one screen: no fit 0.19 s, order 3 **1.8 s**, order 4 **5.6 s**, order 5 **26 s**;
  with 5 screens order 5 costs 52 s. Cost tracks the coefficient count (33/87/201). A 5th-order
  fit is the wrong thing to put in a scan loop — use the lowest order that contains the
  coefficient you need (A3 at order 3, A2 at 2, C3 at 3). My first octupole decks looked
  "hung" at >45 s only because of this.
* **A multipole element is cheap**: `tout`-only decks with one bmultipole take 0.11 s, with
  +solenoid 0.13 s, with a second bmultipole 0.14 s; `quadrupole(...,G=0)` is 0.15 s vs 0.13 s
  with no element. Nothing in the multipole family is intrinsically slow.
* **An octupole needs O~10⁶ T/m³ before a 1 mm beam notices.** B=O·r³ with O in T/m³ is
  ~10⁻⁷ T at r=1 mm for O=800 (a 10⁻⁹ rad kick): the O=0…800 scan gave *bit-identical*
  screens (rms 2.276e-05 both) and A3≡0 — physics, not a bug, but the strength must be chosen
  from the desired kick.
* `bmultipole` **rejects a zero fringe coefficient**: `Error: Bmultipole: b1 must be positive`
  (exit code 1) when an amplitude is nonzero and its `b1` is 0; with all four amplitudes zero
  the b1=0 slots are tolerated. `reference/elements.md`'s "b1 must be nonzero" is thus an
  *error*, not a silent dead element — good, but worth printing in the deck templates.
* a coefficient read at a *defocused* screen is meaningless (`C3` = −1.5×10⁴ and +2.2×10⁴ m at
  two planes 1 mm apart) — the same trap as §2a.
* chromatic orders are named `C1_1`, `C1_2`, **not** `C1_c`; their normalisation is ~2×10³
  off the metre-scale defocus (`dC1/dδ=−1.35×10⁻⁴` vs `dz_f/dδ=−9.0×10⁻³ m`) — use rays for `Cc`.
* `sextupole` uses `B = G·(2xy, x²−y², 0)` — **2× the usual convention** ([G1] §4.6.15): divide `A2` by 2 for T6.

## 5. Traps for the next modeller

1. `C1=0` is **not** the focus in a solenoid — use `sqrt(C1²+(2 rot1100)²)` or the rms spot.
2. `C3`/`C5` are strongly z-dependent off-focus (C3 moved 0.9→+7.2 m over 0.08 m in the R=50 mm
   case, changing sign); always quote the plane. The `solenoid` field is analytic everywhere, so
   `f` must come from `1/f = 1/u + 1/v` with the *measured* focus, never a thin-lens formula.
3. The `aberrations` fit has no absolute scale you can trust for a point source; calibrate
   against a single-ray `tout` trace (`05_ray_focus.in`) before quoting metres.
4. **Never quote an absolute coefficient from a drift-only (virtual-image) cell** — §4a. A drift
   reports `C3=z/4`, `A3=z/12` with no multipoles, and the values move 2× with the sampled
   angular range at R²=1.0. Scaling *ratios* at fixed geometry are still valid there.
5. The aberration table goes to **stderr**, nothing to stdout; a 5th-order fit costs 26 s per screen at 200 particles (order 3: 1.8 s, §4).
6. `aperture`, `rmax`, `zminmax` are **end-of-step tests, not elements** — under free stepping they
   silently pass everything (§4c). The step bound must be written `dtmax = value ;` (the manual's
   `dtmax 150` row is an errata), and then `dtmax ≈ min(gap, radius)/(βc)`. For a transmission
   measurement, count rays on a screen instead.

**Figures.** `figures/fig1_focus_C3_alpha5.png` (f–I law; C3∝f under scaling; the α⁵ term and why its crossover is not observable),
`figures/fig2_probe_and_signflip.png` (probe vs α with α_opt; sign flip of the fit),
`figures/fig3_hexapole_laws.png` (T6: |C3| vs G and A2 vs G on log–log axes with the fitted
exponents; the antisymmetric cell's C3 goes negative while a single hexapole's A2 stays linear),
`figures/fig4_current_scaling.png` (T9: transmitted fraction vs cone angle and vs source size,
against the exact geometric acceptance, exponents −1.997/−1.996).
**Decks.** `decks/01_focus.in`, `02_alpha.in`, `03_chromatic.in`, `04_octupole.in`,
`05_ray_focus.in`, `06_hexapole.in`, `07_octupole_astig.in`, `08_current.in`, driver `decks/run.sh`.

**Reproduction.** A clean copy of the case run end-to-end (`./run.sh`, no edits, `PYTHON` pointing at an
easygdf-enabled interpreter) finished with **exit code 0 in 414.2 s** and wrote all 30 gdf
outputs; the T6 numbers came back within 0.2 % of the table above (e.g. G=300: C3=−2.671 vs
−2.668 m, A2=−0.3012 vs −0.3005 m) and stage 8 printed the T9 acceptance table with the same
counts as measured here (8124/2032/510 of 40000). Stage 7 prints `adjusted R^2 is too low`
warnings — that *is* the T8 negative result, not a broken run.

**Environment.** All numbers were produced with the repository's gpt build under WSL from a
working directory inside the workspace (`/tmp` makes the Windows binary fail), every call wrapped
in `timeout`, and `zminmax("wcs","I",-0.001,0.5)` in every deck — without that bound a particle
reflected at the solenoid fringe makes gpt run to t≈1e7 s and leave a 0-byte output.
