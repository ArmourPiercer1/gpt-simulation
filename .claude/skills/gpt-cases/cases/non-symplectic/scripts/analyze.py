"""Analyse all non-symplectic cases: numbers -> results.json, plus the figures.

Usage:  python analyze.py [rundir]        (default: .)
Needs:  gpt, gdfa on PATH, easygdf/numpy/scipy/matplotlib in the python env.
"""
import json
import os
import subprocess
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.optimize import curve_fit
import easygdf

RUN = sys.argv[1] if len(sys.argv) > 1 else "."
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
os.makedirs(FIG, exist_ok=True)


def p(path):
    return os.path.join(RUN, path)


def gdfa(gdf, progs):
    """Run gdfa on gdf and return {prog: array-over-screens}."""
    out = p("_gdfa.gdf")
    subprocess.run(["gdfa", "-o", out, p(gdf), "position"] + progs,
                   check=True, capture_output=True)
    d = easygdf.load(out)
    res = {}
    for b in d["blocks"]:
        if b["name"] == "logo":
            continue
        res[b["name"]] = np.atleast_1d(np.asarray(b["value"], float))
    return res


def stat(gdf, progs):
    r = gdfa(gdf, progs)
    return {k: v.tolist() for k, v in r.items()}


# ----------------------------------------------------------------- stage 1+2
AP = ["numpar", "stdx", "stdy", "stdBx", "nemixrms", "nemiyrms",
      "nemix90", "nemix100"]
ap = {a: stat(f"A_{a}.gdf", AP) for a in ["0.5", "1", "2"]}
sl = {a: stat(f"B_{a}.gdf", AP) for a in ["0.5", "1"]}
slthick = stat("B_thick.gdf", AP)

R = {}
for a, v in ap.items():
    N0, N1 = v["numpar"]
    R[f"ap_{a}"] = dict(T=N1 / N0, epsr=v["nemixrms"][1] / v["nemixrms"][0],
                        eps90=v["nemix90"][1] / v["nemix90"][0],
                        eps100=v["nemix100"][1] / v["nemix100"][0],
                        eps0=v["nemixrms"][0], epsx=v["nemixrms"][1],
                        epsy=v["nemiyrms"][1], stdx=v["stdx"][1])
for a, v in sl.items():
    N0, N1 = v["numpar"]
    R[f"sl_{a}"] = dict(T=N1 / N0, epsr=v["nemixrms"][1] / v["nemixrms"][0],
                        eps90=v["nemix90"][1] / v["nemix90"][0],
                        eps100=v["nemix100"][1] / v["nemix100"][0],
                        epsx=v["nemixrms"][1], stdx=v["stdx"][1])
R["sl_thick"] = dict(T=slthick["numpar"][1] / slthick["numpar"][0],
                     epsr=slthick["nemixrms"][1] / slthick["nemixrms"][0])

# analytic
def T_round(a):
    return 1 - np.exp(-a ** 2 / 2)


def eps_round(a):
    return np.sqrt((1 - (1 + a ** 2 / 2) * np.exp(-a ** 2 / 2)) / T_round(a))


def T_slit(a):
    return 2 * norm.cdf(a) - 1


def eps_slit(a):
    return np.sqrt(1 - 2 * a * norm.pdf(a) / T_slit(a))


# ----------------------------------------------------------------- stage 3 foil
FP = ["numpar", "stdx", "stdBx", "stdBy", "avgG", "stdG",
      "nemixrms", "nemiyrms", "nemizrms"]
foil = {}
for tag, f in [("Al", "F_Al.gdf"), ("Cu", "F_X0_1436e-2.gdf"),
               ("Al200", "F_K0_200e6.gdf")]:
    foil[tag] = stat(f, FP)
R["foil"] = {}
for tag, v in foil.items():
    R["foil"][tag] = dict(ne=float(v["numpar"][1]),
                          stheta=float(v["stdBx"][1]),
                          stheta_in=float(v["stdBx"][0]),
                          epsn_x=float(v["nemixrms"][1]),
                          epsn_y=float(v["nemiyrms"][1]),
                          epsn_z=float(v["nemizrms"][1]),
                          epsn_z_in=float(v["nemizrms"][0]),
                          gamma=float(v["avgG"][1]),
                          stdG=float(v["stdG"][1]))

# deck outputvalues (Highland theta0 and the scatterbitmap pixel size)
for tag, f in (("Al", "F_Al.gdf"), ("Cu", "F_X0_1436e-2.gdf"),
               ("Al200", "F_K0_200e6.gdf")):
    d = easygdf.load(p(f))
    v = {b["name"]: b["value"] for b in d["blocks"] if b["name"] in ("theta0", "xres")}
    R["foil"][tag + "_theta0"] = float(v["theta0"])
    R["foil"][tag + "_xres"] = float(v["xres"])
hl = {}
for tag, X0 in [("Al", 8.897e-2), ("Cu", 1.436e-2)]:
    for K0 in (100e6, 200e6):
        G = 1 + K0 / 510998.95
        GBP = np.sqrt(G ** 2 - 1)
        xX = 10e-6 / X0
        hl[f"{tag}_{K0/1e6:.0f}"] = (13.6e6 / 510998.95) / GBP * np.sqrt(xX) \
            * (1 + 0.038 * np.log(xX))
R["foil"]["highland"] = hl
gl1 = stat("GL_1.gdf", ["numpar"])
gl0 = stat("GL_0.gdf", ["numpar"])
ef = stat("EF.gdf", ["numpar", "avgG", "stdG"])
R["gminmax"] = dict(band1_survivors=float(gl1["numpar"][1]),
                    band0_survivors=float(gl0["numpar"][1]))
R["efield"] = dict(n=float(ef["numpar"][1]),
                   G_in=float(ef["avgG"][0]), G_out=float(ef["avgG"][1]),
                   stdG=float(ef["stdG"][1]),
                   dG=float(ef["avgG"][1] - ef["avgG"][0]),
                   dG_expected=-4400 / 510998.95)

# ----------------------------------------------------------------- stage 4 pp
from pp_recon_lib import recon
pp = {}
for tag, f, hole in [("pp20_5um", "PP20.gdf", 20.0), ("pp50_5um", "PP50.gdf", 50.0),
                     ("pp20_10um", "PP10.gdf", 20.0), ("pp20_2p5um", "PP2p5.gdf", 20.0)]:
    v = recon(p(f), hole, 150.0)
    pp[tag] = v
    print(tag, {k: round(v[k], 4) if isinstance(v[k], float) else v[k] for k in
                ("T", "sx_rms", "sx_fit", "sxp_pp", "eps_rms", "eps_fit", "n_beam")})
R["pepperpot"] = pp

with open(p("results.json"), "w") as fh:
    json.dump(R, fh, indent=1)

# ================================================================== figures
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": .25,
                     "figure.dpi": 160})

# --- fig 1: transmission and emittance ratio versus the aperture/slit cut
fig, ax = plt.subplots(1, 3, figsize=(9.6, 3.0))
aa = np.linspace(0.01, 3, 400)
ax[0].plot(aa, 100 * T_round(aa), "k-", label="round, 1-exp(-a$^2$/2)")
ax[0].plot(aa, 100 * T_slit(aa), "b--", label="1-D slit, 2$\\Phi$(a)-1")
me = [float(a) for a in ap]
ax[0].plot(me, [100 * R[f"ap_{a}"]["T"] for a in ap], "ks", ms=5, label="GPT aperture")
ms_ = [float(a) for a in sl]
ax[0].plot(ms_, [100 * R[f"sl_{a}"]["T"] for a in sl], "b^", ms=5, label="GPT multislit")
ax[0].set(xlabel="a = cut / $\\sigma_x$", ylabel="transmission  T  [%]",
          title="survival through the cut")
ax[0].legend(fontsize=7, loc="lower right")

ax[1].plot(aa, eps_round(aa), "k-")
ax[1].plot(aa, eps_slit(aa), "b--")
ax[1].plot(me, [R[f"ap_{a}"]["epsr"] for a in ap], "ks", ms=5)
ax[1].plot(ms_, [R[f"sl_{a}"]["epsr"] for a in sl], "b^", ms=5)
ax[1].set(xlabel="a = cut / $\\sigma_x$", ylabel="$\\epsilon_x/\\epsilon_0$",
          title="emittance of the survivors (x plane)")

lab, rmsv, e90, e100 = [], [], [], []
for tag, key, col in (("ap", "a=1", "k"), ("ap", "a=2", "0.5"),
                      ("sl", "a=1", "C0"), ("sl", "a=2", "C1")):
    pass
sets = [("aperture a=0.5", "ap_0.5", "0.55"), ("aperture a=1", "ap_1", "0.2"),
        ("slit a=0.5", "sl_0.5", "C0"), ("slit a=1", "sl_1", "C3")]
xpos = np.arange(3)
for k, (lbl, key, col) in enumerate(sets):
    v = [R[key]["epsr"], R[key]["eps90"], R[key]["eps100"]]
    ax[2].bar(xpos + (k - 1.5) * 0.19, v, width=0.18, color=col, label=lbl)
ax[2].set(xticks=xpos,
          xticklabels=["$\\epsilon_{rms}$", "$\\epsilon_{90}$", "$\\epsilon_{100}$"],
          ylabel="survivors / input (same order)", ylim=(0, 1.05),
          title="a cut shrinks every order")
ax[2].legend(fontsize=7, ncol=2)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1-aperture-slit.png"))
plt.close(fig)

# --- fig 2: foil angular distribution versus Highland
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.0))
for tag, f, c, lbl in [("Al", p("F_Al.gdf"), "k", "10 $\\mu$m Al, 100 MeV"),
                       ("Cu", p("F_X0_1436e-2.gdf"), "C3", "10 $\\mu$m Cu, 100 MeV")]:
    d = easygdf.load(f)
    blk = [b for b in d["blocks"] if b["name"] == "position"][-1]
    C = {cc["name"]: np.asarray(cc["value"], float) for cc in blk["children"]}
    th = C["Bx"]
    ax[0].hist(th * 1e3, bins=120, density=True, histtype="step", color=c, lw=1.4,
               label=lbl)
    s = th.std()
    x = np.linspace(-4 * s, 4 * s, 400)
    ax[0].plot(x * 1e3, norm.pdf(x, 0, s) / 1e3, color=c, lw=.9, ls="--")
ax[0].set(xlabel="x' [mrad]", ylabel="density [1/mrad]", yscale="log",
          ylim=(1e-4, None), title="foil angular distribution (log)")
ax[0].legend(fontsize=7)
# measured theta0 vs Highland
tt, hh, cc = [], [], []
for tag, f, X0 in [("Al", p("F_Al.gdf"), 8.897e-2),
                   ("Cu", p("F_X0_1436e-2.gdf"), 1.436e-2)]:
    d = easygdf.load(f)
    blk = [b for b in d["blocks"] if b["name"] == "position"][-1]
    C = {cc["name"]: np.asarray(cc["value"], float) for cc in blk["children"]}
    tt.append(C["Bx"].std() * 1e3)
    hh.append(R["foil"]["highland"][f"{tag}_100"] * 1e3)
ax[1].plot([0, 3], [0, 3], "k:", lw=.8)
for tag, lbl in (("Al", "10 $\\mu$m Al, 100 MeV"), ("Cu", "10 $\\mu$m Cu, 100 MeV"),
                 ("Al200", "10 $\\mu$m Al, 200 MeV")):
    ax[1].plot(R["foil"][tag + "_theta0"] * 1e3, R["foil"][tag]["stheta"] * 1e3, "o",
               ms=6, label=lbl)
ax[1].plot([0, 3], [0, 3], "r-", lw=.7)
ax[1].set(xlabel="deck Highland $\\theta_0$ [mrad]", ylabel="measured $\\sigma_{x'}$ [mrad]",
          title="MCS scale (dots on the line)", xlim=(0, 3), ylim=(0, 3))
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2-foil-mcs.png"))
plt.close(fig)

# --- fig 3: pepper-pot pattern, zoom, single beamlet
d = easygdf.load(p("PP20.gdf"))
blk = [b for b in d["blocks"] if b["name"] == "position"][-1]
C = {cc["name"]: np.asarray(cc["value"], float) for cc in blk["children"]}
fig = plt.figure(figsize=(9.2, 3.0))
ax = fig.add_subplot(1, 3, 1)
ax.hist2d(C["x"] * 1e3, C["y"] * 1e3, bins=260, cmap="inferno")
ax.set(xlabel="x [mm]", ylabel="y [mm]",
       title="pattern at 1.269 m ($\\epsilon_n$=4 $\\mu$m rad)")
ax = fig.add_subplot(1, 3, 2)
sel = (np.abs(C["x"]) < 0.4e-3) & (np.abs(C["y"]) < 0.4e-3)
ax.hist2d(C["x"][sel] * 1e6, C["y"][sel] * 1e6, bins=160, cmap="inferno")
ax.set(xlabel="x [$\\mu$m]", ylabel="y [$\\mu$m]", title="zoom: 20 $\\mu$m holes, 150 $\\mu$m pitch")
ax = fig.add_subplot(1, 3, 3)
for f_, hole, c in (("PP20.gdf", 20, "k"), ("PP50.gdf", 50, "C0")):
    dd = easygdf.load(p(f_))
    bb = [b for b in dd["blocks"] if b["name"] == "position"][-1]
    CC = {cc["name"]: np.asarray(cc["value"], float) for cc in bb["children"]}
    xx = CC["x"]
    m = np.round(xx / 150e-6).astype(int) == 0
    ax.hist(xx[m] * 1e6, bins=np.arange(-75, 76, 2.5), histtype="step", color=c,
            label=f"{hole} $\\mu$m: $\\sigma$={xx[m].std()*1e6:.1f} $\\mu$m")
ax.set(xlabel="x [$\\mu$m] (central hole)", ylabel="particles",
       title="one beamlet = hole $\\oplus$ divergence")
ax.legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig3-pepperpot.png"))
plt.close(fig)

# --- fig 4: pixel-size study
pix = [2.5, 5.0, 10.0]
T20 = [R["pepperpot"][k]["T"] * 100 for k in ("pp20_2p5um", "pp20_5um", "pp20_10um")]
E20 = [R["pepperpot"][k]["eps_fit"] * 1e6 for k in ("pp20_2p5um", "pp20_5um", "pp20_10um")]
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
ax[0].axhline(100 * np.pi * (20e-6) ** 2 / 4 / (150e-6) ** 2, color="0.5", ls="--",
              lw=.9, label="analytic $\\pi d^2/4p^2$")
ax[0].axhline(100 * np.pi * (50e-6) ** 2 / 4 / (150e-6) ** 2, color="0.5", ls=":", lw=.9)
ax[0].plot(pix, T20, "ko-", label="20 $\\mu$m holes")
ax[0].plot([5.0], [R["pepperpot"]["pp50_5um"]["T"] * 100], "C0s", label="50 $\\mu$m holes")
ax[0].set(xlabel="mask pixel size [$\\mu$m]", ylabel="transmission [%]",
          title="transmission is a direct area measurement", xticks=pix,
          xticklabels=["2.5", "5", "10"])
ax[0].legend(fontsize=7)
ax[1].axhline(0, color="0.5", lw=.9)
ax[1].plot(pix, [100 * (e / 4.0 - 1) for e in E20], "ko-", label="20 $\\mu$m holes")
ax[1].plot([5.0], [100 * (R["pepperpot"]["pp50_5um"]["eps_fit"] * 1e6 / 4.0 - 1)], "C0s",
           label="50 $\\mu$m holes")
ax[1].axhline(20, color="r", ls="--", lw=.8)
ax[1].axhline(-20, color="r", ls="--", lw=.8, label="$\\pm$20 % tolerance")
ax[1].set(xlabel="mask pixel size [$\\mu$m]",
          ylabel="$\\epsilon_n$ bias [%]", title="emittance is robust to pixelation",
          xticks=pix, xticklabels=["2.5", "5", "10"])
ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig4-pixels.png"))
plt.close(fig)

print("\nwrote", FIG)
for k, v in R["pepperpot"].items():
    print(k, "T=%.4f sx_fit=%.1f um eps_fit=%.3f um.mrad bias=%+.1f%% sxp=%.2f urad" %
          (v["T"], v["sx_fit"] * 1e6, v["eps_fit"] * 1e6, 100 * (v["eps_fit"] / 4e-6 - 1),
           v["sxp_pp"] * 1e6))
