"""dG -> dE per screen plane, with the true Lagrangian bunch coordinate.
   All particles are on the same curve (sigma_x=100um, no divergence), so the
   position at a plane cannot label the slice; the ID column can.  xi0 is taken
   from the first screen (upstream drift, still cold and un-chirped)."""
import sys, os
_HERE = os.path.dirname(os.path.abspath(__file__))
for cand in (os.environ.get('GPT_ANALYZE_SCRIPTS'),
             os.path.join(_HERE, '../../../../gpt-analyze/scripts')):
    if cand and os.path.isdir(cand):
        sys.path.insert(0, cand)
        break
import gpt_read, numpy as np
MEV = 0.51099895
C = 2.99792458e8

def load(path):
    d = gpt_read.read(path)
    ref = d['screens'][0]
    xi0 = -C*(ref['t'] - np.median(ref['t']))
    idmap = dict(zip(ref['ID'].astype(int), xi0))
    rows = []
    for zp, g in zip(d['position'], d['screens']):
        ID = g['ID'].astype(int)
        xi = np.array([idmap.get(i, np.nan) for i in ID])
        m = np.isfinite(xi)
        dg, xi = g['dG'][m], xi[m]
        s = np.sqrt(1-1/g['G'][m].mean()**2)*C*g['t'][m].mean()
        cen = np.abs(xi) < 0.2*1e-4
        head = xi > 1.5e-4
        tail = xi < -1.5e-4
        rows.append(dict(z=float(zp), s=float(s), n=int(m.sum()),
                         dG=float(dg.mean()), sd=float(dg.std()),
                         cen=float(dg[cen].mean()), head=float(dg[head].mean()),
                         tail=float(dg[tail].mean()), xi=xi, dGv=dg))
    return rows

def slopes(rows, key='dG'):
    return [(0.5*(a['s']+b['s']), (b[key]-a[key])/(b['s']-a['s']))
            for a, b in zip(rows, rows[1:]) if b['s'] > a['s']+1e-6]


if __name__ == '__main__':
    for f in sys.argv[1:]:
        S = load(f)
        print(f"\n## {f}\n{'z':>8} {'s[m]':>6} {'N':>6} {'<dG>':>11} "
              f"{'dE[MeV]':>9} {'cen dE':>8} {'head dE':>8} {'tail dE':>8}")
        for r in S:
            print(f"{r['z']:8.4f} {r['s']:6.3f} {r['n']:6d} {r['dG']:+11.4e} "
                  f"{r['dG']*MEV:+9.4f} {r['cen']*MEV:+8.4f} {r['head']*MEV:+8.4f} "
                  f"{r['tail']*MEV:+8.4f}")
        sl = slopes(S)
        print("  local <dE>' [MeV/m]:", [f"{a*MEV:+.3f}" for s, a in sl if 0 < s < 2.05])
