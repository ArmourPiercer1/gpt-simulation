---
name: gpt-run
description: Run a GPT deck safely — preflight, smoke run, then full run on the user's go-ahead.
disable-model-invocation: true
---

# gpt-run — run a deck

Execution obeys the user: **smoke runs are automatic; full runs wait for a go-ahead.**

## Steps

1. **Preflight.** `gpt`/`gdfa`/`mr` on PATH, `uv run python -c "import easygdf"` succeeds, and you know which converters exist (`asci2gdf`, `gdf2a`, `gdf2vtp` — often absent). Licensing is build-dependent: don't require `GPTLICENSE`; a one-particle, one-step deck answers it. If a tool is genuinely missing, guide the user to fix it rather than building a workaround. (Never print a license value.)
2. **Make the run directory.** `sims/<name>/` **in the current working directory** (the invocation workspace, not this skill's folder). Put the `.in` deck there; all outputs stay beside it.
3. **Smoke run — automatic.** Run with a tiny particle count and no long tracking to prove the deck parses and produces sane output structure:
   ```
   gpt -o sims/<name>/smoke.gdf sims/<name>/deck.in nps=30
   ```
   (override whatever variable sets the count). Confirm exit 0 and that `smoke.gdf` has the expected time/position groups. If it errors, fix the deck ([`gpt-input`](../gpt-input/SKILL.md)) and repeat. **Wrap every call in `timeout`**: a deck that lets a particle escape (reflection at a fringe, an unbounded volume) runs for ever and looks like a slow run, not a hang. If the deck is **generated** by a script or template, `diff` the freshly generated file against the previous one first — an edit to the generator can silently drop a whole block, and the run then exits 0 with physics missing.
4. **Full run — propose, then wait.** State the particle count, whether space charge is on, and the rough cost; **wait for the user's go-ahead**. Then:
   ```
   gpt -v -o sims/<name>/out.gdf sims/<name>/deck.in
   ```
   `-j nCPU` sets the worker count for the **whole run** (default: every core) — it is not a
   space-charge switch and never changes the physics (same seed: bit-identical; <1e-7 otherwise).
   Size it from the workload: `-j 1` below 5 000 particles, `-j 4` at 10⁴–10⁵, `-j 8` above — more
   cores is often slower, and output volume sets a floor `-j` cannot move
   ([`gpt-perf`](../gpt-perf/SKILL.md)). A long run can go in the background.
5. **Report.** Output path, size, and `cputime`; hand to [`gpt-analyze`](../gpt-analyze/SKILL.md). **A 0-byte or absent `.gdf` is a failed run, not an empty one** — gpt exits 0 after a silent death (long run, NaN step, disk full), so check the size before believing the exit code. Record the exact command and deck path beside the output: a `.gdf` is evidence only for the deck that produced it, and a regenerated deck silently invalidates every figure made from the old one.

## What counts as a full run

Large particle count, any space-charge element, long tracking, or an MR/`gdfsolve` sweep (each launches many `gpt` runs — see [`gpt-scan`](../gpt-scan/SKILL.md)). When unsure, treat it as full and ask. CLI flags: [`cli.md`](../gpt/reference/cli.md).
