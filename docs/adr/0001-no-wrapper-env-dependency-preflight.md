# Drive GPT via the environment + preflight, not a wrapper

**Context.** GPT is a licensed desktop program (`gpt`/`gdfa`/`mr` on PATH, `GPTLICENSE` in the environment). A common alternative would be to wrap it in a Python orchestration layer (e.g. `lume-gpt`, or our own subprocess SDK) that hides the executables behind an API.

**Decision.** The skills do **not** wrap GPT. They assume the executables are on PATH and `GPTLICENSE` is set, run a **preflight** check, and if anything is missing they *guide the user to configure it* rather than abstracting it away. Runs are invoked as plain command lines; only post-processing (`.gdf` → numpy/plots) is Python.

**Why.** The user's environment already has GPT fully configured, and a wrapper adds a dependency, an interface to maintain, and a layer that drifts from GPT's own vocabulary — which the skills deliberately teach (decks, `gdfa` progs, MR/`gdfsolve`). Keeping GPT as a direct CLI keeps the skills thin, portable across machines, and faithful to the manual. The cost — every machine must have GPT installed and licensed — is acceptable because that is already true wherever GPT work happens.

**Consequences.** Reversing this (adopting `lume-gpt`) later is possible but would touch every run/scan step. The Python analysis stack stays: `easygdf` was validated against `gdf2a` and `gpt_stats` was golden-tested against `gdfa` before adoption.
