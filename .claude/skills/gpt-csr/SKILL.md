---
name: gpt-csr
description: Model coherent synchrotron radiation (CSR) in GPT — bunch compressors and chicanes with the csr1d element.
disable-model-invocation: true
---

# gpt-csr — coherent synchrotron radiation

CSR matters for **short/compressed bunches in bends** (chicanes, bunch compressors): the bunch radiates coherently and loses energy tail-to-head, degrading the longitudinal phase space. Model it with the `csr1d` element. Full syntax: [`csr.md`](../gpt/reference/csr.md).

## Steps

1. **Declare `csr1d` once**, anywhere in the deck (before vs after the magnet is bit-identical — put it at the top for readability). Use `csr1d("NoCoulomb")` for high-energy small beams; `csr1d()` for the full model (CSR + 1-D Coulomb, 2.6× cost). **Do not also add a `spacecharge*` element** — the Coulomb near-field is built into `csr1d`. A `MinCurvature` warning is cosmetic with `NoCoulomb`, but set it when you know ρ.
2. **Build a bunched, charged beam.** `setparticles(...,Qtot)` with `Qtot≠0`, a real `setzdist` (bunch length), and Twiss setup. For microbunching studies add `addzoscillation(...)`. Start from [`../gpt/templates/csr_chicane.in`](../gpt/templates/csr_chicane.in).
3. **Bent beamline.** A chicane = four alternating-polarity `rectmagnet` dipoles. Use `setextrapolate` to start outside the first fringe field.
4. **Record energy loss.** Add `writedG()` **before** the output triggers — it writes a per-particle `dG` column to every output. **`dG` is Δγ, not Δγ/γ**: `ΔE[MeV] = ⟨dG⟩·0.510999`. Reading it as relative wastes a factor γ.
5. **Run — always a full run.** CSR is expensive; propose it and wait for the user's go-ahead ([`gpt-run`](../gpt-run/SKILL.md) guardrail). Production uses MPI: `mpirun -np N gpt -j 1 -o out.gdf deck.in`. Settings: `accuracy(6)`, `dtmax` ≈ the arc time / a few hundred (a 2 m bend converged at 25 ps; the manual's `L_b/c` is only an upper bound) — confirm by halving it once. `CSRprecision` is history storage (3→6: +0.02 %); **`Points` 4→16 is the accuracy knob** (2 % on the loss). Don't chase resolution with `MeshNfac`/`MeshNpow` — CSR amplifies noise. **Check the output file size**: a too-fine `dtmax` or `MeshNfac` can run for ten minutes and leave a 0-byte `.gdf` with no error.
6. **Analyze.** Plot `dG` vs longitudinal position and the longitudinal phase space before/after the chicane. Expect a **head gain** and a centre dip, crossing zero near ξ ≈ +1.6 σ_z — *not* a monotone head-to-tail ramp. Derive ξ from `t` at a cold upstream screen mapped through `ID`; with a divergence-free beam, `x·sinθ + z·cosθ` at the downstream screen is the CSR kick itself and will fake a monotone profile. Envelope/emittance via [`gpt-analyze`](../gpt-analyze/SKILL.md).

## Sanity check

A correct CSR run shows **mean `dG < 0`** developing through the bends (net energy loss). A quick low-particle local run confirms the physics; benchmark-accurate numbers need the full particle count on a cluster.

## Limitations

1D longitudinal model — no transverse dependence of the received field, unreliable at full (roll-over) compression or for multi-GeV large-angle bends. **Shielding is not merely missing, it is structurally impossible**: `csr1d` takes no gap/half-height, and `scatterpipe` is a surface a divergence-free beam never crosses — a 20 mm → 1.5 mm chamber test is bit-identical (1.000000). Do not promise a shielded result. Scaling laws hold only qualitatively at two points (measured ρ^−0.54, σ_z^−1.21 vs −2/3, −4/3). See [`csr.md`](../gpt/reference/csr.md) for the measured table.
