"""Print the numbers quoted in REPORT.md section 1 from the GPT output files.

  python 06-cl-analyse.py field  cl_n40.gdf cl_n80.gdf cl_n160.gdf
  python 06-cl-analyse.py flux   b_n40.gdf [b_n80.gdf ...]
  python 06-cl-analyse.py fig    out.png  b_n40.gdf cl_n40.gdf cl_n80.gdf cl_n160.gdf

`field` prints E(z) against E_CL(z) and the global gate  integral E_z dz = -V.
`flux`  prints the current through fixed planes and  sum q v_z / 2h  and the
        transmitted / reflected particle counts; T_em = 3d/v_a = 90.685 ps.
`fig`   writes the two-panel figure.
"""
import sys
import numpy as np
import easygdf

C = 2.99792458e8
V, D = 70.0, 0.15e-3
K = 4 * V / (3 * D)                  # E_CL = -K (z/d)^(1/3)
T_EM = 9.0685e-11
I_CL = 3.0539
# the shipped distribution is a 3.0 mm square (see mkcl.py in run.sh):
# A_SIM = (6.0e-3)^2, while I_CL above is for the real 0.50 cm^2 cathode.
A_SIM = 3.6e-5
A_REAL = 5.027e-5
PLANES = [30e-6, 50e-6, 75e-6, 100e-6, 125e-6, 145e-6]
ZS = [1e-6, 2e-6, 3e-6, 5e-6, 8e-6, 12e-6, 20e-6, 40e-6, 75e-6, 120e-6, 145e-6]


def frames(fn):
    """Yield (t, columns) for every `time` block in a GPT output file."""
    blob = easygdf.load(fn)
    for b in blob["blocks"]:
        if b["name"] != "time" or not b.get("children"):
            continue
        yield b["value"], {c["name"]: np.asarray(c["value"]) for c in b["children"]}


def last_frame(fn):
    t, ch = None, None
    for t, ch in frames(fn):
        pass
    return t, ch


def cmd_field(files):
    print(f"E_CL(z) = -(4V/3d)(z/d)^(1/3) = {K:.0f} (z/d)^(1/3) V/m,  V={V:g}, d={D:g}")
    hdr = f"{'z[um]':>7} {'E_CL':>9}"
    for f in files:
        hdr += f" {f.split('/')[-1][:12]:>13}"
    print(hdr + "   [kV/m]")
    cols = []
    for f in files:
        _, ch = last_frame(f)
        cols.append((ch["z"], ch["fEz"]))
    if not cols:
        return
    zz = cols[0][0]
    idx = np.argsort(zz)
    print("integral of fEz over the gap: " + ", ".join(
        f"{np.trapezoid(fz[np.argsort(z)], z[np.argsort(z)]):+.2f} V" for z, fz in cols)
        + f"   (exact {-V:+.0f} V)")
    for zc in ZS:
        row = f"{zc*1e6:7.1f} {-K*(zc/D)**(1/3)/1e3:9.1f}"
        for z, fz in cols:
            w = np.abs(z - zc) < min(5e-6, max(1e-6, zc))   # fixed-width bin
            row += f" {fz[w].mean()/1e3:13.1f}" if w.sum() >= 3 else f" {'-':>13}"
        print(row)
    print("\nerror [%] vs E_CL:")
    for zc in ZS:
        row = f"{zc*1e6:7.1f} {'':9}"
        for z, fz in cols:
            w = np.abs(z - zc) < min(5e-6, max(1e-6, zc))
            row += (f" {100*(fz[w].mean()+K*(zc/D)**(1/3))/abs(-K*(zc/D)**(1/3)):12.1f}"
                    if w.sum() >= 3 else f" {'-':>12}")
        print(row)


def cmd_flux(files):
    print(f"I_CL = {I_CL:.4f} A,  T_em = {T_EM:.5e} s,  "
          f"flux estimator I(z) = sum q v_z / (2h),  h = 5 um")
    head = "".join(f"{p*1e6:7.0f}" for p in PLANES)
    print(f"{'file':>14} {'t/T_em':>7} {'N':>5} {'N>gap':>6} {'N(z<0)':>7}{head}   [A, sign of q]")
    for f in files:
        for t, ch in frames(f):
            if t > 0.30 * T_EM:
                break
            z, gbz = ch["z"], ch["Bz"]
            v = C * gbz / np.sqrt(1 + gbz ** 2)
            q = ch["q"] * ch["nmacro"]
            fl = ""
            vals = []
            for p in PLANES:
                w = np.abs(z - p) < 5e-6
                v_ = abs((q[w] * v[w]).sum() / 1e-5)
                vals.append(v_)
                fl += f"{v_:7.2f}"
            print(f"{f.split('/')[-1][:14]:>14} {t/T_EM:7.3f} {len(z):5d} "
                  f"{(z > D).sum():6d} {(z < 0).sum():7d}{fl}")
            m, e = np.mean(vals), np.std(vals)
            icl_sq = I_CL * A_SIM / A_REAL
            print(f"{'':>14} mean {m:.3f} +- {e:.3f} A on A={A_SIM:.2e} m^2"
                  f"  vs I_CL(same area) = {icl_sq:.3f} A"
                  f"  ({100*(m-icl_sq)/icl_sq:+.1f} %)")
            print(f"{'':>14} scaled to the real {A_REAL:.3e} m^2 cathode:"
                  f" {m*A_REAL/A_SIM:.3f} A vs {I_CL:.3f} A"
                  f"  ({100*(m*A_REAL/A_SIM-I_CL)/I_CL:+.1f} %)")
    print("\nlast frame of each file:")
    for f in files:
        _, ch = last_frame(f)
        z = ch["z"]
        print(f"  {f.split('/')[-1][:14]:>14}  N={len(z):5d}  N(z>gap)={int((z > D).sum()):5d}"
              f"  0<=z<=gap: {int(((z >= 0) & (z <= D)).sum()):4d}  z<0: {int((z < 0).sum()):3d}")


def cmd_fig(out, files):
    """files = [flux_source, field_source_1, ...]."""
    flux_file, files = files[0], files[1:]
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    zg = np.linspace(1e-7, D, 400)
    ax[0].plot(zg * 1e6, -K * (zg / D) ** (1 / 3) / 1e3, "k-", lw=1.8,
               label=r"$E_{CL}=-(4V/3d)(z/d)^{1/3}$")
    ax[0].axhline(-V / D / 1e3, color="0.55", ls="--", lw=1.2, label="ballistic $-V/d$")
    edges = np.linspace(0, D, 31)
    ctr = 0.5 * (edges[1:] + edges[:-1])
    for f, c in zip(files, ["C0", "C1", "C3"]):
        _, ch = last_frame(f)
        z, fz = ch["z"], ch["fEz"]
        ok = np.abs(fz + V / D) > 1          # drop particles outside the solved box
        z, fz = z[ok], fz[ok]
        ib = np.digitize(z, edges) - 1
        m = np.array([fz[ib == k].mean() if (ib == k).sum() >= 10 else np.nan
                      for k in range(len(ctr))])
        n = f.split("_n")[-1].split(".")[0]
        ax[0].plot(ctr * 1e6, m / 1e3, "o-", ms=3, lw=1.1, color=c,
                   label=f"GPT, nzb = {n}")
    ax[0].set_xlabel("z [µm]")
    ax[0].set_ylabel("$E_z$ [kV/m] (bin mean)")
    ax[0].set_title("(a) field of a prescribed CL column")
    ax[0].set_xlim(0, 150)
    ax[0].legend(fontsize=7, loc="lower left")
    ax[0].grid(alpha=0.3)

    ch = next(ch for t, ch in frames(flux_file) if t >= 0.25 * T_EM)
    z, gbz = ch["z"], ch["Bz"]
    q = ch["q"] * ch["nmacro"]
    v = C * gbz / np.sqrt(1 + gbz ** 2)
    zp = np.linspace(10e-6, 145e-6, 40)
    # the deck's square is 3.0 mm (A = 3.6e-5 m^2); scale J to the real cathode
    area_ratio = 5.027e-5 / 3.6e-5
    iv = [area_ratio * np.abs((q[np.abs(z - p) < 5e-6] * v[np.abs(z - p) < 5e-6]).sum() / 1e-5)
          for p in zp]
    ax[1].plot(zp * 1e6, iv, "o-", ms=3, lw=1)
    i0 = np.mean(iv)
    ax[1].axhline(I_CL, color="k", ls="--", lw=1.4,
                  label=r"$I_{CL}$ = 3.05 A (real 0.50 cm$^2$)")
    ax[1].axhline(i0, color="C3", ls=":", lw=1.2,
                  label=f"mean of the run = {i0:.2f} A")
    ax[1].set_xlabel("z [µm]")
    ax[1].set_ylabel("I(z) [A]")
    ax[1].set_title("(b) flux through planes, t = 0.25 $T_{em}$ (evolution run)")
    ax[1].set_ylim(0, 1.25 * I_CL)
    ax[1].legend(fontsize=8)
    ax[1].grid(alpha=0.3)
    fig.suptitle("grid-triode S0: GPT vs the Child–Langmuir solution (70 V, d = 0.15 mm)", fontsize=10)
    fig.tight_layout()
    fig.savefig(out, dpi=140)
    print("wrote", out)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    {"field": cmd_field, "flux": cmd_flux}.get(sys.argv[1], lambda *a: None)(sys.argv[2:])
    if sys.argv[1] == "fig":
        cmd_fig(sys.argv[2], sys.argv[3:])
