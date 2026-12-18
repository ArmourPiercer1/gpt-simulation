"""Field-error metrics for the uniform-cylinder decks, from the fE probe in a mid-plane slab."""
import numpy as np, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # case root
sys.path.insert(0, os.path.join(BASE,'scripts'))
from gdfload import frames, Er_direct

A = 5e-3
# Reference = exact E_r of the uniform finite cylinder (analytic.py, direct quadrature).
# The REPORT used a 128-line GPT run as the reference; the two agree to ~0.1 %, and the
# quadrature version needs no extra run.
import analytic
_RHO = 1.8208e-4

def ref_Er(r):
    r = np.atleast_1d(np.asarray(r, float))
    return np.array([analytic.E_cylinder(float(x), 0.0, A=A, H=10e-3, rho=_RHO, nz=120, nr=60)[0] for x in r])

def slab(f, half=1e-3):
    return np.abs(f['z']) < half

def metrics(path, half=1e-3):
    fr = frames(path)
    f = fr[0]
    r = np.hypot(f['x'], f['y'])
    m = slab(f, half)
    er = Er_direct(f)
    r, er = r[m], er[m]
    out = {'n': int(m.sum())}
    # slope over 0.5..2.5 mm, same fit on the reference
    b = (r > 0.5e-3) & (r < 2.5e-3)
    s_meas = np.sum(er[b]*r[b])/np.sum(r[b]**2)
    rr = np.linspace(0.5e-3, 2.5e-3, 200)
    s_ref = np.sum(ref_Er(rr)*rr)/np.sum(rr**2)
    out['slope_meas'] = s_meas; out['slope_ref'] = s_ref
    out['slope_err_pct'] = 100*(s_meas/s_ref - 1)
    # point values at r/a = 0.3, 0.9 (band means)
    for frac, key in [(0.3, 'e30'), (0.9, 'e90')]:
        lo, hi = (frac-0.03)*A, (frac+0.03)*A
        bb = (r > lo) & (r < hi)
        out[key+'_meas'] = float(er[bb].mean()) if bb.any() else float('nan')
        out[key+'_ref'] = float(ref_Er(np.linspace(lo, hi, 50)).mean())
        out[key+'_err_pct'] = 100*(out[key+'_meas']/out[key+'_ref'] - 1)
    # outside: 1.5a
    lo, hi = 1.45*A, 1.55*A
    bb = (r > lo) & (r < hi)
    out['e150_meas'] = float(er[bb].mean()) if bb.any() else float('nan')
    out['e150_ref'] = float(ref_Er(np.linspace(lo, hi, 50)).mean())
    out['e150_err_pct'] = 100*(out['e150_meas']/out['e150_ref'] - 1)
    # infinite-cylinder comparison (the brief's analytic form)
    out['slope_inf'] = 1.028176e7
    out['e90_inf'] = 5.140880e4
    return out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = metrics(p)
        print(p.split('/')[-1], ' '.join('%s=%.4g'%(k,v) for k,v in d.items()))
