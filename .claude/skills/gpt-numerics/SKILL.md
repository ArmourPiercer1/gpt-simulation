---
name: gpt-numerics
description: The measured numerical character of GPT — sampler (Hammersley vs pseudo-random, seeds, ensembles), the embedded RK5(4) accuracy/dtmax laws and their silent failure modes, field-map interpolation order and out-of-range behaviour, space-charge mesh/box/image-charge convergence, boundary-crossing and output precision. Use when a GPT result must be trusted to a stated tolerance, when two runs disagree, when a solver knob (accuracy, dtmax, MeshNbunch, MeshBoxSize, map resolution) has to be chosen, or when an effect could be a numerical artefact rather than physics.
---

# GPT numerics: what the code actually computes

Every number here was measured on this installation (GPT 3.22, "Oct 14 2024"); the run that
produced it is named in the reference sheet. The point of the sheet is that **most GPT
mistakes are silent**: the run exits 0 and the number is wrong.

## The seven facts that change a result

1. **The default sampler is not random.** Distributions are Hammersley point sets: no shot
   noise, all coordinates correlated. Emittance error is −3.7 % at N = 100 and −0.3 % at
   N = 1000, but a cold bunch tracked with `spacecharge3D` grows **60 % less** emittance than
   the physics allows, and an FFT has no white-noise floor (0.012 of the Poisson level at
   N = 10⁴). Use `~` when N_macro ≈ N_real, and `randomize(seed)` *before* the `~` setters —
   it is the only seed control, and it silently does nothing to later `set*dist` calls, to
   Hammersley, and to any setter written before it.
2. **`accuracy(n)` is not symmetric.** One argument sets GBacc only; xacc stays at 6 and
   binds, so `accuracy(3)` ≡ `accuracy(4)` (bit-identical), and in a pure accelerating field
   the argument does nothing at all. The end-point error law is `|dr|/ρ ≈ 10^−(n+0.5)` at
   ×1.7 cost per digit; use `accuracy(n,n)` when the *position* matters.
3. **`dtmax` is the only defence against a step jumping a thin element.** A 1 T, 10 mm slab
   at z = 1 m: default accuracy takes 13 steps (max dt = 7.3 m of flight), reports rc = 0,
   empty stderr, x = 0.000000 m — the right answer with `dtmax = 1e-12` is 0.3818 m.
   Write it as a **statement with `=`** (`dtmax = 1e-12 ;`); the manual's table shorthand
   `dtmax 150` does not parse. `dtmax` is otherwise a pure cost knob: 1/5/20 σ_z/c gave a
   bit-identical answer in 619/132/51 s.
4. **A discontinuity shows up as a warning, not an error.** Hard-edge elements print
   `gpt: Percentage of failed timesteps: 47.8%` and cost 1.6–2.2× the derivatives. Grep that
   line in every run script; >20 % means the step control is fighting the field.
5. **Maps interpolate trilinearly and return exactly 0 outside the grid, silently.** Error is
   `(Δ/σ)²/8` in the curvature scale σ — a *linear* field is reproduced exactly at any
   spacing, so mesh the fringe, not the body. One coordinate outside the support zeroes the
   whole vector and the particle flies straight through the "magnet".
6. **The space-charge mesh is a grounded box that follows the beam.** ≥16 lines per beam
   radius gives ~10 % field error, ≥32 gives ~5 %; the default box (5σ) is already a −0.4 %
   image effect and 1σ is −50 %. Offsetting the beam in the box changes nothing, so an
   off-centre beam in a fixed pipe **cannot** be modelled — box size is the only knob.
7. **Output is float64; the trap is elsewhere.** `tout`/`snapshot`/`gdfa` are double
   precision; only `gdf2a` text is single unless you pass `-w 16`. Percent-level differences
   are real; the 1e-10 differences are noise in your estimator, not in the file.

## Choosing the knobs

| you need | do |
|---|---|
| a stated position/phase tolerance | `accuracy(n,n)` with n = digits + 4, then confirm by halving `dtmax` and seeing no change |
| to trust an energy gain | `dtmax ≤ T_RF/20` or `accuracy ≥ 5`, and compare against a converged run — there is no phase-error term |
| a thin field, a foil, a screen | bound the step (`dtmax`) across it; `tout` forces a step at the discontinuity, `snapshot` interpolates |
| a map | spacing ≤ σ/20, self-test one point inside and one outside the support |
| space charge | ≥16 (better 32) lines per beam radius, box ≥ 5σ, and say which of the two you are not converged in |
| shot noise / halo | `~` with `randomize`, and an ensemble (8 runs, merge in Python: `mr` fails from a WSL UNC cwd) |

## References

- [`references/randomness.md`](references/randomness.md) — sampler, seeds, tails, ensembles (`setreduce` is a trap).
- [`references/integrator.md`](references/integrator.md) — accuracy law, dtmax semantics, failure modes, RF/energy rules.
- [`references/discretisation.md`](references/discretisation.md) — map interpolation and extents, mesh/box/image charges, fringe calibration, element overlap.

_Related: [`gpt`](../gpt/SKILL.md) for the pipeline, [`gpt-run`](../gpt-run/SKILL.md) for run mechanics,
[`gpt-csr`](../gpt-csr/SKILL.md) and [`gpt-bem`](../gpt-bem/SKILL.md) for the specialist solvers._
