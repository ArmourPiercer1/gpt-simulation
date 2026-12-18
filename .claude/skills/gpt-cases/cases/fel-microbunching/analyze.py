import sys, json, numpy as np
sys.path.insert(0, '.')
import gdfread as G
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RS = 'runs/'
FIG = 'figures/'
k0 = 2*np.pi/50e-6
Z0 = 376.730313
IA = 17045.0
Q = 250e-12
L_BEND = 2.0

def screens(tag):
    return G.load(RS + tag + '.gdf')

def currents(z, Q=Q, nb=400):
    h, e = np.histogram(z, bins=nb)
    c = 0.5*(e[1:]+e[:-1]); dz = e[1]-e[0]
    I = Q*G.C*(h/len(z))/dz
    return c, I

# ---------------- load ----------------
s0 = screens('s0')                      # R56, Q=0, delta-z
q0 = screens('q0')
lsc = screens('lsc')
csr = screens('t_csr')
both = screens('both')

def bL(S):
    sz0 = G.zrel(S[0][1]).std()
    out = []
    for pos, a in S:
        z = G.zrel(a); C = sz0/z.std()
        out.append((pos, C, G.bunching(z, k0*C), z.std()))
    return np.array(out)

B = {t: bL(S) for t, S in [('q0', q0), ('lsc', lsc), ('csr', csr), ('both', both)]}
for t in B:
    print(t, ' '.join(f'{p:.1f}:{b:.4f}' for p, C, b, s in B[t]))
print('G_coll(q0/csr/lsc/both) at exit:',
      {t: round(B[t][-1, 2]/B['q0'][-1, 2], 3) for t in B})
print('G_coll at B4 entry (s=10.5):',
      {t: round(B[t][-3, 2]/B['q0'][-3, 2], 3) for t in B})

# R56
S = s0
res = []
for pos, a in S:
    z = G.zrel(a); d = a['G']/S[0][1]['G'].mean() - 1
    r = np.cov(z, d)[0, 1]/np.var(d)
    res.append((pos, r, z.std()))
res = np.array(res)
print('R56(s):', res[:, 1]*1e3)
r56 = res[-1, 1]
r56_form = -2*(0.5/10.35)**2*(4+2/3)
r56_thin = -2*(0.5/10.35)**2*4
print(f'R56={r56*1e3:.3f} mm formula={r56_form*1e3:.3f} thin={r56_thin*1e3:.3f}')

# compression / current
print('sigma_z entry/exit:', q0[0][1]['t'].std()*G.C*1e6, q0[-1][1]['t'].std()*G.C*1e6)
zc, Ic = currents(G.zrel(q0[0][1]))
zs, Is = currents(G.zrel(q0[-1][1]))
zcs, Ics = currents(G.zrel(csr[-1][1]))
print('Ipeak gauss entry/exit:', Q*G.C/(np.sqrt(2*np.pi)*G.zrel(q0[0][1]).std()),
      Q*G.C/(np.sqrt(2*np.pi)*G.zrel(q0[-1][1]).std()))
print('Ipeak hist entry/exit:', Ic.max(), Is.max(), 'csr exit', Ics.max())

# spectrum at exit
def spec(a, kmin=0.1e5, kmax=1.5e6, n=700):
    z = G.zrel(a); ks = np.linspace(kmin, kmax, n)
    return ks, np.array([G.bunching(z, k) for k in ks])

# ---------------- fig 1: R56 ----------------
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.8))
pos, a = s0[-2]
z = G.zrel(a); d = a['G']/a['G'].mean() - 1
ax[0].plot(d*100, z*1e3, '.', ms=2, alpha=.4, label='GPT particles (Q=0)')
xx = np.linspace(d.min(), d.max(), 10)
ax[0].plot(xx*100, (r56*xx)*1e3, 'r-', lw=1.5,
           label=f'fit  R56 = {r56*1e3:.2f} mm')
ax[0].plot(xx*100, (18.67e-3*xx)*1e3, 'k--', lw=1, label='thin lens 18.67 mm')
ax[0].plot(xx*100, (21.78e-3*xx)*1e3, 'g:', lw=1.2, label='closed form 21.78 mm')
ax[0].set_xlabel(r'$\delta=\Delta G/G_0$  [%]'); ax[0].set_ylabel(r'$z-z_0$  [mm]')
ax[0].set_title('Stage 0: geometric $R_{56}$ (B4 exit, $s=11$ m)')
ax[0].legend(fontsize=7, loc='upper left'); ax[0].grid(alpha=.3)
ax[1].plot(res[:, 0], np.abs(res[:, 1])*1e3, 'o-', label=r'$|R_{56}|$ from $z(\delta)$')
ax[1].axhline(abs(r56_form)*1e3, color='g', ls=':', label='closed form')
ax[1].axhline(abs(r56_thin)*1e3, color='k', ls='--', label='thin lens')
ax[1].axhline(20.30, color='orange', ls='-.', lw=1, label='exact arc trace')
ax[1].set_xlabel('s [m]'); ax[1].set_ylabel(r'$|R_{56}|$ [mm]')
ax[1].set_title('accumulation through the chicane')
ax[1].legend(fontsize=7); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(FIG+'fig1_r56.png', dpi=150)

# ---------------- fig 2: current profile ----------------
fig, ax = plt.subplots(figsize=(7.2, 3.8))
ax.plot(zc*1e6, Ic, lw=1.6, label=f'before  $\\sigma_z$={G.zrel(q0[0][1]).std()*1e6:.0f} µm, '
        f'$I$={Ic.max():.0f} A')
ax.plot(zs*1e6, Is, lw=1.6, label=f'after (Q=0)  $\\sigma_z$={G.zrel(q0[-1][1]).std()*1e6:.0f} µm, '
        f'$I$={Is.max():.0f} A')
ax.plot(zcs*1e6, Ics, lw=1.2, ls='--', label=f'after (CSR)  $I$={Ics.max():.0f} A')
ax.set_xlabel('z [µm]'); ax.set_ylabel('current [A]')
ax.set_title('Stage 1: compression, 250 pC, h = -34.4 m$^{-1}$')
ax.legend(fontsize=8); ax.grid(alpha=.3); ax.set_xlim(-600, 600)
fig.tight_layout(); fig.savefig(FIG+'fig2_current.png', dpi=150)

# ---------------- fig 3: spectrum at exit ----------------
Cq0 = B['q0'][-1, 1]
def smooth(y, n=7):
    k = np.ones(n)/n
    return np.convolve(y, k, mode='same')

fig, ax = plt.subplots(1, 2, figsize=(9.8, 4.0))
for tag, S, col in [('Q=0', q0, 'C0'), ('LSC only', lsc, 'C1'), ('CSR only', csr, 'C2')]:
    ks, bs = spec(S[-2][1], kmin=2*np.pi/150e-6, kmax=2*np.pi/8e-6, n=900)
    lam = 2*np.pi/ks*1e6
    ax[0].semilogy(lam, bs, col, lw=1.2, label=tag)
ax[0].axhline(1/np.sqrt(20000), color='k', ls=':', lw=1, label='noise floor $1/\\sqrt{N}$')
ax[0].axvline(50/Cq0, color='k', ls='--', lw=1)
ax[0].text(50/Cq0*1.12, 2e-4, f'$\\lambda_0/C$ = {50/Cq0:.1f} µm', fontsize=8, rotation=90)
ax[0].set_xscale('log'); ax[0].set_xlim(8, 150); ax[0].set_ylim(1e-4, 0.3)
ax[0].set_xlabel('wavelength at the exit [µm]'); ax[0].set_ylabel('bunching factor b(k)')
ax[0].set_title('Stage 2/3: z-histogram FFT at B4 exit (s = 11 m)')
ax[0].legend(fontsize=7); ax[0].grid(alpha=.3, which='both')

ks, bq = spec(q0[-2][1], kmin=2*np.pi/120e-6, kmax=2*np.pi/8e-6, n=1200)
_, bc = spec(csr[-2][1], kmin=2*np.pi/120e-6, kmax=2*np.pi/8e-6, n=1200)
_, bl = spec(lsc[-2][1], kmin=2*np.pi/120e-6, kmax=2*np.pi/8e-6, n=1200)
lam = 2*np.pi/ks*1e6
sm = 21
# right: energy modulation at the local bunching wavelength, vs s
for S, lbl, col in [(q0, 'Q=0', 'C0'), (lsc, 'LSC only', 'C1'), (csr, 'CSR only', 'C2')]:
    ss, dk = [], []
    for pos, a in S:
        z = G.zrel(a); k = k0*(G.zrel(S[0][1]).std()/z.std())
        ss.append(pos); dk.append(2*np.abs((a['dG']*np.exp(1j*k*z)).sum())/len(z))
    ax[1].semilogy(ss, dk, col+'o-', lw=1.3, ms=4, label=lbl)
ax[1].set_xlabel('s [m]'); ax[1].set_ylabel(r'energy-modulation amplitude at $k_0C$')
ax[1].set_title(r'$2|\Sigma \delta G\,e^{ikz}|/N$ at the local mode')
ax[1].legend(fontsize=8); ax[1].grid(alpha=.3, which='both')
fig.tight_layout(); fig.savefig(FIG+'fig3_spectrum.png', dpi=150)

# ---------------- fig 4: gain + scaling ----------------
fig, ax = plt.subplots(1, 2, figsize=(9.8, 3.9))
for tag, lbl, mk in [('q0', 'Q=0 control', 'k^'), ('lsc', 'LSC only', 'bs'),
                     ('csr', 'CSR only', 'ro'), ('both', 'csr1d() CSR+Coulomb', 'gD')]:
    ax[0].plot(B[tag][:, 0], B[tag][:, 2]/B[tag][0, 2], mk+'-', ms=4, lw=1.2, label=lbl)
ax[0].axvspan(10.5, 11.0, color='0.85', alpha=.5)
ax[0].set_xlabel('s [m]'); ax[0].set_ylabel(r'$b_L(k_0,s)/b_L(k_0,0)$')
ax[0].set_title('Lagrangian bunching through the chicane')
ax[0].legend(fontsize=7); ax[0].grid(alpha=.3)

sc = {}
for fac, tag10, tag20, L10, L20 in [(1, 't4_rho10.35', 't4_rho20.70', .5, 1.),
                                   (2, 't4b_rho10.35', 't4b_rho20.70', 1., 2.)]:
    v = {}
    for tag, Lb, rho in [(tag10, L10, 10.35), (tag20, L20, 20.70)]:
        S = screens(tag); tot = S[-2][1]['dG'].mean()
        v[rho] = -tot/Lb
    sc[fac] = v
    r = np.array([v[10.35], v[20.70]])
    ax[1].loglog([10.35, 20.70], r, 'o-' if fac == 1 else 's-',
                 label=f'measured, $L_b$={L10}/{L20} m')
    ax[1].loglog([10.35, 20.70], r[0]*(np.array([10.35, 20.70])/10.35)**(-2/3), 'k:',
                 lw=1, alpha=.6)
ax[1].set_xticks([10.35, 20.70]); ax[1].set_xticklabels(['10.35', '20.70'])
ax[1].minorticks_off()
ax[1].set_xlabel(r'$\rho$ [m]'); ax[1].set_ylabel(r'$|d\langle G\rangle|$ per metre of bend')
ax[1].set_title(r'Stage 4: CSR loss vs $\rho$  (dotted: $\rho^{-2/3}$)')
ax[1].legend(fontsize=8); ax[1].grid(alpha=.3, which='both')
fig.tight_layout(); fig.savefig(FIG+'fig4_gain_scaling.png', dpi=150)

out = dict(r56=r56, r56_form=r56_form, r56_thin=r56_thin,
           R56_s=res[:, 1].tolist(), R56_pos=res[:, 0].tolist(),
           sigz=[G.zrel(S[0][1]).std() for S in (q0,)],
           bL={t: B[t][:, 2].tolist() for t in B},
           G_coll={t: B[t][-1, 2]/B['q0'][-1, 2] for t in B},
           scaling={str(k): v for k, v in sc.items()})
json.dump(out, open(FIG+'summary.json', 'w'), indent=1)
print('figures written')
