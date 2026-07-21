# GPT reference — CSR (Coherent Synchrotron Radiation)

> Distilled from the `GPT-CSR` manual ([`manuals/GPT-CSR.md`](manuals/GPT-CSR.md)). Models 1D tail-to-head CSR via retarded Liénard-Wiechert potentials on a longitudinally-sliced bunch. Matters for **short/compressed bunches in bends** (chicanes, bunch compressors).

## `csr1d` — declare once, at the top

```
csr1d( [option, value, ...] ) ;
```

Placed **once near the top of the deck, like a space-charge element** — not per bend. It acts on the whole run via GPT's stored beam history; it radiates wherever the beam's momentum changes (any bend/deflection).

**The Coulomb (near, space-charge-like) field is built into `csr1d`.** Do **not** also add a `spacecharge*` element. Toggle the Coulomb term with `"NoCoulomb"`.

`csr1d()` with no options is the full, valid model. `csr1d("NoCoulomb")` is recommended for high-energy, small-transverse-size beams (avoids the r⁻² Coulomb singularity and lets the history manager skip straight sections).

### Options

| Option | Default | Meaning |
|---|---|---|
| `"NoCoulomb"` | (on) | drop the Coulomb near-field term (recommended for high γ / small σ⊥) |
| `"NoRadiation"` | (on) | drop the radiation term (diagnostic) |
| `"NoTransverseFields"` | (on) | keep only E along velocity (debug only, no speedup) |
| `"FieldFactor", f` | 1 | scale all CSR fields by `f` |
| `"MeshNfac", n` | 1 | segment-count prefactor; `Nsegs = n·N^Npow` |
| `"MeshNpow", p` | 1/3 | segment-count power (raising it adds noise — CSR amplifies noise) |
| `"MeshAdapt", a` | 0.5 | segment length ∝ density^(−a); **lower** it when tail CSR matters |
| `"Mincurvature", R` | — | skip history where radius of curvature > R (only with `NoCoulomb`) |
| `"CSRprecision", v` | 3 | store beam ≥ v times per radiation-cone-angle turn; **raise for microbunching** |
| `"Points", v` | 4 | off-axis emission points per segment (only **4** or **16**; if they differ a lot, 1D model invalid) |

### `writedG` — record the energy loss

```
writedG() ;
```

Writes a per-particle **`dG`** column (Lorentz-factor change vs the initial distribution) to every `tout`/`screen` output — plot energy loss vs longitudinal position.

## Deck ingredients

- **Bunched, charged beam:** `setparticles("beam",N,me,qe,Qtot)` with `Qtot≠0` and a real `setzdist` (bunch length). Twiss setup via `setGBxdist`/`addxdiv` etc.
- **A bend:** `rectmagnet`/`sectormagnet` (a chicane is four alternating `rectmagnet`s). CSR shows up in the bends.
- **`setextrapolate("beam", z0/c)`** to start the beam outside the first fringe field.

Template: [`../templates/csr_chicane.in`](../templates/csr_chicane.in) (DESY-2002 4-bend benchmark).

## Cost & running — always a full run

CSR is expensive (stores and re-evaluates beam history). Production runs use MPI with one single-core `gpt` per core:
```
mpirun -np N gpt -j 1 -o out.gdf csr_chicane.in nps=8e6 amp=0.02
```
Guidance: `accuracy(6)`, `dtmax = Lb/c`; don't chase resolution via `MeshNfac`/`MeshNpow` (adds noise). A local low-particle run validates the physics (energy loss `dG<0`) but not the benchmark numbers.

## Limitations

1D longitudinal model: received field has **no transverse dependence**; slicing fails at full compression (roll-over); no beam-pipe shielding; poor for multi-GeV beams with large deflection angles.
