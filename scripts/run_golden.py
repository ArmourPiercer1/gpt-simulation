#!/usr/bin/env python
"""Golden regression: our easygdf-based beam stats must reproduce the official `gdfa`.

Runs GPT on a tutorial deck, computes a set of gdfa progs both ways, and compares
per time-group. This is the correctness anchor for gpt-analyze/scripts/gpt_stats.py.

Usage:
    uv run python scripts/run_golden.py [deck.in]
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

# Make the skill's runtime helpers importable.
SKILL_SCRIPTS = Path(__file__).resolve().parents[1] / ".claude/skills/gpt-analyze/scripts"
sys.path.insert(0, str(SKILL_SCRIPTS))
import gpt_stats  # noqa: E402

DEFAULT_DECK = Path(__file__).resolve().parent / "golden_deck.in"
PROGS = ["avgz", "stdx", "stdy", "avgG", "stdG", "nemixrms", "nemiyrms",
         "CSalphax", "CSbetax", "CSalphay", "CSbetay", "numpar"]


def run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


def gdfa_series(gdf: Path) -> dict[str, np.ndarray]:
    """Run gdfa (group_by=time) for PROGS and parse the resulting table."""
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "a.gdf"
        run(["gdfa", "-o", str(out), str(gdf), "time", *PROGS])
        txt = run(["gdf2a", "-w", "16", str(out)]).stdout
    header, rows = None, []
    want = ["time", *PROGS]
    for line in txt.splitlines():
        t = line.split()
        if not t:
            continue
        if header is None and t[0] == "time" and set(want).issubset(t):
            header = t
            continue
        if header is not None:
            try:
                rows.append([float(x) for x in t])
            except ValueError:
                pass
    a = np.asarray(rows, float)
    return {name: a[:, i] for i, name in enumerate(header)}


def main() -> int:
    deck = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DECK
    with tempfile.TemporaryDirectory() as td:
        gdf = Path(td) / "out.gdf"
        run(["gpt", "-o", str(gdf), str(deck)])
        ref = gdfa_series(gdf)
        ours = gpt_stats.stats_series(gdf, "time")

    # Align by the `time` coordinate: gdfa drops groups where a prog fails (e.g.
    # zero-emittance pre-quad groups), so it is a subset of ours. Match by value.
    ours_t = np.asarray(ours["time"])
    sel = [int(np.argmin(np.abs(ours_t - t))) for t in ref["time"]]
    assert np.allclose(ours_t[sel], ref["time"], atol=1e-15), "time grids do not line up"

    print(f"deck: {deck.name}   gdfa groups={len(ref['time'])} (of {len(ours_t)} ours); "
          f"aligned by time")
    print(f"{'prog':>10} {'max_abs_diff':>14} {'max_rel_diff':>14}  status")
    ok = True
    for p in PROGS:
        a = np.asarray(ref[p])
        b = np.asarray(ours[p])[sel]
        absd = np.abs(a - b)
        scale = float(np.max(np.abs(a))) if a.size else 0.0
        maxa = float(np.max(absd)) if a.size else 0.0
        reld = maxa / scale if scale > 1e-12 else 0.0
        # near-zero quantities: judge on absolute floor; otherwise on relative diff
        passed = (maxa < 1e-9) if scale <= 1e-12 else (reld < 2e-3)
        ok &= passed
        print(f"{p:>10} {maxa:14.3e} {reld:14.3e}  {'ok' if passed else 'MISMATCH'}")
    print("PASS: gpt_stats reproduces gdfa" if ok else "FAIL: a prog diverges from gdfa")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
