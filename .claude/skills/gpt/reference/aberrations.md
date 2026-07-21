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

Literature names with prefactors; append `r`/`i` for real/imaginary, `_c` for the c-th chromatic order, prepend `M` for the **unscaled** value (use unscaled in non-focal/intermediate planes). Each coefficient also gets `name_err`, `name_p`, `name_blur`.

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
