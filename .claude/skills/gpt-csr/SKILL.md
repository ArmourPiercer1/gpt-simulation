---
name: gpt-csr
description: Model coherent synchrotron radiation (CSR) in GPT — bunch compressors and chicanes with the csr1d element.
disable-model-invocation: true
---

# gpt-csr — coherent synchrotron radiation

CSR matters for **short/compressed bunches in bends** (chicanes, bunch compressors): the bunch radiates coherently and loses energy tail-to-head, degrading the longitudinal phase space. Model it with the `csr1d` element. Full syntax: [`csr.md`](../gpt/reference/csr.md).

## Steps

1. **Declare `csr1d` once, at the top** of the deck — like a space-charge element, not per bend. Use `csr1d("NoCoulomb")` for high-energy small beams; `csr1d()` for the full model. **Do not also add a `spacecharge*` element** — the Coulomb near-field is built into `csr1d`.
2. **Build a bunched, charged beam.** `setparticles(...,Qtot)` with `Qtot≠0`, a real `setzdist` (bunch length), and Twiss setup. For microbunching studies add `addzoscillation(...)`. Start from [`../gpt/templates/csr_chicane.in`](../gpt/templates/csr_chicane.in).
3. **Bent beamline.** A chicane = four alternating-polarity `rectmagnet` dipoles. Use `setextrapolate` to start outside the first fringe field.
4. **Record energy loss.** Add `writedG()` — writes a per-particle `dG` (Lorentz-factor change) column to every output.
5. **Run — always a full run.** CSR is expensive; propose it and wait for the user's go-ahead ([`gpt-run`](../gpt-run/SKILL.md) guardrail). Production uses MPI: `mpirun -np N gpt -j 1 -o out.gdf deck.in`. Settings: `accuracy(6)`, `dtmax=Lb/c`. Don't raise `MeshNfac`/`MeshNpow` to chase resolution — CSR amplifies noise.
6. **Analyze.** Plot `dG` vs longitudinal position (energy loss), and the longitudinal phase space (z–γ) before/after the chicane. Envelope/emittance via [`gpt-analyze`](../gpt-analyze/SKILL.md).

## Sanity check

A correct CSR run shows **mean `dG < 0`** developing through the bends (net energy loss). A quick low-particle local run confirms the physics; benchmark-accurate numbers need the full particle count on a cluster.

## Limitations

1D longitudinal model — no transverse dependence of the received field, no beam-pipe shielding, unreliable at full (roll-over) compression or for multi-GeV large-angle bends. See [`csr.md`](../gpt/reference/csr.md).
