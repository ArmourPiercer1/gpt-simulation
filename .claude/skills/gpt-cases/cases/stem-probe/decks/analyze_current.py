#!/usr/bin/env python3
"""Count the particles inside a radius on a screen (T9 acceptance).

    python3 analyze_current.py t9_d1e-3.gdf 0.15e-3

prints "n N frac pred", where pred is the geometric acceptance of a circular
stop of radius Rp for that deck: pi*Rp^2/d^2 for a square source of side d
(mode 2) and pi*Rp^2/(4*(th*zs)^2) for a square cone of half-angle th (mode 1).
Needs only easygdf (+numpy); no aperture, no dtmax.
"""
import sys

import easygdf
import numpy as np


def load_rays(path):
    d = easygdf.load(path)
    for b in d["blocks"]:
        if b["name"] == "position":
            return {c["name"]: np.asarray(c["value"]) for c in b["children"]}
    raise SystemExit(f"{path}: no position block")


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    ch = load_rays(sys.argv[1])
    rp = float(sys.argv[2])
    x, y = ch["x"], ch["y"]
    n = len(x)
    k = int((x * x + y * y <= rp * rp).sum())
    z = float(np.asarray(ch["z"]).mean())
    print(f"{sys.argv[1]} Rp={rp:g} n={k}/{n} frac={k / n:.5f} z={z:.4f} "
          f"rms_r={np.sqrt(np.mean(x * x + y * y)):.6g}")


if __name__ == "__main__":
    main()
