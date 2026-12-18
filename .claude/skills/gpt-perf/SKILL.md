---
name: gpt-perf
description: Choose GPT's -j nCPU from the workload and the machine budget — measured scaling per solver (tracking, 3-D mesh/tree space charge, CSR, BEM), the small-batch crossover, the output floor, and the knobs that cost more than cores. Use when a run is slow, when deciding how many workers to give a deck, when quoting a speedup, or before launching a scan.
disable-model-invocation: true
---

# gpt-perf — how many workers a run deserves

`-j nCPU` sets the worker count for the **whole run** (default: every core). It is a cost knob,
not a physics knob: same seed and same `-j` are bit-identical; changing `-j` moves the result by
<1e-7 relative (mesh), 1e-13 (CSR), 0 (tree, BEM).

## Decision table

Wall-time speedup on a 16-core/32-thread host (Windows build under WSL): ceilings, not promises.

| workload | best `-j` | speedup | ceiling |
|---|---|---|---|
| tracking / lattice, N ≥ 1e5 | 8 | 5.5–7× | particles, memory |
| tracking, 1e4 ≤ N < 1e5 | 4 | 1.9–3.7× | thread start-up |
| anything, N < 5 000 | **1** | 1× | start-up (5× slower at j=12) |
| mesh space charge | 8 | 4.1× | multigrid, latency |
| tree space charge | 8 | 17× | solver |
| CSR (`csr1d`) | 4 | 4.7× | history accumulation |
| BEM field (`BEMcharges`) | 2–8 | 9× | precomputed solution |
| many screens / `tout` | 8 | 2.7× | write path, not cores |

## Rules that matter

1. **Never quote `-j 1` as "serial".** It uses 35–50 % of one core (gpt's own `cputime`/wall), so
   speedups against it look superlinear (S(2) = 2.8 on tracking). Compare with `-j 2`; honest
   efficiency at `-j 8` is 0.68–0.87.
2. **Small decks lose.** `-j > 1` is slower below N ≈ 5 000 (crossover 3 000→5 000 for j = 2/4,
   ≈8 000 for j = 8); a 0.14 s run takes 0.77 s at `-j 12`. Use `-j 1` there, smoke tests too.
3. **Output sets a floor `-j` cannot move.** 200 screens at N = 1e5 write 2.27 GB; the gpt.exe→WSL
   path does 15–40 MB/s, so ≈55 s is the floor at any `-j` (one screen: 5 s). Cut screens/`tout`
   before adding cores — 10× cheaper.
4. **Cost is linear in particles × steps, efficiency is not.** ≈0.16 s per step at N = 1e5, and
   GPT cuts a step at **every element boundary** (≈22 per element): a 60-element lattice costs
   186× one drift, and fine-step decks fall to efficiency 0.47. Merge elements first.
5. **A shared box hides contention.** Identical runs varied 3× while `loadavg` read 0.05–5;
   compare configurations by ratio or minimum-of-N, never by one wall-clock number.

## Knobs that cost more than cores

- `"MeshBoxAccuracy", 0` (or `-1`) is **not** "exact": accepted, but 5–20× per solve (28.5 s vs
  1.4 s per step in one sweep) and it can look like a hang. Omit the option.
- Gradient strength, a 200:1 rest-frame aspect ratio, a large `MeshBoxSize`: up to 4.5× per step —
  geometry, not threads. `"jRho"` does not help (explicit `"jRho",16` was slower at the same `-j`).
- `mr` runs one `gpt` per job: `gpt -j 1` **inside**, `mr -j` sets the job count, or the two levels
  oversubscribe ([`gpt-scan`](../gpt-scan/SKILL.md)).

## Sizing a new deck

Run once at `-j 2` and once at `-j 8`; keep 8 if it saves >30 %, else 4 (or 1 below 5 000
particles). Measure wall time, never `cputime` — gpt sums the cores. A run that gains nothing from
`-j 8` is output- or element-bound ([`gpt-run`](../gpt-run/SKILL.md)).
