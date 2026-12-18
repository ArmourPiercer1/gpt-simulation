"""Moment / emittance statistics from a GPT .gdf, computed with explicit weights.

Usage:  python stats.py out.gdf [group]      group = position|time|last (default last)
Prints one line per output block plus the fields gdfa would give, so a run can be
cross-checked against `gdfa ... nemixrms`.

Emittance definition (matches gdfa nemixrms):
    eps_x = sqrt(<x^2><GBx^2> - <x GBx>^2),  GBx = G*Bx = gamma*beta_x,
nmacro-weighted, with nmacro -> 1 when all weights are zero (Qtot = 0).
"""
import sys
import numpy as np
import easygdf


def blocks(path):
    return easygdf.load(path)["blocks"]


def get(b, name):
    for c in b["children"]:
        if c["name"] == name:
            return np.asarray(c["value"], dtype=float)
    return None


def moments(b):
    x, y = get(b, "x"), get(b, "y")
    Bx, By, G = get(b, "Bx"), get(b, "By"), get(b, "G")
    w = get(b, "nmacro")
    if w is None or not np.any(w > 0):
        w = np.ones_like(x)
    w = w / w.sum()
    GBx, GBy = G * Bx, G * By

    def mom(a):
        m = np.sum(w * a)
        return m, np.sqrt(np.sum(w * (a - m) ** 2))

    def eps(a, ap):
        ma, mb = np.sum(w * a), np.sum(w * ap)
        va = np.sum(w * (a - ma) ** 2)
        vb = np.sum(w * (ap - mb) ** 2)
        cov = np.sum(w * (a - ma) * (ap - mb))
        return np.sqrt(max(va * vb - cov * cov, 0.0))

    _, sx = mom(x)
    _, sy = mom(y)
    _, sBx = mom(Bx)
    _, sBy = mom(By)
    ex, ey = eps(x, GBx), eps(y, GBy)
    out = dict(n=len(x), x=sx, y=sy, Bx=sBx, By=sBy, ex=ex, ey=ey,
               exn=ex, eyn=ey, G=np.sum(w * G))
    # 90 / 100 % emittance of the 4-D trace space, projected on x
    for frac, tag in ((0.90, "e90"), (1.00, "e100")):
        # fraction of the beam carrying `frac` of the weight, smallest radius first
        r = np.sqrt((x - np.sum(w * x)) ** 2 / sx ** 2 +
                    (GBx - np.sum(w * GBx)) ** 2 / np.sum(w * (GBx - np.sum(w * GBx)) ** 2))
        idx = np.argsort(r)
        cw = np.cumsum(w[idx])
        k = np.searchsorted(cw, frac) + 1
        sel = np.zeros_like(w, dtype=bool)
        sel[idx[:k]] = True
        ww = w * sel
        ww = ww / ww.sum()
        ma, mb = np.sum(ww * x), np.sum(ww * GBx)
        out[tag] = np.sqrt(abs(np.sum(ww * x * GBx) - ma * mb))
    return out


def main():
    path = sys.argv[1]
    want = sys.argv[2] if len(sys.argv) > 2 else "last"
    bs = [b for b in blocks(path) if b["name"] in ("position", "time")]
    if want in ("position", "time"):
        bs = [b for b in bs if b["name"] == want]
    if want == "last":
        bs = [bs[-1]]
    print(f"{'block':9s} {'coord':>10s} {'n':>7s} {'stdx':>10s} {'stdy':>10s} "
          f"{'stdBx':>10s} {'nemix':>10s} {'nemiyrms':>10s} {'nemix90':>10s} {'nemix100':>10s}")
    for b in bs:
        m = moments(b)
        print(f"{b['name']:9s} {b['value']:10.4g} {m['n']:7d} {m['x']:10.3e} {m['y']:10.3e} "
              f"{m['Bx']:10.3e} {m['exn']:10.3e} {m['eyn']:10.3e} {m['e90']:10.3e} {m['e100']:10.3e}")
    return bs


if __name__ == "__main__":
    main()
