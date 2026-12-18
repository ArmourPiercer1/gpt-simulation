# Skill feedback from building `cases/stem-probe`

Ranked by how much time it cost. Each item is a concrete doc/skill change.

## 1. `aberrations` needs a "read it at the right plane" recipe (biggest cost)
Every doc says "C1 is the defocus". In a **solenoid** it is not: the linear map is
`x = C1 x′ − 2 rot1100 y′`, so `C1=0` leaves you up to `2·rot1100` defocused, and
`C3(z)` changes by O(10 %) per mm and *changes sign* off-focus. Half of this case's
debugging came from that. Suggest adding to `reference/aberrations.md`:

> **Defocus metric.** The true focus minimises `q = sqrt(C1² + (2·rot1100)²)` (or the rms
> spot). `C1` alone is only the focus when the lens does not rotate the beam. Aberration
> coefficients are meaningful at `q_min` only; quote the plane with every number.

## 2. Absolute normalisation of the fitted coefficients is undefined for a point source
With `Rx0=Ry0=0` GPT prints *"No spread in transverse position. Distortion and OffAxis
orders set to zero"* and **omits `acMagnification`/`Magr`** (keeps `Magr=1`). The fitted
`C3` is then off by a fixed factor (C3_fit = +4·dz/α² exactly, measured over three geometrically similar
lenses) relative to the ray-traced `dz/α²`. Add one line: *if you need metres, give the
source a finite radius (then `acMagnification` is printed) or calibrate against a single-ray
`tout` trace — the fit alone has no metre scale.* Also worth stating the measured relation:
`r = C3_fit·α³/4` with the sign of the textbook (Scherzer) coefficient reversed.

## 3. Chromatic coefficients are named `C1_1`, `C1_2` — not `C1_c`
`reference/aberrations.md` and `manuals/Aberrations.md` never spell out the output names.
`C1_c` does not exist; the energy orders appear as `C1_1` (order 1), `C1_2` (order 2) and
only when `aberrations(...,"MaxEnergyOrder",N)` is set *and* the beam actually has an
energy spread (`setGdist` with a width; `setGdist(...,"d",G0)` gives none). Their
normalisation is ~2×10³ smaller than the metre-scale defocus, so `Cc` still has to come
from a ray trace (`dz_f/dδ`). This cost ~40 min.

## 4. `aberrations(N)` is the run-time cliff, not the elements
Measured on one deck (200 particles, 1 screen, 200 keV, one `bmultipole` + solenoid):

| deck | time |
|---|---|
| no `aberrations` | 0.19 s |
| `aberrations(3)` | 1.8 s |
| `aberrations(4)` | 5.6 s |
| `aberrations(5)` | **26 s** (52 s with 5 screens) |

Cost tracks the coefficient count (33/87/201), i.e. it grows steeply with order. A 5th-order fit
is right for a paper and wrong for a scan loop: **use the lowest order that contains the
coefficient you want** (A2 at order 2, C3/A3 at 3). I lost the octupole stage of this case to
this — the deck was never hung, just slow, and the timeout hid the difference.
By contrast nothing in the multipole family is slow: `tout`-only decks take 0.11 s with one
`bmultipole`, 0.13 s with `+solenoid`, 0.14 s with a second `bmultipole`, and a
`quadrupole(...,G=0)` is 0.15 s against 0.13 s with no element at all. (If you see a
`reference/elements.md`-style claim that a zero-strength element is expensive, it is wrong.)

Two real element facts worth documenting instead:
* `bmultipole` **errors out** on a zero fringe coefficient — `Error: Bmultipole: b1 must be
  positive` (exit 1) when an amplitude is nonzero and its `b1` is 0; with all amplitudes zero
  the `b1=0` slots are silently tolerated. Good behaviour, but it contradicts the "silent dead
  element" folklore and should be quoted verbatim in the templates.
* the octupole strength scale is easy to underestimate by 3 orders of magnitude: `B = O·r³` with
  `O` in T/m³ gives ~10⁻⁷ T at r=1 mm for `O=800`, so a scan over `O=0…800` returns
  *bit-identical* screens (verified) and `A3≡0`. Choose `O` from the kick you want
  (`Δθ ≈ O r³L/(Bρ)`); measurable A3 needs `O ≳ 3×10⁵ T/m³` for a 1 mm beam.

## 5. Small things
* The aberration table goes to **stderr**, gpt writes nothing to stdout — mentioned in
  passing, but worth an explicit "if you see no output, redirect 2>".
* Multiple `screen`s in one deck work fine (one run = a whole z-scan). Nothing says so.
* `sextupole`'s 2× field convention is documented, but the *consequence* is not: divide
  the fitted `A2` by 2 before comparing with a `3ηΨ₃ₛLf₀³` estimate.
* `gdfa` writes a GDF, and `gdf2a` is not installed here, so every table had to go through
  `easygdf`. `reference/analysis-gdfa.md` says this, but the templates still lead with
  `gdfa | gdf2a`; `gpt-analyze/scripts/gpt_read.py` should be the headline.

## 6. The case brief itself (for the case author)
* The §2 anchor `C3/f = O(1)` is **not** what a single current loop gives: measured
  `C3/f = 5.3×10³` (both signs/methods), and it is scale-invariant (exp 1.00). Either say
  "a real objective lens" explicitly or change the target to `C3/f` is a large constant and
  the *exponent* is 1.
* The 4.7 mrad / 70 pm probe needs `C3 = 5 mm`, i.e. ~10⁴ better than a loop; the case
  should state which targets are analytic checks of a formula and which are machine checks.
* Diffraction is not in GPT at all, so any target with `0.61λ/α` must say "add it by hand".

## 7. Measured in the T6/T8/T9 round (append; machine-neutral)

Format: **symptom → measured number → sentence to insert in the skill.**

### 7.1 Aberration-fit cost (put in `gpt-analyze` / `gpt-run` timing tables)
* symptom: a 4000-particle deck with `aberrations(5)` and 5 screens looks hung at >50 s.
  measured: same deck, 200 particles, one screen: no fit 0.19 s, order 3 **1.8 s**, order 4
  **5.6 s**, order 5 **26 s**; 5 screens → 52 s. → *"Choose the lowest order that contains the
  coefficient you need: A2 order 2, C3/A3 order 3. A 5th-order fit is a paper tool, never a scan
  loop."*
* symptom: you expect a multipole to be the expensive element. measured: `tout`-only decks 0.11 s
  (one `bmultipole`), 0.13 s (+`solenoid`), 0.14 s (two `bmultipole`s). → *"Cost is in
  `aberrations`, not in the elements; multipoles are free."*

### 7.2 Building a corrector cell (put in `gpt-input` / `gpt-cases`)
* symptom: a two-hexapole cell gives `C3=0` no matter how strong `G` is. measured: a 4f
  collimation telescope put a waist *inside* the pair, the beam was <100 µm at both hexapoles and
  the fitted C3 stayed 0.00 up to G=1000. → *"The corrector must be illuminated: check the beam
  radius at the hexapoles, not just the strength."*
* symptom: the two-sextupole cell's `A2` is noisy and non-linear while `C3` is clean. measured:
  antisymmetric pair: |C3| ∝ G^2.02, but the pair's A2 fits G^1.08 with ±20 % point-to-point
  scatter; a *single* sextupole gives A2 ∝ G^0.98 to 1 %. → *"A2 is the difference of two large
  kicks — calibrate the A∝G law on one hexapole, then verify only the C3∝G² law on the pair."*
* measured (reusable convention): `sextupole` kicks with `B = G·(2xy, x²−y², 0)`, 2× the usual
  convention; divide the fitted A2 by 2 before comparing with `3ηΨ₃ₛLf₀³`. `k = L/Bρ = 6.06`
  per T/m² for L=10 mm at 200 kV.

### 7.3 `aberrations` on a drift (the sharpest trap of this round; `gpt-analyze`)
* symptom: `R²=1.0000`, errors ~1e-8, but the coefficients do not mean anything.
  measured: a **drift-only** (no lens, virtual image) deck with *no multipoles at all* reports
  `C3 = z/4` and `A3 = z/12`; the same point-source cell read through a narrow vs a wide angular
  annulus differs **2×** in A2 at G=100 while R² stays 1.0. → *"Never quote an absolute aberration
  coefficient from a virtual-image (drift-only) cell. A pure drift already fabricates C3=z/4 and
  A3=z/12. Ratios at fixed geometry are still valid; metres are not."*

### 7.4 `aberrations` with astigmatism (put in `gpt-analyze`)
* symptom: an octupole in a quadrupole-induced astigmatic beam does not change the fitted `C3`.
  measured: with Go=2 or 4 (roll 0 or 45°), the order-3 fit **drops C3 as insignificant** at every
  plane with R²>0.99, `Astigr` jumps to ≈±1×10⁵ m and alternates sign across focus, R² falls
  0.9994→0.994; the surviving A3 *does* change with roll (−12844 vs −6517 m). → *"Once a line
  focus is present the order-3 basis (C3, A3, Astig, coma) is degenerate: the octupole/astigmatism
  coupling lands in `Astigr`, not `C3`. Measure the azimuthal dependence of the spot directly."*

### 7.5 Current / transmission measurements (`gpt-input`, `gpt-troubleshoot`)
* symptom: `aperture("wcs","z",z,R)` removes nothing — 40000/40000 particles pass a radius that
  should keep ≤16 %. measured: `aperture` (and `rmax`, `zminmax`) are **end-of-step user
  functions**, not elements; with free steps a particle that crosses the plane between two
  accepted steps is never tested. → *"An aperture needs a step bound (`dtmax`); `gpt -v` reporting
  '0 local, 0 global elements' is the giveaway that it is not an element."*
* symptom: the documented step bound does not parse. measured: the bound is a **statement with
  `=`**: `dtmax = 1e-12 ;` runs (rc 0, valid gdf); `dtmax 1e-12 ;` and `dtmax(1e-12)` both give
  `gpt: file.in(40): Error: syntax error`, although `UserManual-part1` prints `dtmax 150` in its
  parameter table. → *"Write `dtmax = value ;` — the manual's `dtmax 150` row is an errata."*
* measured rule once `dtmax` is correct: the aperture is tested at the step end nearest the plane,
  so the step length βc·dtmax must be well below the aperture radius;
  `dtmax ≈ min(gap, radius)/(βc)` — ~1e-12 s for a 0.2 mm radius at 200 keV.
* measured distribution trap: `setrxydist("u",0,d)` produces a **ring at radius d/2** (all 40000
  particles at exactly r=d/2, std 0), not a disk; `setxdist/setydist("u",center,width)` is uniform
  on [c−w/2, c+w/2] (a filled square). → *"For a filled source use the x/y form; the r-form is a
  ring."*
* measured, aperture-free alternative (the recommended one): count the particles inside a radius
  on the screen. Verified: n/N = 0.20310/0.05080/0.01275 for cone half-angle 1/2/4 mrad and
  0.28273/0.07093/0.01777 for source side 0.5/1/2 mm, each within 0.5 % of πRp²/(4α²z²) and
  πRp²/d² → exponents −1.997 and −1.996. → *"Measure acceptance by counting rays; it is exact and
  needs no end-of-step hook."*
