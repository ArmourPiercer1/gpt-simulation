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
| T6 | hexapole: C3<0, |C3|∝G², A2∝G | not reached (see §4) | not measured |
| T7 | octupole, round beam: A3∝O·L, C3≈0 | A3 **is** measurable at O=2×10⁵…10⁶ T/m³ (|A3|=1.56/3.32/5.84×10⁴ m at the 0.3083 m plane, nps=4000, `aberrations(3)`) but grows as **O^0.82**, not O; the fit's R² falls 0.9996→0.9925 over that range and the printed `C3` collapses to 0.00, so the third-order model is already saturated | **PARTIAL** — A3 exists, linearity fails |
| T8 | octupole, astigmatic: C3 appears, 45° flips sign | ditto | not measured |
| T9 | I_p∝α²d² | not reached | not measured |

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

## 4. Not reached, and why

T6, T8, T9 and stages 5–6 (hexapole cell, full column) were **not run**. What was established:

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
4. The `aberrations` fit has no absolute scale you can trust for a point source; calibrate
   against a single-ray `tout` trace (`05_ray_focus.in`) before quoting metres.
5. The aberration table goes to **stderr**, nothing to stdout; a 5th-order fit costs 26 s per screen at 200 particles (order 3: 1.8 s, §4).

**Figures.** `figures/fig1_focus_C3_alpha5.png` (f–I law; C3∝f under scaling; the α⁵ term and why its crossover is not observable),
`figures/fig2_probe_and_signflip.png` (probe vs α with α_opt; sign flip of the fit).
**Decks.** `decks/01_focus.in`, `02_alpha.in`, `03_chromatic.in`, `04_octupole.in`,
`05_ray_focus.in`, driver `decks/run.sh`.
