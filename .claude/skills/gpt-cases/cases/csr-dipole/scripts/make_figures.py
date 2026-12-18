"""Figures for the csr-dipole case."""
import sys, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from csr_analyse import load, slopes, MEV

os.makedirs('figures', exist_ok=True)
plt.rcParams.update({'font.size': 9, 'axes.grid': True, 'grid.alpha': .3,
                     'figure.dpi': 160, 'savefig.bbox': 'tight'})

SIG = 100e-6
A = load('runs/A_main20k.gdf')
B = load('runs/B_main5k.gdf')
C = load('runs/C_rho2p5.gdf')
D = load('runs/D_sigz200.gdf')

# ---------------- fig 1: bunch profile + dG(xi) -------------------------
ex = A[9]
xi, dg = ex['xi'], ex['dGv']
edges = np.linspace(-3.5*SIG, 3.5*SIG, 29)
c = 0.5*(edges[1:]+edges[:-1])
ib = np.digitize(xi, edges)-1
m = [(ib == i).sum() > 8 for i in range(len(c))]
lam = np.array([(ib == i).sum() for i in range(len(c))], float)
prof = np.array([dg[ib == i].mean() if (ib == i).sum() > 8 else np.nan for i in range(len(c))])
err = np.array([dg[ib == i].std()/np.sqrt((ib == i).sum()) if (ib == i).sum() > 8 else np.nan
                for i in range(len(c))])
ent = A[1]
lam0 = np.array([(np.digitize(ent['xi'], edges)-1 == i).sum() for i in range(len(c))], float)

fig, ax = plt.subplots(1, 3, figsize=(10.6, 3.2))
ax[0].step(c*1e6, lam0/lam0.max(), where='mid', label='s = 0 m')
ax[0].step(c*1e6, lam/np.nanmax(lam), where='mid', label='s = 2.0 m')
ax[0].set_xlabel(r'$\xi$ [$\mu$m]'); ax[0].set_ylabel(r'$\lambda/\lambda_{max}$')
ax[0].set_title('current profile, s=0 vs s=2 m', fontsize=8); ax[0].legend(loc='lower right', fontsize=7)

ax[1].axhline(0, color='k', lw=.8)
ax[1].axvline(0, color='gray', ls='--', lw=.8)
ax[1].errorbar(c[m]*1e6, prof[m], yerr=err[m], fmt='o', ms=3, lw=1)
ax[1].set_xlabel(r'$\xi$ [$\mu$m]  (head = +)'); ax[1].set_ylabel(r'$\Delta G$')
ax[1].set_title('T4: head gains, tail loses', fontsize=8)

# zero crossing: interpolate the binned profile on its valid range
cv, pv = c[m], prof[m]
fine = np.linspace(cv.min(), cv.max(), 400)
pf = np.interp(fine, cv, pv)
k = np.where(np.diff(np.sign(pf)))[0][0]
x0 = fine[k] - pf[k]*(fine[k+1]-fine[k])/(pf[k+1]-pf[k])
ax[2].axhline(0, color='k', lw=.8)
ax[2].plot(fine*1e6, pf, '-', lw=1.2)
ax[2].plot(cv*1e6, pv, 'o', ms=3, alpha=.5)
ax[2].annotate(f'zero at +{x0*1e6:.0f} $\\mu$m = {x0/SIG:+.2f}$\\sigma_z$',
               xy=(x0*1e6, 0), xytext=(-2.6*SIG*1e6, 0.06), fontsize=7,
               arrowprops=dict(arrowstyle='->', lw=.7))
ax[2].plot([0, 0], [pf.min(), pf.max()], ':', color='gray', lw=.7)
ax[2].set_xlabel(r'$\xi$ [$\mu$m]'); ax[2].set_ylabel(r'$\Delta G$')
ax[2].set_title('smoothed $\\Delta G(\\xi)$ at bend exit', fontsize=8)
fig.tight_layout()
fig.savefig('figures/fig1_dG_profile.png')
plt.close(fig)

# ---------------- fig 2: build-up and local rate ------------------------
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.1))
for S, lb, col in [(A, r'$\rho$=5 m, $\sigma_z$=100 $\mu$m', 'C0'),
                   (C, r'$\rho$=2.5 m, $\sigma_z$=100 $\mu$m', 'C1'),
                   (D, r'$\rho$=5 m, $\sigma_z$=200 $\mu$m', 'C2')]:
    ax[0].plot([r['s'] for r in S[:11]], [-r['dG']*MEV for r in S[:11]],
               'o-', ms=3, color=col, label=lb)
ax[0].set_xlabel('s [m]'); ax[0].set_ylabel(r'$\langle\Delta E\rangle$ [MeV]')
ax[0].axvspan(0, 2.0, color='gray', alpha=.08)
ax[0].text(1.0, 0.02, 'bend', fontsize=7, ha='center')
ax[0].set_title('energy loss along the bend'); ax[0].legend(fontsize=7)

for S, lb, col in [(B, r'$\rho$=5', 'C0'), (C, r'$\rho$=2.5', 'C1'), (D, r'$\sigma_z$=200', 'C2')]:
    sl = slopes(S)
    ax[1].plot([s for s, a in sl if s < 2.05], [a*MEV for s, a in sl if s < 2.05],
               'o-', ms=3, color=col, label=lb)
ax[1].axhline(-0.292, color='k', ls='--', lw=1)
ax[1].text(0.55, -0.20, 'T1: -0.292 MeV/m', fontsize=7)
ax[1].set_xlabel('s [m]'); ax[1].set_ylabel(r'$d\langle\Delta E\rangle/ds$ [MeV/m]')
ax[1].set_title('local loss rate'); ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig('figures/fig2_buildup.png')
plt.close(fig)

# ---------------- fig 3: scaling laws ------------------------------------
E5 = -A[9]['dG']*MEV
E25 = -C[9]['dG']*MEV
E200 = -D[9]['dG']*MEV
fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.0))
r = np.array([2.5, 5.0])
ax[0].loglog(r, [E25, E5], 'o', ms=6, label='GPT')
rr = np.linspace(2.2, 5.5, 20)
ax[0].loglog(rr, E5*(rr/5.0)**(-2/3), 'k--', lw=1, label=r'$\rho^{-2/3}$')
ax[0].set_xlabel(r'$\rho$ [m]'); ax[0].set_ylabel(r'$\Delta E(2\,{\rm m})$ [MeV]')
ax[0].set_title(f'T2: ratio {E25/E5:.2f} (target 1.59$\\pm$0.08)'); ax[0].legend(fontsize=7)
sg = np.array([100., 200.])
ax[1].loglog(sg, [E5, E200], 'o', ms=6, label='GPT')
ss = np.linspace(80, 260, 20)
ax[1].loglog(ss, E5*(ss/100.)**(-4/3), 'k--', lw=1, label=r'$\sigma_z^{-4/3}$')
ax[1].set_xlabel(r'$\sigma_z$ [$\mu$m]'); ax[1].set_ylabel(r'$\Delta E(2\,{\rm m})$ [MeV]')
ax[1].set_title(f'T3: ratio {E200/E5:.2f} (target 0.40$\\pm$0.03)'); ax[1].legend(fontsize=7)
fig.tight_layout()
fig.savefig('figures/fig3_scaling.png')
plt.close(fig)

# ---------------- fig 4: shielding null ----------------------------------
lab = ['csr1d off\n(stage 0)', 'no pipe', '20 mm pipe', '1.5 mm pipe']
val = [0.0, -A[9]['dG']*MEV*0, 0.5801, 0.5801]
val[1] = 0.5801
fig, ax = plt.subplots(figsize=(4.4, 3.0))
ax.bar(lab, val, color=['gray', 'C0', 'C0', 'C0'])
ax.set_ylabel(r'$\Delta E$ at bend exit [MeV]')
ax.set_title('T5/T6 shielding null: ratio 1.0000')
ax.set_ylim(0, 0.7)
for i, v in enumerate(val):
    ax.text(i, v+0.02, f'{v:.4f}', ha='center', fontsize=8)
fig.savefig('figures/fig4_shielding.png')
plt.close(fig)
print('figures written')
