> Measured on GPT 3.22 "Oct 14 2024"; decks under `work/num/integrator/` (`decks/acc_law.in` reproduces the accuracy law).


`accuracy(n)` sets a per-step tolerance pair, and the end-point error follows it. Uniform B,
10 MeV electron, rho = 1 m, 1.2 periods: |dr|/rho = 1.96e-05 at accuracy(3) = accuracy(4)
(27 steps), 1.33e-07 at 6 (39), 1.04e-09 at 10 (192), 3.58e-11 at 12 (468) — 17× cost for
8 digits, i.e. digits ≈ n + 0.5.

- One argument sets **GBacc only**; xacc stays 6 and can bind. accuracy(3) and accuracy(4)
  are bit-identical (27 steps), and in a pure accelerating field accuracy(n) alone is flat
  at 15 steps, |dr| = 1.96e−07, for every n. Use `accuracy(n,n)` when position matters:
  1.4e-04 at n=3 to 1.8e-11 at n=10 on the same parabola. `accuracy(3,3)` (19 steps,
  6.9e-04) is worse than `accuracy(3)`.
- Cost: numderivs = 6 × accepted steps, wall time proportional (192 steps = 1152
  derivatives = 0.07 s).
- `dtmax` only caps, it never grows the step: natural step 0.043 T here, so 1.0T/0.3T/0.1T
  all give 83 steps, 0.01T gives 309, 0.001T gives 3008. `dtmaxt(t1,t2,dtmax)` caps only
  steps that start inside the window (419 of 500 at 1e-11 inside 0.4T–0.6T; the step
  spanning the edge stays at the old size).
- **dtmax is the only defence against a step jumping a thin element.** 1 T, 10 mm slab at
  z = 1 m: default accuracy, 13 steps (max dt 2.44e-08 s = 7.3 m of flight), x = 0.000000 m,
  **rc = 0, empty stderr**; dtmax = 1e-12, 8306 steps, x = 0.3818 m. Accuracy cannot see a
  field that was skipped.
- Hard-edge quadrupole (b1 omitted): 26 failed steps of 48 attempted at Go = 0.5 T/m, acc 4,
  vs 8 with b1 = 157, and 6.8e-03 relative error vs 1.8e-03. A sectormagnet with b1 = b2 = 0
  prints `gpt: Percentage of failed timesteps: 47.8%` — grep that line; >20 % means a
  discontinuity is fighting the step control (1.6–2.2× cost in numderivs).
- Energy, pure B, 20 periods: dG/G = 4.7e-12 at dtmax = 0.002T and *every* accuracy (dtmax
  binds), but 2.1e-05 at 0.2T. dtmax <= T/1000 for 1e-11.
- RF: there is no phase-error term. A 10 GHz cavity crossed in 1.3 RF periods gives a
  bucket-gain error of -2.4e-02 at accuracy 3, -4.8e-04 at 4, +2.0e-06 at 5 (21/28/36 steps).
  Use dtmax <= T_RF/20 or accuracy >= 5, and validate the gain against a converged run, not
  the trajectory.
- Output is float64: 1000 particles at x = 1 + i*1e-8 stay 1000 distinct values, and
  `gdfa ... avgx` returns 1.000004995 = the float64 mean. The single-precision trap is the
  `gdf2a` ASCII text (`-w 16` for double), not the solver.
- `tout` forces one step per output (110 steps / 660 derivatives for 100 outputs); `snapshot`
  interpolates (27 / 162). Use `snapshot` for dense output, `tout` only to hit a
  discontinuity exactly.
