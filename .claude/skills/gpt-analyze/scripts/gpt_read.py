"""Read GPT GDF output into numpy, via easygdf (validated against gdf2a).

Portable runtime helper shipped with the gpt-analyze skill. easygdf is the primary
reader; `read_via_gdf2a` is a fallback that shells out to the installed gdf2a.

A GPT run yields two kinds of output group (see the deck's output trigger):
  - touts   : time output (snapshot/tout)      -> group_by = time
  - screens : position output (screen)         -> group_by = position

Each group is exposed as a dict of numpy arrays: x,y,z,rxy,Bx,By,Bz,G,m,q,nmacro,...
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
import easygdf

# Physics columns we always surface (present for snapshot/tout/screen).
CORE_COLS = ("x", "y", "z", "rxy", "Bx", "By", "Bz", "G", "m", "q", "nmacro")


def _as_arrays(group: dict) -> dict[str, np.ndarray]:
    out = {}
    for k, v in group.items():
        if isinstance(v, (list, np.ndarray)):
            arr = np.asarray(v, dtype=float)
            if arr.ndim == 1:
                out[k] = arr
    return out


def read(path: str | Path) -> dict:
    """Return {'touts': [...], 'screens': [...], 'time': [...], 'position': [...]}.

    'touts'/'screens' are lists of per-group array-dicts. 'time'/'position' are the
    scalar group coordinates (simulation time [s] / screen z [m]).
    """
    d = easygdf.load_screens_touts(str(path))
    touts = [_as_arrays(g) for g in d["touts"]]
    screens = [_as_arrays(g) for g in d["screens"]]
    times = [float(np.asarray(g["time"]).ravel()[0]) if "time" in g else float("nan")
             for g in d["touts"]]
    positions = [float(np.asarray(g.get("position", g.get("z", np.nan))).ravel()[0])
                 for g in d["screens"]]
    return {"touts": touts, "screens": screens, "time": times, "position": positions}


def groups(path: str | Path):
    """Yield (kind, coord, arrays) for every output group in file order."""
    d = read(path)
    for coord, g in zip(d["time"], d["touts"]):
        yield "time", coord, g
    for coord, g in zip(d["position"], d["screens"]):
        yield "position", coord, g


def read_via_gdf2a(path: str | Path) -> list[dict[str, np.ndarray]]:
    """Fallback reader: parse `gdf2a -w 16` output into per-group array dicts."""
    txt = subprocess.run(
        ["gdf2a", "-w", "16", str(path)], check=True, capture_output=True, text=True
    ).stdout
    out, header, rows = [], None, []

    def flush():
        nonlocal header, rows
        if header and rows:
            a = np.asarray(rows, float)
            out.append({n: a[:, i] for i, n in enumerate(header)})
        header, rows = None, []

    for line in txt.splitlines():
        t = line.split()
        if not t:
            continue
        if t[:4] == ["x", "y", "z", "rxy"]:
            flush(); header = t; continue
        if header is None:
            continue
        try:
            vals = [float(x) for x in t]
        except ValueError:
            flush(); continue
        (rows.append(vals) if len(vals) == len(header) else flush())
    flush()
    return out


if __name__ == "__main__":
    import sys
    d = read(sys.argv[1])
    print(f"touts (time output) : {len(d['touts'])}")
    print(f"screens (position)  : {len(d['screens'])}")
    if d["touts"]:
        g = d["touts"][0]
        print(f"first tout t={d['time'][0]:.3e}s  n={len(g['x'])}  cols={sorted(g)[:8]}...")
    for c in d["position"]:
        print(f"screen at z={c:.4g} m")
