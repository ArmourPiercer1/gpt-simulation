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
