#!/usr/bin/env python3
"""Matched space-charge envelope model for the stage-3 periodic-FODO benchmark.

Physics model
-------------
A uniform-density 3-D ellipsoid bunch (GPT ``setellipse``), whose rms transverse
sizes obey the exact KV/uniform-ellipsoid envelope equations

    sx'' + kx*sx - ex^2/sx^3 - 2*Kb*Nx/(5*sy) = 0
    sy'' + ky*sy - ey^2/sy^3 - 2*Kb*Ny/(5*sx) = 0

in the smooth-focusing-free, hard-edge FODO lattice.  The factor 5 = (a/sx)^2
comes from the rms size of a uniform ellipsoid (a = sqrt(5)*sx), and Nx, Ny are
the ellipsoid depolarization factors for (a,b,c) = sqrt(5)*(sx,sy,sz).  In the
long-bunch limit Nx -> sy/(sx+sy) and the equations reduce to the familiar
Kb/(2*(sx+sy)) form, reduced by the finite-length factor 4/5 * (Nx*(sx+sy)/sy).

The matched (periodic) solution is found with a least-squares shoot over one
lattice period; the depressed tunes come from the 4x4 variational monodromy.

This file is deliberately self-contained (numpy + scipy only) and also carries
the GDF post-processing used by decks/run.sh:
  --design            print the matched launch variables as GPT deck overrides
  --analyze FILE=LABEL ...   per-period sigma/emittance table + comparison
"""
import argparse, json, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

# ---------------------------------------------------------------- constants
MP = 1.67262192369e-27
C = 2.99792458e8
QE = 1.602176634e-19
EPS0 = 8.8541878128e-12
GAMMA = 1.0 + 6.7e6*QE/(MP*C**2)
BETA = np.sqrt(1.0 - 1.0/GAMMA**2)
BG = BETA*GAMMA
I0 = 4*np.pi*EPS0*MP*C**3/QE
CURRENT = 0.075
KB = 2*CURRENT/(I0*BG**3)          # 2.793e-6 m
BRHO = BG*MP*C/QE                  # 0.3747 T m
SIGZ = 12e-3

# ---------------------------------------------------------------- lattice
NPER = 6
PERIOD = 0.84
LQ = 0.10
G = 10.0
F_CENTER = 0.05
D_CENTER = 0.47

def segments(g=G, lq=LQ):
    """(s0, s1, kx, ky) with k>0 focusing in that plane (protons, q=+e)."""
    f = F_CENTER
    d = D_CENTER
    k = g/BRHO
    return [(0.0, f-lq/2, 0.0, 0.0),
            (f-lq/2, f+lq/2, k, -k),
            (f+lq/2, d-lq/2, 0.0, 0.0),
            (d-lq/2, d+lq/2, -k, k),
            (d+lq/2, PERIOD, 0.0, 0.0)]

def _k_at(s, segs):
    for z0, z1, kx, ky in segs:
        if z0 - 1e-12 <= s < z1 - 1e-12:
            return kx, ky
    return 0.0, 0.0

def hard_edge_matrix(s, g=G):
    """2x2 transfer matrix from 0 to s (x plane); y plane by flipping k sign."""
    M = np.eye(2)
    n = int(np.floor(s/PERIOD + 1e-12))
    rem = s - n*PERIOD
    for _ in range(n):
        for z0, z1, kx, ky in segments(g):
            M = _mat(kx, z1-z0) @ M
    for z0, z1, kx, ky in segments(g):
        a, b = z0, min(z1, rem)
        if b <= a:
            continue
        M = _mat(kx, b-a) @ M
        if b >= rem:
            break
    return M

def _mat(k, L):
    if k == 0:
        return np.array([[1.0, L], [0.0, 1.0]])
    kk = np.sqrt(abs(k))
    if k > 0:
        return np.array([[np.cos(kk*L), np.sin(kk*L)/kk],
                         [-kk*np.sin(kk*L), np.cos(kk*L)]])
    return np.array([[np.cosh(kk*L), np.sinh(kk*L)/kk],
                     [kk*np.sinh(kk*L), np.cosh(kk*L)]])

def zero_current_tune(g=G):
    M = hard_edge_matrix(PERIOD, g)
    return np.degrees(np.arccos(max(-1.0, min(1.0, (M[0, 0]+M[1, 1])/2))))

# ---------------------------------------------------- ellipsoid depolarization
def depol(a, b, c):
    """Nx, Ny, Nz for a uniform ellipsoid with semi-axes a,b,c (a,b,c > 0).

    Nx = (a*b*c/2) * int_0^inf dv / ((a^2+v)^1.5 (b^2+v)^0.5 (c^2+v)^0.5)
    evaluated on a log grid in v (robust, vectorised, no scipy.quad).
    """
    A, B, Cc = a/c, b/c, 1.0
    lnv = np.linspace(np.log(1e-16), np.log(1e4), 400001)
    v = np.exp(lnv)
    f = (A*B/2.0)/((A*A+v)**1.5*(B*B+v)**0.5*(Cc*Cc+v)**0.5)
    Nx = np.trapezoid(f*v, lnv)          # dv = v dlnv
    g = (A*B/2.0)/((A*A+v)**0.5*(B*B+v)**1.5*(Cc*Cc+v)**0.5)
    Ny = np.trapezoid(g*v, lnv)
    # Nz = (A*B/2) int dv/((A2+v)^.5 (B2+v)^.5 (1+v)^1.5)
    h = (A*B/2.0)/((A*A+v)**0.5*(B*B+v)**0.5*(Cc*Cc+v)**1.5)
    Nz = np.trapezoid(h*v, lnv)
    return Nx, Ny, Nz

# ---------------------------------------------------------------- envelope ODE
class Model:
    def __init__(self, ex, ey, g=G, sz=SIGZ, npts=400001):
        self.ex, self.ey, self.g, self.sz = ex, ey, g, sz
        self.segs = segments(g)
        self.fx = self.fy = 1.0     # finite-length factors, set by calibrate()

    def calibrate(self, sx, sy, iters=4):
        """Iterate the constant finite-length factor f at the matched sizes."""
        for _ in range(iters):
            a, b, c = np.sqrt(5)*sx, np.sqrt(5)*sy, np.sqrt(5)*self.sz
            Nx, Ny, _ = depol(a, b, c)
            self.fx = Nx*(sx+sy)/sy
            self.fy = Ny*(sx+sy)/sx
            sx, sy = self._solve()[0], self._solve()[2]
        return self

    # SC term: 2*Kb*f/(5*(sx+sy)), i.e. the ellipsoid coefficient
    def _rhs(self, s, y):
        sx, sxp, sy, syp = y
        kx, ky = _k_at(s % PERIOD, self.segs)
        S = sx + sy
        sc = 2*KB/(5*S)
        return [sxp,
                -kx*sx + self.ex**2/sx**3 + self.fx*sc,
                syp,
                -ky*sy + self.ey**2/sy**3 + self.fy*sc]

    def prop(self, y0, s=PERIOD):
        return solve_ivp(self._rhs, [0, s], y0, rtol=1e-11, atol=1e-13,
                         method='DOP853').y[:, -1]

    def _solve(self):
        # zero-current matched guess, then shoot
        M = hard_edge_matrix(PERIOD, self.g)
        mu = np.arccos(max(-1.0, min(1.0, (M[0, 0]+M[1, 1])/2)))
        bx = M[0, 1]/np.sin(mu)
        ax = (M[0, 0]-M[1, 1])/(2*np.sin(mu))
        y0 = np.array([np.sqrt(bx*self.ex), -ax*np.sqrt(self.ex/bx),
                       np.sqrt(bx*self.ey), -ax*np.sqrt(self.ey/bx)])
        r = least_squares(lambda z: self.prop(z)-z, y0,
                          bounds=([1e-5, -10, 1e-5, -10], [0.05, 10, 0.05, 10]),
                          xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=400)
        if not np.allclose(r.fun, 0, atol=1e-9):
            raise RuntimeError('matched solve did not converge: %s' % r.fun)
        return r.x

    def matched(self):
        y = self._solve()
        self.calibrate(y[0], y[2])          # sets fx, fy
        y = self._solve()
        self.calibrate(y[0], y[2])
        y = self._solve()
        return y

    def orbit(self, y0, s_arr):
        """sigma(s) on a grid by dense integration of the ODE."""
        sol = solve_ivp(self._rhs, [0, s_arr[-1]], y0, t_eval=s_arr,
                        rtol=1e-11, atol=1e-13, method='DOP853')
        return sol.y.T

    def monodromy(self, y0):
        """4x4 variational monodromy about the matched orbit."""
        segs = self.segs
        ex, ey = self.ex, self.ey
        fx, fy = self.fx, self.fy
        def rhs(s, Y):
            sx, sxp, sy, syp = Y[:4]
            D = Y[4:].reshape(4, 4)
            kx, ky = _k_at(s % PERIOD, segs)
            S = sx + sy
            sc = 2*KB/(5*S)
            dsx = -2*KB*fx/(5*S**2)
            dsy = -2*KB*fy/(5*S**2)
            fxs = -kx*sx + ex**2/sx**3 + fx*sc
            fys = -ky*sy + ey**2/sy**3 + fy*sc
            A = np.array([
                [0.0, 1.0, 0.0, 0.0],
                [-kx - 3*ex**2/sx**4 + dsx, 0.0, dsy, 0.0],
                [0.0, 0.0, 0.0, 1.0],
                [dsx, 0.0, -ky - 3*ey**2/sy**4 + dsy, 0.0]])
            return np.concatenate([[sxp, fxs, syp, fys], (A@D).ravel()])
        Y0 = np.concatenate([y0, np.eye(4).ravel()])
        Y = solve_ivp(rhs, [0, PERIOD], Y0, rtol=1e-12, atol=1e-13,
                      method='DOP853').y[:, -1]
        return Y[4:].reshape(4, 4)

    def tunes(self, y0):
        """Betatron tunes of the matched beam (single-particle map in the linearised
        matched SC field) and the envelope-mode angles from the variational map."""
        # k_eff(s) = k(s) - C(s), C_x = SC coefficient of the matched ellipsoid
        ex, ey, fx, fy = self.ex, self.ey, self.fx, self.fy
        segs = self.segs
        def rhs(s, Y):
            sx, sxp, sy, syp = Y[:4]
            D = Y[4:].reshape(4, 4)
            kx, ky = _k_at(s % PERIOD, segs)
            S = sx + sy
            Cx = 2*KB*fx/(5*S)/sx
            Cy = 2*KB*fy/(5*S)/sy
            fxs = -kx*sx + ex**2/sx**3 + 2*KB*fx/(5*S)
            fys = -ky*sy + ey**2/sy**3 + 2*KB*fy/(5*S)
            # single-particle map in the matched SC field (x''=-(k-C)x)
            A2 = np.array([[0.0, 1.0], [-(kx - Cx), 0.0]])
            A3 = np.array([[0.0, 1.0], [-(ky - Cy), 0.0]])
            dX = A2 @ D[0:2, 0:2]
            dY = A3 @ D[2:4, 2:4]
            D2 = np.zeros((4, 4)); D2[0:2, 0:2] = dX; D2[2:4, 2:4] = dY
            return np.concatenate([[sxp, fxs, syp, fys], D2.ravel()])
        Y0 = np.concatenate([y0, np.eye(4).ravel()])
        Y = solve_ivp(rhs, [0, PERIOD], Y0, rtol=1e-12, atol=1e-13,
                      method='DOP853').y[:, -1]
        D = Y[4:].reshape(4, 4)
        def phase(M):
            tr = (M[0, 0] + M[1, 1])/2.0
            return float(np.degrees(np.arccos(max(-1.0, min(1.0, tr)))))
        mux, muy = phase(D[0:2, 0:2]), phase(D[2:4, 2:4])
        # envelope-mode angles (eigenvalues of the full variational monodromy / 2)
        M = self.monodromy(y0)
        ev = np.linalg.eigvals(M)
        ang = np.sort(np.abs(np.degrees(np.angle(ev))))
        ang = np.unique(np.round(ang[ang > 1e-6], 4))[:2]
        return dict(mu_x=mux, mu_y=muy,
                    mu_env_x=float(ang[0]) if len(ang) > 0 else 0.0,
                    mu_env_y=float(ang[1]) if len(ang) > 1 else 0.0,
                    monodromy_max_eig=float(np.max(np.abs(ev))))


def design(epsx, epsy, sz=SIGZ, g=G):
    m = Model(epsx, epsy, g, sz)
    y = m.matched()
    sx, sxp, sy, syp = y
    n = depol(np.sqrt(5)*sx, np.sqrt(5)*sy, np.sqrt(5)*sz)
    out = dict(gamma=GAMMA, beta=BETA, betagamma=BG, Brho=BRHO, Kb=KB,
               G=g, Lq=LQ, Period=PERIOD, nper=NPER,
               epsx=epsx, epsy=epsy, sigz=sz,
               sx=sx, sy=sy, sx_p=sxp, sy_p=syp,
               alphax=-sxp*sx/epsx, alphay=-syp*sy/epsy,
               a=np.sqrt(5)*sx, b=np.sqrt(5)*sy, c=np.sqrt(5)*sz,
               Qtot=(4.0/3.0)*(CURRENT/(BETA*C))*np.sqrt(5)*sz,
               Nx=n[0], Ny=n[1], Nz=n[2], fx=m.fx, fy=m.fy,
               mu0=zero_current_tune(g))
    out['divx'] = -BG*out['alphax']*epsx/sx**2
    out['divy'] = -BG*out['alphay']*epsy/sy**2
    out['gbx'] = BG*epsx/sx
    out['gby'] = BG*epsy/sy
    tn = m.tunes(y)
    out['mu_x'], out['mu_y'] = tn['mu_x'], tn['mu_y']
    out['mu_env_x'], out['mu_env_y'] = tn['mu_env_x']/2.0, tn['mu_env_y']/2.0
    out['monodromy_max_eig'] = tn['monodromy_max_eig']
    out['eta_x'] = out['mu_x']/out['mu0']
    out['eta_y'] = out['mu_y']/out['mu0']
    out['_model'] = m
    out['_y0'] = y
    return out

def _fmt_deck(d):
    keys = ['sx', 'sy', 'alphax', 'alphay', 'epsx', 'epsy', 'sigz', 'G', 'Qtot']
    return ' '.join('%s=%.8e' % (k, d[k]) for k in keys)


# ------------------------------------------------------------------ GDF analysis
def load_gdf(path):
    """Return dict of per-frame moments from a GPT GDF file."""
    from gdfload import frames
    f = frames(path)
    if len(f) == 0:
        raise RuntimeError('empty GDF: %s' % path)
    t = np.array([d['t'] for d in f], dtype=float)
    t -= t[0]
    x = np.array([d['x'] for d in f], dtype=float)
    y = np.array([d['y'] for d in f], dtype=float)
    bx = np.array([d['Bx'] for d in f], dtype=float)
    by = np.array([d['By'] for d in f], dtype=float)
    bz = np.array([d['Bz'] for d in f], dtype=float)
    xp = bx/bz
    yp = by/bz
    out = dict(t=t, n=x.shape[1], s=t*BETA*C,
               sx=x.std(axis=1), sy=y.std(axis=1),
               mx=x.mean(axis=1), my=y.mean(axis=1),
               ex=np.sqrt(x.var(axis=1)*xp.var(axis=1) - np.cov(x, xp)[0, 1]**2)
               if False else None)
    # rms emittance per frame (loop; frames are cheap)
    ex = np.zeros(len(f)); ey = np.zeros(len(f))
    for i in range(len(f)):
        xx, xpp = x[i], xp[i]
        ex[i] = np.sqrt(max(0.0, xx.var()*xpp.var() - np.cov(xx, xpp)[0, 1]**2))
        yy, ypp = y[i], yp[i]
        ey[i] = np.sqrt(max(0.0, yy.var()*ypp.var() - np.cov(yy, ypp)[0, 1]**2))
    out['ex'], out['ey'] = ex, ey
    out['exn'], out['eyn'] = ex*BG, ey*BG
    return out

def period_table(d, nper=6, per_frame=8):
    rows = []
    for p in range(nper + 1):
        i = p*per_frame
        if i >= len(d['t']):
            break
        rows.append(dict(period=p, s_mm=float(d['s'][i]*1e3),
                         sx_mm=float(d['sx'][i]*1e3), sy_mm=float(d['sy'][i]*1e3),
                         ex=float(d['ex'][i]), ey=float(d['ey'][i]),
                         exn=float(d['exn'][i]), eyn=float(d['eyn'][i])))
    return rows

def analyze(runs, mesh=None, outdir='.', nper=6, per_frame=8,
            epsx=2.93e-6, epsy=3.23e-6, sigz=SIGZ):
    """runs: list of (label, path).  Writes JSON + PNG figures into outdir."""
    d0 = design(epsx, epsy, sigz)
    m, y0 = d0['_model'], d0['_y0']
    s_grid = np.arange(0, nper*PERIOD + 1e-9, PERIOD/per_frame)
    orb = m.orbit(y0, s_grid)
    data = {}
    for label, path in runs:
        if not os.path.exists(path):
            print('missing %s (%s) - skipped' % (path, label))
            continue
        d = load_gdf(path)
        data[label] = (d, period_table(d, nper, per_frame))
    # comparison table
    summary = dict(design={k: v for k, v in d0.items() if not k.startswith('_')},
                   runs={}, mesh={})
    for label, (d, pt) in data.items():
        n = min(len(d['sx']), len(orb))
        devx = d['sx'][:n]/orb[:n, 0] - 1
        devy = d['sy'][:n]/orb[:n, 2] - 1
        # only compare frames where the model orbit is meaningful
        summary['runs'][label] = dict(
            n_particles=int(d['n']), n_frames=int(len(d['t'])),
            mean_abs_dev_x=float(np.mean(np.abs(devx))),
            mean_abs_dev_y=float(np.mean(np.abs(devy))),
            max_abs_dev_x=float(np.max(np.abs(devx))),
            max_abs_dev_y=float(np.max(np.abs(devy))),
            ex_growth=float(d['ex'][-1]/d['ex'][0]),
            ey_growth=float(d['ey'][-1]/d['ey'][0]),
            periods=pt)
    # mesh / boundary convergence at the last frame of the one-period probe
    if mesh:
        md = {}
        for label, path in mesh:
            if not os.path.exists(path):
                print('missing %s (%s) - skipped' % (path, label))
                continue
            d = load_gdf(path)
            md[label] = dict(sx_mm=float(d['sx'][-1]*1e3), sy_mm=float(d['sy'][-1]*1e3),
                             ex=float(d['ex'][-1]), ey=float(d['ey'][-1]),
                             n_particles=int(d['n']))
        if md:
            ref = md.get('dirichlet_nb48') or list(md.values())[-1]
            for k, v in md.items():
                v['dsx_pct_vs_48'] = 100.0*(v['sx_mm']/ref['sx_mm'] - 1.0)
                v['dex_pct_vs_48'] = 100.0*(v['ex']/ref['ex'] - 1.0)
            summary['mesh'] = md
    os.makedirs(outdir, exist_ok=True)
    csv_path = os.path.join(outdir, 'per_period.csv')
    with open(csv_path, 'w') as fh:
        fh.write('run,period,s_mm,sx_mm,sy_mm,ex_mm_mrad,ey_mm_mrad,exn_mm_mrad,eyn_mm_mrad\n')
        for label, (d, pt) in data.items():
            for r in pt:
                fh.write('%s,%d,%.4f,%.5f,%.5f,%.5f,%.5f,%.5f,%.5f\n' % (
                    label, r['period'], r['s_mm'], r['sx_mm'], r['sy_mm'],
                    r['ex']*1e6, r['ey']*1e6, r['exn']*1e6, r['eyn']*1e6))
    with open(os.path.join(outdir, 'stage3_summary.json'), 'w') as fh:
        json.dump(summary, fh, indent=2)
    # ---------------- figures
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except Exception as e:
        print('matplotlib unavailable (%s); JSON written, no figures' % e)
        return summary
    if data:
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        styles = {'matched_nb32': ('C0', '-'), 'matched_nb48': ('C2', '--'),
                  'mismatched_1.5': ('C3', ':')}
        for label, (d, pt) in data.items():
            col, ls = styles.get(label, ('C5', '-'))
            ax[0].plot(d['s']*1e3, d['sx']*1e3, ls, color=col, lw=1.4, label='%s  $\\sigma_x$' % label)
            ax[0].plot(d['s']*1e3, d['sy']*1e3, ls, color=col, lw=1.0, alpha=0.6)
            ax[1].plot(d['s']*1e3, d['ex']*1e6, ls, color=col, lw=1.4, label='%s  $\\varepsilon_x$' % label)
            ax[1].plot(d['s']*1e3, d['ey']*1e6, ls, color=col, lw=1.0, alpha=0.6)
        ax[0].plot(s_grid*1e3, orb[:, 0]*1e3, 'k-', lw=1.2, label='envelope $\\sigma_x$')
        ax[0].plot(s_grid*1e3, orb[:, 2]*1e3, 'k--', lw=1.0, label='envelope $\\sigma_y$')
        ax[0].set_xlabel('s [mm]'); ax[0].set_ylabel('rms size [mm]')
        ax[0].set_title('Envelope vs tracking (6 periods)'); ax[0].legend(fontsize=7)
        ax[1].set_xlabel('s [mm]'); ax[1].set_ylabel('rms emittance [mm mrad]')
        ax[1].set_title('rms emittance (x solid, y faint)'); ax[1].legend(fontsize=7)
        for a in ax:
            a.grid(alpha=0.3)
        fig.tight_layout()
        fig.savefig(os.path.join(outdir, 'stage3_envelope.png'), dpi=140)
        plt.close(fig)
        # per-period growth
        fig, ax = plt.subplots(figsize=(5.2, 4.0))
        for label, (d, pt) in data.items():
            if not pt:
                continue
            p = [r['period'] for r in pt]
            ax.plot(p, [r['sx_mm'] for r in pt], 'o-', label='%s $\\sigma_x$' % label)
            ax.plot(p, [r['sy_mm'] for r in pt], 's--', label='%s $\\sigma_y$' % label)
        ax.set_xlabel('period'); ax.set_ylabel('rms size at period start [mm]')
        ax.set_title('Period-by-period breathing'); ax.grid(alpha=0.3); ax.legend(fontsize=7)
        fig.tight_layout(); fig.savefig(os.path.join(outdir, 'stage3_periods.png'), dpi=140)
        plt.close(fig)
    if summary.get('mesh'):
        ks = list(summary['mesh'].keys())
        fig, ax = plt.subplots(1, 2, figsize=(8.6, 3.8))
        xs = range(len(ks))
        ax[0].bar(xs, [summary['mesh'][k]['sx_mm'] for k in ks], color='C0')
        ax[0].set_xticks(list(xs)); ax[0].set_xticklabels(ks, rotation=25, fontsize=7)
        ax[0].set_ylabel('$\\sigma_x$ after 1 period [mm]')
        ax[0].set_title('Mesh/boundary convergence (zoom)')
        ax[0].set_ylim(2.19, 2.23); ax[0].grid(alpha=0.3, axis='y')
        dsx = [summary['mesh'][k]['dsx_pct_vs_48'] for k in ks]
        dex = [summary['mesh'][k]['dex_pct_vs_48'] for k in ks]
        w = 0.38
        ax[1].bar([x - w/2 for x in xs], dsx, width=w, label='$\\Delta\\sigma_x$')
        ax[1].bar([x + w/2 for x in xs], dex, width=w, label='$\\Delta\\varepsilon_x$')
        ax[1].axhline(0, color='k', lw=0.8)
        ax[1].set_xticks(list(xs)); ax[1].set_xticklabels(ks, rotation=25, fontsize=7)
        ax[1].set_ylabel('difference vs nb48 [%]')
        ax[1].set_title('Deviation from the finest run'); ax[1].legend(fontsize=8)
        ax[1].grid(alpha=0.3, axis='y')
        for a in ax:
            a.margins(x=0.12)
        fig.tight_layout(); fig.savefig(os.path.join(outdir, 'stage3_mesh.png'), dpi=140)
        plt.close(fig)
    return summary

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--design', action='store_true')
    ap.add_argument('--epsx', type=float, default=2.93e-6)
    ap.add_argument('--epsy', type=float, default=3.23e-6)
    ap.add_argument('--sigz', type=float, default=12e-3)
    ap.add_argument('--json', default=None)
    ap.add_argument('--analyze', nargs='*', default=None,
                    help='GDF files as path=label')
    ap.add_argument('--mesh', nargs='*', default=None, help='mesh GDFs as path=label')
    ap.add_argument('--outdir', default='.')
    a = ap.parse_args()
    if a.design:
        d = design(a.epsx, a.epsy, a.sigz)
        keep = {k: v for k, v in d.items() if not k.startswith('_')}
        print(json.dumps(keep, indent=2))
        print('DECK:', _fmt_deck(d))
        if a.json:
            json.dump(keep, open(a.json, 'w'), indent=2)
    elif a.analyze is not None:
        def _pairs(v):
            out = []
            for x in v or []:
                p, _, lab = x.partition('=')
                out.append((lab or os.path.basename(p), p))
            return out
        summarize = analyze(_pairs(a.analyze), _pairs(a.mesh), a.outdir,
                            epsx=a.epsx, epsy=a.epsy, sigz=a.sigz)
        print(json.dumps({k: v for k, v in summarize.items() if k != 'design'}, indent=2))
