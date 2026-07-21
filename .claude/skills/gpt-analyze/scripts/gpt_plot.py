"""Standard beam-diagnostic plots from GPT output (matplotlib, headless).

Portable runtime helper for the gpt-analyze skill. Produces the plots a beam
physicist reaches for first:
  envelope   : sigma_x, sigma_y vs z
  emittance  : normalized rms emittance vs z  [pi.mm.mrad]
  energy     : mean Lorentz factor + energy spread vs z
  phasespace : x-x' and longitudinal z-energy scatter at a chosen plane

Usage:
    uv run python gpt_plot.py <run.gdf> <outdir>
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import gpt_read  # noqa: E402
import gpt_stats  # noqa: E402


def _save(fig, path: Path) -> Path:
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def plot_envelope(series, outdir: Path) -> Path:
    z = series["avgz"]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(z, series["stdx"] * 1e3, label=r"$\sigma_x$")
    ax.plot(z, series["stdy"] * 1e3, label=r"$\sigma_y$")
    ax.set_xlabel("z [m]"); ax.set_ylabel("rms size [mm]")
    ax.set_title("Transverse envelope"); ax.legend(); ax.grid(alpha=0.3)
    return _save(fig, outdir / "envelope.png")


def plot_emittance(series, outdir: Path) -> Path:
    z = series["avgz"]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(z, series["nemixrms"] * 1e6, label=r"$\varepsilon_{n,x}$")
    ax.plot(z, series["nemiyrms"] * 1e6, label=r"$\varepsilon_{n,y}$")
    ax.set_xlabel("z [m]"); ax.set_ylabel(r"norm. emittance [$\pi$ mm mrad]")
    ax.set_title("Normalized rms emittance"); ax.legend(); ax.grid(alpha=0.3)
    return _save(fig, outdir / "emittance.png")


def plot_energy(series, outdir: Path) -> Path:
    z = series["avgz"]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(z, series["avgG"], color="C3", label=r"$\langle\gamma\rangle$")
    ax.set_xlabel("z [m]"); ax.set_ylabel(r"$\langle\gamma\rangle$", color="C3")
    ax2 = ax.twinx()
    ax2.plot(z, series["stdG"], color="C0", ls="--", label=r"$\sigma_\gamma$")
    ax2.set_ylabel(r"$\sigma_\gamma$ (energy spread)", color="C0")
    ax.set_title("Energy and energy spread"); ax.grid(alpha=0.3)
    return _save(fig, outdir / "energy.png")


def plot_phasespace(path, outdir: Path) -> Path:
    d = gpt_read.read(path)
    grp = d["screens"][0] if d["screens"] else d["touts"][-1]
    where = (f"screen z={d['position'][0]:.3g} m" if d["screens"]
             else f"t={d['time'][-1]:.3g} s")
    x, y = grp["x"] * 1e3, grp["y"] * 1e3
    xp, yp = grp["Bx"] / grp["Bz"] * 1e3, grp["By"] / grp["Bz"] * 1e3
    z, G = grp["z"], grp["G"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    a1.scatter(x, xp, s=4, alpha=0.5)
    a1.set_xlabel("x [mm]"); a1.set_ylabel("x' [mrad]")
    a1.set_title(f"Transverse phase space ({where})"); a1.grid(alpha=0.3)
    a2.scatter((z - np.mean(z)) * 1e3, G, s=4, alpha=0.5, color="C2")
    a2.set_xlabel(r"z - $\langle z\rangle$ [mm]"); a2.set_ylabel(r"$\gamma$")
    a2.set_title("Longitudinal phase space"); a2.grid(alpha=0.3)
    return _save(fig, outdir / "phasespace.png")


def standard_plots(path, outdir) -> list[Path]:
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    made = []
    ts = gpt_stats.stats_series(path, "time")
    if len(ts.get("time", [])):
        made += [plot_envelope(ts, outdir), plot_emittance(ts, outdir),
                 plot_energy(ts, outdir)]
    made.append(plot_phasespace(path, outdir))
    return made


if __name__ == "__main__":
    import sys
    out = standard_plots(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ".")
    for p in out:
        print("wrote", p)
