# GPT reference — aberration analysis (v1 module)

> Distilled from the `Aberrations` manual §2. Decomposes a transport system's screen image into named aberration coefficients (defocus, spherical, coma, astigmatism, distortion, chromatic…). Diagnostic-only — it does not perturb tracking.

## Element

```
aberrations(order, ["name",value], …) ;
```

- **`order`** = maximum fit order [0…7].
- Writes coefficients to **all `tout` and `screen` output** in the GDF file. So: place a **`screen`** near the observation/detector plane, then read the coefficients back per screen.
- **Fitting caveat:** small higher-order terms leak into lower-order ones. Best practice: **fit two orders above what you care about** (e.g. want C3 → `order=5`) and confirm the extra orders are filtered or negligible. Aim for `acAdjustedR2` ≥ 0.99. If not, shrink the initial spot size / opening angle.
- Start particles with **source-typical** angular, positional, and energy spreads (a point-source angular fan for on-axis aberrations).

## Reading the fit correctly (measured on this build)

- **Coefficients are only meaningful at the true focus, and in a solenoid the focus is not `C1 = 0`.** The linear map is `x = C1·x′ − 2·rot1100·y′`, so `C1 = 0` can still leave `2·rot1100` of defocus; `C3` changes O(10 %) per mm and can change sign off-focus. Minimise **`q = √(C1² + (2·rot1100)²)`** (or the rms spot) over a small z-scan — one run with several `screen`s does the whole scan — then refit. Quote the plane with every coefficient.
- **A point source leaves the fit without a metre scale.** With `Rx0 = Ry0 = 0` GPT prints `No spread in transverse position. Distortion and OffAxis orders set to zero` and omits `acMagnification`/`Magr`. Give the source a finite radius when absolute units matter, or calibrate against a single-ray `tout` trace (`dz/α²` for `C3`, `dz_f/dδ` for `Cc`).
- **The printed `C3` equals `4·dz/α²` with the textbook Scherzer sign reversed** (measured ratio +4.03/+4.01/+4.02 over three geometrically similar lenses), so `r = C3_fit·α³/4`. A sign flip in the printed column is not by itself a physics sign flip — cross-check with rays.
- The chromatic orders are normalised ~2×10³ away from the metre-scale defocus: **take `Cc` from a ray trace** (`dz_f/dδ` per unit fractional energy deviation), not from the table.
- **The fit, not the tracking, is the expensive part.** 200 particles, one screen: no fit 0.19 s, order 3 **1.8 s**, order 4 **5.6 s**, order 5 **26 s**, order 5 with five screens **52 s** — the cost tracks the coefficient count (33/87/201). Fit the lowest order that answers the question and expect minutes at order 5; a timeout here is a slow run, not a hang.
- The table goes to **stderr** (`gpt … 2>fit.txt`); `gpt` writes nothing to stdout. A fit with too few particles silently drops terms — 201 coefficients need ≥1000 particles.
- `sextupole`'s field is 2× the analytic convention: halve a fitted `A2` before comparing with a `3ηΨ₃ₛLf₀³` estimate.
- **Never quote absolute coefficients from a virtual-image (drift-only) cell.** A pure drift with no multipole at all reports `C3 = z/4` and `A3 = z/12`, with R² = 1.0000 and ~1e-8 errors; the same point-source cell read through a narrow vs a wide angular annulus differs 2× in `A2` at fixed hexapole strength. Ratios at fixed geometry survive; metres do not.
- **A corrector must be illuminated.** A two-hexapole cell whose 4f telescope puts a waist *inside* the pair (beam < 100 µm at both hexapoles) fits `C3 = 0.00` up to G = 1000 — a null result, not a broken law. Check the beam radius at each multipole.
- **Multipole scaling laws (measured, antisymmetric pair of 10 mm sextupoles):** `|C3| ∝ G^2.02` (target ±15 %), while the pair's `A2` fits `G^1.08` with ±20 % scatter — `A2` is the difference of two large kicks. Calibrate `A2 ∝ G` on a **single** hexapole (0.98 to 1 %), then verify only `C3 ∝ G²` on the pair.
- **Astigmatism makes the order-3 basis degenerate.** With a line focus present, an octupole's effect does not land in `C3`: the fit *drops* C3 as insignificant at every plane (R² > 0.99), `Astigr` jumps to ≈±1e5 m and alternates sign across focus, R² falls 0.9994 → 0.994, while the surviving `A3` does react to the octupole roll. Measure the azimuthal dependence of the spot instead of trusting a C3 column.
- **An octupole has no standalone element**: use `bmultipole` with only `O` set. `O` in T/m³; a measurable `A3` needs `O ≳ 3e5`; `bmultipole` errors `b1 must be positive` if the amplitude is non-zero and `b1 = 0`. Multipoles themselves are cheap (0.11–0.14 s per `tout`-only deck) — the fit is what costs.

## Key named options

| Option | Default | Meaning |
|---|---|---|
| `"MaxOnAxisOrder"` / `"MaxDistortionOrder"` / `"MaxOffAxisOrder"` / `"MaxRotationOrder"` | `order` | cap each aberration class |
| `"MaxEnergyOrder"` | `order` | cap chromatic (energy) order; needs energy spread in the beam |
| `"CylSymmetric"` | — | keep only cyl-symmetric aberrations (use with care — kills real skew terms) |
| `"AutoRotationXY"` / `"RotationXY",phi` | 0 | align coefficients with the beam's magnetic rotation |
| `"AutoCenterXY"` / `"AutoCenterVW"` | — | expand around beam centroid / mean angle (off-axis beams) |
| `"Efield"` / `"Bfield"` | — | decompose fields into multipoles instead of the beam image |
| `"MaxP",p` | 0.05 | drop coefficients with p-value > p (probability it's zero) |
| `"MinR2",r` | 0.95 | no output if adjusted R² < r (raise toward 0.99) |
| `"Verbose"` | — | print the coefficient table to the terminal |

## Output naming (written to GDF)

Literature names with prefactors; append `r`/`i` for real/imaginary, prepend `M` for the **unscaled** value (use unscaled in non-focal/intermediate planes). **Chromatic orders are `C1_1`, `C1_2`, …** — `C1_c` does not exist. Each coefficient also gets `name_err`, `name_p`, `name_blur`.

| jklm | name | meaning |
|---|---|---|
| 1100 | `C1` | defocus |
| 2200 | `C3` | 3rd-order **spherical** |
| 3300 | `C5` | 5th-order spherical |
| 1210 | `Comar/Comai` | coma |
| 0220 | `Astigr/Astigi` | astigmatism |
| 1111 | `Curv` | field curvature |
| 0121 | `Distr/Disti` | distortion |
| 0110 | `Magr/Magi` | magnification (`Magr`≡1 by construction) |
| 0200,0300,… | `A1,A2,…` | n-fold axial astigmatism |
| 1300,1500 | `S3,R5` | star / rosette |

Fit-quality scalars: `acMagnification`, `acRotation` [rad], `acAdjustedR2`, `acCN` (condition number). Actual centroid position: `Mox`, `Moy` [m].

**Units:** lengths in meters; to convert a coefficient to mm multiply by `1000^(1-(l+m))`.

_Worked example (Einzel-lens array) in [`manuals/Aberrations.md`](manuals/Aberrations.md) §3._
