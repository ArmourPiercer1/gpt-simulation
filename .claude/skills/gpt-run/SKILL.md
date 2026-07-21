---
name: gpt-run
description: Run a GPT deck safely — preflight, smoke run, then full run on the user's go-ahead.
disable-model-invocation: true
---

# gpt-run — run a deck

Execution obeys the user: **smoke runs are automatic; full runs wait for a go-ahead.**

## Steps

1. **Preflight.** `gpt`/`gdfa`/`mr` on PATH, `GPTLICENSE` set, and `uv run python -c "import easygdf"` succeeds. If any is missing, guide the user to fix it — do not work around it. (Never print the license value.)
2. **Make the run directory.** `sims/<name>/` **in the current working directory** (the invocation workspace, not this skill's folder). Put the `.in` deck there; all outputs stay beside it.
3. **Smoke run — automatic.** Run with a tiny particle count and no long tracking to prove the deck parses and produces sane output structure:
   ```
   gpt -o sims/<name>/smoke.gdf sims/<name>/deck.in nps=30
   ```
   (override whatever variable sets the count). Confirm exit 0 and that `smoke.gdf` has the expected time/position groups. If it errors, fix the deck ([`gpt-input`](../gpt-input/SKILL.md)) and repeat.
4. **Full run — propose, then wait.** State the particle count, whether space charge is on, and the rough cost; **wait for the user's go-ahead**. Then:
   ```
   gpt -v -o sims/<name>/out.gdf sims/<name>/deck.in
   ```
   Use `-j nCPU` for space-charge runs. A long run can go in the background.
5. **Report.** Output path, size, and `cputime`; hand to [`gpt-analyze`](../gpt-analyze/SKILL.md).

## What counts as a full run

Large particle count, any space-charge element, long tracking, or an MR/`gdfsolve` sweep (each launches many `gpt` runs — see [`gpt-scan`](../gpt-scan/SKILL.md)). When unsure, treat it as full and ask. CLI flags: [`cli.md`](../gpt/reference/cli.md).
