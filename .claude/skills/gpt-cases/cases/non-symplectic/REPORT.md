# non-symplectic — measured, not assumed

Reproduce with `./run.sh` (decks in `decks/`, figures in `figures/`, numbers in `out/results.json`).
Beam unless stated: round Gaussian, σx = σy = 100 µm, εn = 1 µm·mrad/plane, waist at z = 0, 100 MeV,
γ = 196.695 (`G0 = 1+abs(qe)*K0/(me*c^2)`). εn below is gdfa's `nemixrms` recomputed over the survivors.

## 1. Thin cuts: transmission and emittance of the truncated distribution

`01-aperture.in` (round, R = aσ) and `02-slit.in` (`multislit`, full width 2aσ, L = 1 µm), N = 20001,
εn0 measured 0.9997 µm·mrad.

| a | T meas | T analytic | εx/ε0 meas | analytic |
|---|---|---|---|---|
| 0.5 round | 0.11774 | 0.11750 | 0.2469 | 0.247 |
| 1.0 round | 0.39278 | 0.39347 | 0.4793 | 0.4788 |
| 2.0 round | 0.86441 | 0.86466 | 0.8295 | 0.8289 |
| 0.5 slit | 0.38248 | 0.38292 | 0.2833 | 0.2840 |
| 1.0 slit | 0.68202 | 0.68269 | 0.5389 | 0.5396 |

Worst deviation 0.2 % on both columns (targets 2 %); 4-D at a = 1: 0.2290 vs 0.2293. `multislit`'s a, b, L
are **full** widths — a half-width reading doubles both T and the emittance factor. A 1000× thicker mask is
bit-identical (0.68202 / 0.53888): walls absorb, they do not scatter, and a 200 µm / 1 mm channel only
collimates |x'| > a/2L = 100 mrad, so at this beam's 0.05 mrad (and at 1 mrad) a 1 mm W slit-scan mask *is* a
knife edge. Every order shrinks — εrms/ε90/ε100 = 0.479/0.442/0.366 at a = 1 — but ε6D falls only by
εxεy = 0.229 while T = 0.393, so the 6-D density **rises** 1.72×: a scraped beam is not a cooled beam.

**`aperture` needs `dtmax`; `multislit` must not have one.** `aperture` is an end-of-step user function
(`odeaddendfunction`), not an element: with a 10 mm gap to the screen and free steps it saved 20001/20001
particles it was meant to kill. `dtmax = 1e-11` (3 mm) gives the correct 1182/3001. `multislit` is a real
element with a hard z-extent → L = 1e-6 gives bit-identical T with dtmax 1e-9 vs 1e-13 (0.21 s vs 16 s).
## 2. Foil: multiple Coulomb scattering

No MCS element and no Bethe–Bloch in GPT. The kick is `scatterbitmap` (grey bitmap, rejection-sampled in
units of γβ) on a `scatterplate`, with `xres = γβ·θ0/SIGPIX` carrying the Highland scale, θ0 printed via
`outputvalue`.

| case | deck θ0 | measured σx' | εn_x after | γσxθ0 |
|---|---|---|---|---|
| 10 µm Al, 100 MeV | 0.9388 mrad | 0.9395 (+0.07 %) | 18.50 µm·mrad | 18.5 |
| 10 µm Cu, 100 MeV | 2.5843 mrad | 2.5822 (−0.08 %) | 50.86 | 50.8 |
| 10 µm Al, 200 MeV | 0.4706 mrad | 0.4715 (+0.2 %) | 18.51 | 18.5 |

γθ0 = 0.185 at any E ≫ 511 keV: at 200 MeV the angle halves and εn is unchanged — the normalized kick is the
invariant. Both planes grow (εy 18.57 / 51.03), `nemizrms` does not move (1.7022e-9 → 1.7022e-9). The 1/255
grey truncation costs <1 %. The bitmap is a *pure kick*: no energy loss, no straggling, no loss–angle
correlation.
## 3. Energy loss: both GPT-native answers are wrong

`gminmax` **deletes, it never shifts**: a γ window placed 4.4 keV below the peak leaves 20001 → 0 survivors;
a wide window keeps 20001/20001 with `avgG` unchanged to 12 digits. `erect` (4.4e8 V/m over 10 µm) gives
ΔG = −0.0086376 = **−4.416 keV** vs −4.4 keV Bethe (+0.4 %, the single-step estimate), stdG stays 1.3e-11
(no straggling), no thickness dependence, no correlation with the scattering: a lumped kick, not a material.
On the `scatterplate` plane it makes the integrator crawl (1001 particles, 91 s) — keep the two separate.

## 4. Pepper-pot: can a 150 µm / 20 µm grid be reconstructed?

`08-pepperpot.in`: mask = `aperture` + grey .bmp in the waist plane, 33×33 holes, 150 µm pitch, screen
1.269 m, εn = 4 µm·mrad, σx(mask) = 1 mm → σx' = 20.4 µrad, N = 1.5e6 (1.4 % transmission, 7 s).
The reconstruction uses the pattern only: Gaussian-fit node intensities for ⟨x²⟩, within-beamlet widths for
⟨x'²⟩, hole term r²/4 and the Voronoi truncation (p/2 = 2.89σ) removed, centroid-slope ⟨xx'⟩ term.

| mask | pixel | T meas (analytic 1.396 %) | εn, raw rms | εn, fitted envelope (input 4.000) |
|---|---|---|---|---|
| 20 µm | 2.5 µm | 1.33 % | 3.85 | 4.068 (+1.7 %) |
| 20 µm | 5 µm | 1.41 % | 3.85 | 4.073 (+1.8 %) |
| 20 µm | 10 µm | 2.16 % | 3.89 | 4.127 (+3.2 %) |
| 50 µm | 5 µm | 8.77 % (8.73) | 3.90 | 4.130 (+3.2 %) |

σx' is recovered to +0.4 % (20.43 vs 20.34 µrad). The 20 µm hole adds only 1.9 % in quadrature, so the ±20 %
tolerance is met with ~10× margin at 2.5× the paper's 1.6 µm·mrad floor. **Pixel answer**: εn is converged at
≤5 µm (2.5 vs 5 µm: 0.1 %) and even 10 µm costs 3 % — but transmission is a *direct area* measurement, and
10 µm pixels inflate a 20 µm hole by 54 %. Rule: pixel ≤ d/4.

**The brief's geometry is over-determined.** M = 1 + L2/L1 = 8 needs a point source 181 mm up; at
εn = 4 µm·mrad that source lights σx(mask) ≈ 37 µm ≈ 0.25 pitch, one hole. Forcing σx(mask) = 100 µm gives
M ≈ 7 but σx' = 550 µrad, so beamlets are 700 µm wide at 1.1 mm pitch (1.5σ apart, not 4.6σ). The beamlet
width is σx'L2 = εnL2/(γσx(mask)), so separated beamlets need σx(mask) ≳ 1 mm. The deck puts the waist at the
mask (M = 1) and uses the 13×13 beamlets inside ±1.5 mm; the 181/1269 mm pair then only sets the drift.

## 5. What to copy into a real deck

* **slit-scan**: `multislit`, full widths, no `dtmax`, L irrelevant below ~50 mrad; N = 1 leaves a spurious
  half-slit at |x| = pitch. Report ε90/ε100 with rms — a Gaussian's ε90 is 4.6× its εrms before any cut.
* **pepper-pot**: `aperture` + .bmp (`multislit` is 1-D only), `dtmax = 1e-10`, pixel ≤ d/4,
  σx(mask) ≈ 1 mm, ≥1 m drift, N ≈ 70/(hole fill), fitted envelope + hole/Voronoi deconvolution.
* **foil**: `scatterbitmap` + `scatterplate`, `xres = γβθ0/SIGPIX`, bitmap σ in px = SIGPIX, print θ0/xres;
  energy loss separately, or not at all.

Not settled: `xymax`/`stdxyzmax` (multislit covered the 1-D cut), a custom C scatter function (no compiler for
this Windows gpt build), and space charge inside a 20–50 µm hole — the likely origin of the literature's ~10 % 50 µm bias.
