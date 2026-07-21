"""Beam statistics from GPT output, calibrated to reproduce `gdfa` (golden-tested).

All averages are weighted by `nmacro` (elementary particles per macro-particle),
falling back to equal weights when the beam is charge-free (nmacro all zero).

Definitions (match gdfa):
  stdx      = sqrt(var(x))                                    population, weighted
  nemixrms  = sqrt(var(x)·var(GBx) − cov(x,GBx)²),  GBx=G·Bx  [m·rad]
  CSbetax   = var(x)/eg,  CSalphax = −cov(x,x')/eg,  x'=Bx/Bz  (eg = geometric emittance)
"""
from __future__ import annotations

import numpy as np

import gpt_read


def _weights(g: dict) -> np.ndarray:
    nm = g.get("nmacro")
    if nm is None or not np.any(nm):
        return np.ones_like(g["x"])
    return np.asarray(nm, float)


def _mean(a, w):
    return float(np.sum(w * a) / np.sum(w))


def _var(a, w):
    m = _mean(a, w)
    return _mean((a - m) ** 2, w)


def _cov(a, b, w):
    return _mean((a - _mean(a, w)) * (b - _mean(b, w)), w)


def _emit(u, up, w):
    """RMS emittance sqrt(var(u)var(up) - cov(u,up)^2), clamped to >=0."""
    return float(np.sqrt(max(0.0, _var(u, w) * _var(up, w) - _cov(u, up, w) ** 2)))


def beam_stats(g: dict) -> dict[str, float]:
    """Macroscopic parameters for one output group (dict of arrays)."""
    x, y, z = g["x"], g["y"], g["z"]
    Bx, By, Bz, G = g["Bx"], g["By"], g["Bz"], g["G"]
    w = _weights(g)
    GBx, GBy = G * Bx, G * By
    xp, yp = Bx / Bz, By / Bz  # divergence angles for Courant-Snyder

    egx, egy = _emit(x, xp, w), _emit(y, yp, w)
    s = {
        "avgx": _mean(x, w), "avgy": _mean(y, w), "avgz": _mean(z, w),
        "stdx": np.sqrt(_var(x, w)), "stdy": np.sqrt(_var(y, w)), "stdz": np.sqrt(_var(z, w)),
        "avgG": _mean(G, w), "stdG": np.sqrt(_var(G, w)),
        "nemixrms": _emit(x, GBx, w), "nemiyrms": _emit(y, GBy, w),
        "CSbetax": _var(x, w) / egx if egx > 0 else np.nan,
        "CSalphax": -_cov(x, xp, w) / egx if egx > 0 else np.nan,
        "CSbetay": _var(y, w) / egy if egy > 0 else np.nan,
        "CSalphay": -_cov(y, yp, w) / egy if egy > 0 else np.nan,
        "numpar": float(len(x)),
        "Q": float(np.sum(g["nmacro"] * g["q"])) if "nmacro" in g and "q" in g else np.nan,
    }
    return s


def stats_series(path, kind: str = "time") -> dict[str, np.ndarray]:
    """Series of beam_stats over every group of one kind ('time' or 'position').

    Returns a dict of arrays: the group coordinate (under key `kind`) plus each stat.
    """
    d = gpt_read.read(path)
    groups = d["touts"] if kind == "time" else d["screens"]
    coords = d["time"] if kind == "time" else d["position"]
    if not groups:
        return {kind: np.asarray([])}
    rows = [beam_stats(g) for g in groups]
    series = {kind: np.asarray(coords, float)}
    for key in rows[0]:
        series[key] = np.asarray([r[key] for r in rows], float)
    return series


if __name__ == "__main__":
    import sys
    path = sys.argv[1]
    kind = sys.argv[2] if len(sys.argv) > 2 else "time"
    s = stats_series(path, kind)
    if len(s[kind]) == 0:
        print(f"no '{kind}' output in {path}")
        raise SystemExit(0)
    cols = [kind, "avgz", "stdx", "stdy", "avgG", "nemixrms"]
    print("  ".join(f"{c:>12}" for c in cols))
    for i in range(len(s[kind])):
        print("  ".join(f"{s[c][i]:12.5g}" for c in cols))
