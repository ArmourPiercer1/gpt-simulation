> Measured on GPT "Oct 14 2024" at N ≤ 10⁴; decks and scripts in `work/num/rng/`.


Hammersley is the default sampler and has **no shot noise**; it is a smooth limit, not a
noisy sample. Choose per physics and never quote one shot-noise-sensitive number.

## Sampling
- `"g"` = Hammersley: 1st coordinate exactly stratified (CDF error 0.5/N), later
  coordinates ~3/N, 2-D χ²/ndof ≈ 0.1 (Poisson 1). `"~g"` = pseudo-random, same sequence
  every run until `randomize`. `"*g"` randomizes the order of the low-discrepancy set.
- Use `"~"` when N_macro ≈ N_real and shot noise is the physics (disorder-induced
  heating, Boersch, trajectory displacement). Cold uniform bunch + `spacecharge3D()`,
  N=600, 0.4 ns: ε_rms 7.4e-8 (h) vs (1.86±0.12)e-7 (`~`) — 60% low, 8.8σ.
- FFT of 256 z-bins at N=10⁴: high-k power 0.012 of the Poisson floor for h, 0.97 for
  `~`. Below N≈1000 a 3σ radial halo can be empty (0 vs 1.1 expected).
- `nemix100` is set by the extreme point (u_max = 1−1/(2N) exactly): it grows 11→25 ε_rms
  from N=10²→10⁴ with no error bar. Use `nemix90`/`nemix99` (4.61/9.21 ε_rms for a Gaussian).

## Seed
- `randomize(seed)` before the `set...dist` calls; the only seed control (no `setseed`;
  ProgRef has none). No argument = system time; `randomize(0)` is a valid seed.
- It seeds only `"~"` calls written *after* it: `setxdist; randomize(1); setydist` leaves
  x on the default sequence, so every seed shares x; after all setters it is a no-op.
- It does nothing to Hammersley sets (seed 1 ≡ 2 ≡ none); compare arrays, not md5 (`cputime`).

## Checks
- The first Hammersley coordinate is sorted: `np.all(np.diff(x) > 0)`; false for `~`.
- Never shrink N with `setreduce`: it rescales nmacro to keep charge, but the subset is
  random — 2-D χ²/ndof 0.09→1.0, empty cells 3%→51%. Change N in the deck.

## Ensembles
Deck, before the setters: `if(!defined(spec)) spec="g"; if(!defined(seed)) seed=1; if(!defined(userand)) userand=0; if(userand) randomize(seed);`
```bash
gpt -o runs/h.gdf decks/beam.in spec='"g"'
for s in 1 2 3 4 5 6 7 8; do
  gpt -o runs/ens_$s.gdf decks/beam.in spec='"~g"' seed=$s userand=1
done
uv run python scripts/merge_ensemble.py 'runs/ens_*.gdf'
```
8×1000: single-run ε error −7.0…+4.2% (rms 3.6%), merged −0.5%; for nonlinear observables
quote mean ± SEM over seeds. `mr` fails from a WSL UNC cwd and `gdfflatten` may be absent (merge in Python).
