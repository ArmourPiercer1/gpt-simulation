"""Pepper-pot reconstruction library (see pp_recon.py for the CLI).

The mask sits at the beam waist, so M = 1 and each hole images to itself; the
pattern at the screen is the mask grid convolved with the local divergence.
Only the pattern is used -- never the tracked angles.
"""
import numpy as np
import easygdf
from scipy.stats import norm
from scipy.optimize import curve_fit


def trunc_factor(tau):
    """sigma_measured/sigma_true for a Gaussian clipped at +-tau sigma."""
    return np.sqrt(max(1 - 2 * tau * norm.pdf(tau) / (2 * norm.cdf(tau) - 1), 1e-12))


def recon(f, hole_um=20.0, pitch_um=150.0, emit_in=4e-6):
    pitch = pitch_um * 1e-6
    rho = hole_um * 1e-6 / 2.0
    hole_var = rho ** 2 / 4.0

    d = easygdf.load(f)
    blk = [b for b in d["blocks"] if b["name"] == "position"][-1]
    C = {c["name"]: np.asarray(c["value"], float) for c in blk["children"]}
    L2 = blk["value"]
    G = C["G"]
    gam = G.mean()
    x, y, Bx, By = C["x"], C["y"], C["Bx"], C["By"]     # Bx = vx/c = the angle

    xm, ym = x - Bx * L2, y - By * L2
    sx_t, sxp_t = xm.std(), Bx.std()
    cov_t = np.cov(xm, Bx)[0, 1]
    emit_t = gam * np.sqrt(max(sx_t ** 2 * sxp_t ** 2 - cov_t ** 2, 0))

    i = np.round(x / pitch).astype(int)
    j = np.round(y / pitch).astype(int)
    key = i * 10000 + j
    o = np.argsort(key)
    key, x, y = key[o], x[o], y[o]
    uk, start = np.unique(key, return_index=True)
    end = np.append(start[1:], len(key))
    nn = (end - start).astype(float)
    vx = np.array([x[a:b].var() for a, b in zip(start, end)])
    vy = np.array([y[a:b].var() for a, b in zip(start, end)])
    mx = np.array([x[a:b].mean() for a, b in zip(start, end)])
    ux = (uk // 10000) * pitch
    uy = (uk % 10000) * pitch
    w = nn / nn.sum()

    def gauss_fit(u, wt):
        sel = np.abs(u) > 0
        b, _ = curve_fit(lambda t, A, s: A * np.exp(-t ** 2 / (2 * s ** 2)),
                         u[sel], wt[sel],
                         p0=[wt.max(), np.sqrt((wt * u ** 2).sum() / wt.sum())])
        return abs(b[1])

    sx_rms = np.sqrt((w * ux ** 2).sum())
    sx_fit = gauss_fit(ux, nn)
    mb_vx = (nn * vx).sum() / nn.sum()
    s_meas = np.sqrt(mb_vx)
    tau = pitch / 2 / s_meas
    cfac = trunc_factor(tau)
    sxp_pp = np.sqrt(max((s_meas / cfac) ** 2 - hole_var, 0)) / L2
    sx = (np.polyfit(ux, mx, 1)[0] - 1.0) * sx_fit ** 2 / L2
    eps_fit = gam * sx_fit * sxp_pp
    return dict(T=len(x) / 1.5e6, n=len(x), n_beam=len(uk),
                sx_rms=sx_rms, sx_fit=sx_fit, sx_exact=sx_t,
                sxp_pp=sxp_pp, sxp_exact=sxp_t, sxp_ratio=sxp_pp / sxp_t,
                beamlet_sigma=s_meas, tau=tau, hole_sigma=np.sqrt(hole_var),
                cov_pp=sx, cov_exact=cov_t,
                eps_rms=gam * sx_rms * sxp_pp, eps_fit=eps_fit,
                eps_fit_cov=gam * np.sqrt(max(sx_fit ** 2 * sxp_pp ** 2 - sx ** 2, 0)),
                eps_exact=emit_t, eps_in=emit_in)
