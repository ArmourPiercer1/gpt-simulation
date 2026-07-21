#!/usr/bin/env python
"""Validation gate: confirm easygdf reads the same numbers GPT wrote, by
comparing easygdf-loaded per-particle arrays against the official gdf2a ASCII dump.

Decision 7 of the plan: adopt easygdf as the primary GDF reader ONLY if it agrees
with gdf2a on a real GPT-produced .gdf. This script is the gate.

Usage:
    uv run python scripts/check_easygdf_vs_gdf2a.py [deck.in]

Default deck: the installed GPT tutorial 'Quads' example. Requires `gpt`, `gdf2a`
on PATH and GPTLICENSE in the environment (the plan's preflight assumptions).
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import easygdf

DEFAULT_DECK = Path(
    r"C:\Program Files\General Particle Tracer\tutorial\Quads\quads.in"
)
# Columns emitted by snapshot/tout that we cross-check (the physics state).
COMPARE_COLS = ["x", "y", "z", "rxy", "G", "Bx", "By", "Bz"]
RTOL, ATOL = 1e-7, 1e-12  # gdf2a prints ~10 significant digits


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def parse_gdf2a(txt: Path) -> list[dict[str, np.ndarray]]:
    """Parse gdf2a output into a list of groups, each a dict of column arrays.

    gdf2a writes per-group blocks: scalar 'name value' lines, then a whitespace
    header row naming the columns, then one numeric row per particle.
    """
    groups: list[dict[str, np.ndarray]] = []
    header: list[str] | None = None
    rows: list[list[float]] = []

    def flush():
        nonlocal header, rows
        if header and rows:
            arr = np.asarray(rows, dtype=float)
            groups.append({name: arr[:, i] for i, name in enumerate(header)})
        header, rows = None, []

    for line in txt.read_text().splitlines():
        toks = line.split()
        if not toks:
            continue
        # A column header starts a new group (detected by the leading x y z rxy).
        if toks[:4] == ["x", "y", "z", "rxy"]:
            flush()
            header = toks
            continue
        if header is None:
            continue  # pre-table scalar line (logo/time/cputime)
        try:
            vals = [float(t) for t in toks]
        except ValueError:
            flush()
            continue
        if len(vals) == len(header):
            rows.append(vals)
        else:
            flush()
    flush()
    return groups


def easygdf_time_groups(gdf: Path) -> list[dict[str, np.ndarray]]:
    """Extract time-output groups (name=='time') as column-array dicts."""
    doc = easygdf.load(str(gdf))
    out = []
    for b in doc["blocks"]:
        if b.get("name") == "time" and b.get("children"):
            out.append(
                {c["name"]: np.asarray(c["value"], dtype=float) for c in b["children"]}
            )
    return out


def main() -> int:
    deck = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DECK
    if not deck.exists():
        print(f"FAIL: deck not found: {deck}")
        return 2

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        gdf, txt = tmp / "out.gdf", tmp / "out.txt"
        run(["gpt", "-o", str(gdf), str(deck)])
        run(["gdf2a", "-w", "16", "-o", str(txt), str(gdf)])

        ref = parse_gdf2a(txt)          # official reader
        got = easygdf_time_groups(gdf)  # candidate reader

    print(f"deck        : {deck.name}")
    print(f"groups      : gdf2a={len(ref)}  easygdf={len(got)}")
    if len(ref) != len(got):
        print("FAIL: group count mismatch")
        return 1

    worst = 0.0
    n_particles = 0
    for gi, (r, g) in enumerate(zip(ref, got)):
        for col in COMPARE_COLS:
            if col not in r or col not in g:
                print(f"FAIL: column {col!r} missing in group {gi}")
                return 1
            a, b = np.asarray(r[col]), np.asarray(g[col])
            if a.shape != b.shape:
                print(f"FAIL: shape mismatch {col} group {gi}: {a.shape} vs {b.shape}")
                return 1
            if not np.allclose(a, b, rtol=RTOL, atol=ATOL):
                print(f"FAIL: {col} differs in group {gi} beyond rtol={RTOL}")
                return 1
            denom = np.maximum(np.abs(a), ATOL)
            worst = max(worst, float(np.max(np.abs(a - b) / denom)))
        n_particles += len(g[COMPARE_COLS[0]])

    print(f"particles   : {n_particles} rows compared across {len(COMPARE_COLS)} columns")
    print(f"max rel diff: {worst:.2e}  (tol {RTOL:.0e})")
    print("PASS: easygdf matches gdf2a -> adopt easygdf as primary reader")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
