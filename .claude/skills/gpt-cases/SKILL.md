---
name: gpt-cases
description: Worked, literature-anchored GPT simulation cases — aberration-corrected STEM probe, FEL chicane microbunching, high-current space charge, a gridded triode gun, non-symplectic elements (grids, slits, foils) and CSR in a dipole. Use when starting a GPT simulation that resembles one of these regimes, when calibrating a solver or element against a published number, or when you need a runnable deck that already exercises a difficult element family.
---

# GPT case library

Six cases, each anchored on a real machine or a published measurement, each shipped with a
runnable deck and the measured numbers a correct simulation must reproduce. They exist because a
runnable deck is a better teacher than a manual page, and because most GPT mistakes are silent.

| case | what it teaches | element families | verified headline |
|---|---|---|---|
| [`stem-probe`](cases/stem-probe/CASE.md) | probe size vs aberration coefficients; fitting C3/C5 from tracked rays; a two-hexapole corrector | round lenses, multipoles, `aberrations` | C3 = 1.06e4 with Scherzer sign; two hexapoles give **\|C3\| ∝ G^2.02** (corrector must be illuminated); A2 must be calibrated on a **single** hexapole; astigmatism makes C3 degenerate (negative result); transmission ∝ α⁻²d⁻² to 0.2 % |
| [`fel-microbunching`](cases/fel-microbunching/CASE.md) | R56 of a chicane; microbunching gain from LSC + CSR | chicanes, space charge, `csr1d`, FFT of density | R56 = **+20.355 mm** (+0.3 % vs an exact trace); LSC **\|Z\| = 94 ± 2 Ω/m** (needs ≈10 cells/λ, nbz ≥ 200); gain G = **1.176** (band 1.18–1.37) is **phase**-limited, not impedance-limited; T566 = −30.3 mm, not an achromatic control |
| [`space-charge-hc`](cases/space-charge-hc/CASE.md) | how wrong the space-charge solver is, as a function of its knobs; a matched lattice | `spacecharge*`, image charges, mesh convergence | 32 lines/5σ → **−0.05 %**, default mesh **+1.78 %**, order p = 1.9; solver fails **silently**; matched FODO tracks its envelope to 5.2 %/2.0 % (ε +4.9 %/+2.5 %), 1.5× mismatch → +26.8 % |
| [`grid-triode`](cases/grid-triode/CASE.md) | a real 3-D gridded gun: Child–Langmuir, grid transparency, interception | BEM, curved-cathode emission, mesh box | BEM leaves **2 triangles per flat face** → ∫E·dz 3.5 kV vs 5.07 kV; CL profile meets 10 % only for z ≥ 40 µm (near-cathode +76 %), ∫E·dz **−69.79 V vs −70 V**; the mesh box, not the solver, was the bug |
| [`non-symplectic`](cases/non-symplectic/CASE.md) | apertures/scatterers break Liouville; emittance bookkeeping | `multislit`, `aperture`, `scatter*` | `aperture` is an **end-of-step test**: 20001/20001 survive a cut that should keep 1182; scatter bitmap reproduces Highland to 0.07 % |
| [`csr-dipole`](cases/csr-dipole/CASE.md) | steady-state CSR energy loss, its scaling, and shielding | `csr1d`, bends, chamber geometry | 0.574 MeV vs 0.58 predicted; `dG` is **Δγ**; chamber height changes nothing (**bit-identical**); exponents −0.54 / −1.21 |

Each case ships `CASE.md` (the anchor, targets, staged plan, capability limits), `REPORT.md` (measured
numbers, tolerances, honest gaps), `SKILL-FEEDBACK.md` (what the skills got wrong), runnable `decks/`
+ `run.sh`, analysis scripts and PNG figures.

## How to use a case

1. Read `cases/<slug>/CASE.md` — the anchor, the physics targets (numbers + tolerances), and the
   staged plan. §5 tells you what GPT cannot do here, so you do not chase it.
2. Copy `cases/<slug>/decks/` into your working directory and run the **first** deck unchanged.
   It is the reduced milestone: if its number does not come out, nothing later is trustworthy.
3. Compare against `cases/<slug>/REPORT.md` — what was measured, on which build, and with what
   caveat. Treat its tolerances as the honest resolution of the model, not as physics.
4. Only then scale up. Reuse the case's analysis scripts rather than rewriting the estimator;
   the definitions of emittance, slice energy spread and gain are where these cases usually go
   wrong.

## What a case is not

Cases are calibration and pedagogy, not a warranty. A case's numbers were produced on a specific
GPT build; if your build differs (element behaviour, physics flags), re-run the reduced deck and
report the difference instead of assuming it. Where a case's physics needed a modelling choice
(grid transparency, chamber height, aperture model), the choice and its cost are stated in the
case's `REPORT.md` — inherit the choice only if you inherit the assumption.
