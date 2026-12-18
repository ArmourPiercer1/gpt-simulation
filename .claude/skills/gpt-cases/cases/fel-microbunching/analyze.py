import os, sys, json, numpy as np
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

def ok(tag):
    """A run is usable only if the .gdf exists and is not truncated (gpt can
    die silently and leave a 0-byte file with exit status 0)."""
    p = RS + tag + '.gdf'
    return os.path.exists(p) and os.path.getsize(p) > 100000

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

# ======================================================================
# T6: LSC impedance from the linear growth of the k0 energy modulation
# ======================================================================
MC2 = 511e3

def lsc_theory(k, rb=0.3e-3, g=489.0):
    """Full K1 form and the long-wavelength log form, for r_b = sigma_x."""
    from scipy.special import kv
    x = k*rb/g
    return (Z0/(np.pi*k*rb**2)*(1 - x*kv(1, x)),
            Z0*k/(4*np.pi*g**2)*(1 + 2*np.log(g/(k*rb))))

def lsc_z(tag):
    """|Z| from A_dG(s) = e|Z|I(k)s/mc^2 with the modulation current I(k)=I0*b.
    (For I(z)=I0(1+alpha cos kz): b=alpha/2 and I(k)=I0*alpha/2=I0*b.)"""
    if not ok(tag):
        print('MISSING/EMPTY: %s (T6 skipped)' % tag)
        return None
    lam = 50e-6
    try:
        sc = G.scalars(RS + tag + '.gdf')
        if 'lam_used' in sc:
            lam = float(sc['lam_used'])
    except Exception:
        pass
    k = 2*np.pi/lam
    rows = []
    for pos, a in screens(tag):
        z = G.zrel(a)
        A = 2*np.abs((a['dG']*np.exp(1j*k*z)).sum())/len(z)
        Qa = np.abs(a['q']*a['nmacro']).sum()
        rows.append((pos, A, G.bunching(z, k), z.std(), Qa))
    rows = np.array(rows)
    m = rows[:, 0] >= 0.09
    if m.sum() < 2:
        return None
    sl = np.polyfit(rows[m, 0], rows[m, 1], 1)[0]
    I0 = rows[m, 4][-1]*G.C/(np.sqrt(2*np.pi)*rows[m, 3][-1])
    Z = sl*MC2/(I0*rows[m, 2][-1])
    Zk1, Zll = lsc_theory(k)
    return dict(Z=Z, lam=lam, b=rows[m, 2][-1], I0=I0, Zk1=Zk1, Zll=Zll)

T6_RUNS = [('lsc_drift_n48', 48), ('lsc_drift_n64', 64), ('lsc_drift_n128', 128), ('lsc_drift', 192),
           ('lsc_drift_n256', 256), ('lsc_drift_tree', 0)]
T6 = {}
for tag, nb in T6_RUNS:
    r = lsc_z(tag)
    if r is None:
        continue
    r['nb'] = nb
    r['cpl'] = (r['lam']*nb/(5*200e-6)) if nb else None   # cells per modulation wavelength
    T6[tag] = r
    print('T6 %-18s nb=%3d  cells/lam=%5.1f  |Z|=%6.2f  (K1 %.2f, log %.2f)'
          % (tag, nb, (r['cpl'] or 0), r['Z'], r['Zk1'], r['Zll']))
for tag in ('lsc_drift_dir', 'lsc_drift_box10', 'lsc_drift_n40k', 'lsc_drift_lam100'):
    r = lsc_z(tag)
    if r:
        T6[tag] = r
        print('T6 %-18s |Z|=%6.2f' % (tag, r['Z']))
if 'lsc_drift_lam100' in T6 and 'lsc_drift' in T6:
    print('T6 k-scaling: |Z|(50 um)/|Z|(100 um) = %.2f  (long-lambda formula %.2f)'
          % (T6['lsc_drift']['Z']/T6['lsc_drift_lam100']['Z'],
             T6['lsc_drift']['Zll']/T6['lsc_drift_lam100']['Zll']))

# ---------------- fig 5: T6 mesh convergence ----------------
if T6:
    fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.8))
    ref = T6.get('lsc_drift_tree', T6.get('lsc_drift'))
    Zk1, Zll = ref['Zk1'], ref['Zll']
    mesh = [(r['cpl'], r['Z'], t) for t, r in T6.items() if r.get('cpl')]
    mesh.sort()
    xs = [m[0] for m in mesh]; zs = [m[1] for m in mesh]
    ax[0].plot(xs, zs, 'o-', label='mesh, $n_z$ 48-256')
    for x_, z_, t_ in mesh:
        ax[0].annotate('%.1f' % z_, (x_, z_), textcoords='offset points',
                       xytext=(3, -11), fontsize=7)
    tr = T6.get('lsc_drift_tree')
    if tr:
        ax[0].axhline(tr['Z'], color='tab:orange', ls='-.',
                      label='tree (mesh-free) %.1f' % tr['Z'])
    ax[0].axhline(Zll, color='g', ls=':', label=f'long-$\\lambda$ LSC {Zll:.1f}')
    ax[0].axhline(Zk1, color='k', ls='--', label=f'full K1 {Zk1:.1f}')
    ax[0].set_xticks(xs)
    ax[0].set_xticklabels(['%g' % x for x in xs], fontsize=8)
    ax[0].set_xlim(1.8, 14)
    ax[0].set_xlabel('cells per modulation wavelength $\\lambda / \\Delta z$')
    ax[0].set_ylabel('$|Z_\\parallel|$  [$\\Omega$/m]')
    ax[0].set_title('T6: LSC impedance needs $\\sim$10 cells per $\\lambda$')
    ax[0].legend(fontsize=7); ax[0].grid(alpha=.3, which='both')
    # knob raster at nbz=128 (crosses)
    knobs = [('lsc_drift_n128', '5$\\sigma$ box, open'),
             ('lsc_drift_box10', '10$\\sigma$ box'), ('lsc_drift_dir', 'Dirichlet box'),
             ('lsc_drift_n40k', '40 k particles')]
    vals = [(l, T6[t]['Z']) for t, l in knobs if t in T6]
    bb = ax[1].bar(range(len(vals)), [v for _, v in vals], color='0.7')
    for r_, (l, v) in zip(bb, vals):
        ax[1].text(r_.get_x()+r_.get_width()/2, v+1, '%.1f' % v,
                   ha='center', fontsize=8)
    ax[1].set_xticks(range(len(vals)))
    ax[1].set_xticklabels([l for l, _ in vals], fontsize=7, rotation=15)
    ax[1].axhline(T6.get('lsc_drift', {}).get('Z', np.nan), color='r', ls='-',
                  label='192 lines, fiducial')
    if tr:
        ax[1].axhline(tr['Z'], color='b', ls='--', label='tree (mesh-free) %.1f' % tr['Z'])
    ax[1].axhline(Zll, color='g', ls=':', label='long-$\\lambda$ LSC')
    ax[1].set_ylim(0, 105)
    ax[1].set_ylabel('$|Z_\\parallel|$  [$\\Omega$/m]')
    ax[1].set_title('T6: knob raster at 128 z-lines')
    ax[1].legend(fontsize=8); ax[1].grid(alpha=.3, axis='y')
    fig.tight_layout(); fig.savefig(FIG+'fig5_lsc_impedance.png', dpi=150)

# ======================================================================
# T7: gain -- closed-form estimate, kernel integral, measured band
# ======================================================================
def gain_tag(tag):
    if not ok(tag):
        return None
    S = screens(tag)
    z0 = G.zrel(q0[0][1]).std()
    z = G.zrel(S[-1][1])
    return G.bunching(z, k0*z0/z.std())/B['q0'][-1, 2]

T7_BAND = ['t_csr', 'both', 'lsc', 'csr_40k', 'csr_100k', 'csr_nfac_4',
           'csr_npts_16', 'csr_prec_6', 't7_nfac2', 't7_np05']
Gmeas = {}
for tag in T7_BAND:
    g = gain_tag(tag)
    if g is not None:
        Gmeas[tag] = g
        print('T7 %-14s G_coll = %.3f' % (tag, g))
csr_vals = [v for t, v in Gmeas.items() if t != 'lsc' and t != 'both']
print('T7 band (CSR variants): %.3f .. %.3f  (median %.3f)'
      % (min(csr_vals), max(csr_vals), float(np.median(csr_vals))))

def lsc_kernel(scale):
    """Integrate db/ds = i k(s) R56_rem(s) (4pi/Z0) I0 Z(k(s)) b /(gamma I_A)
    over the bends, with measured I0(s), sigma_z(s) and R56(s) from the Q=0 runs."""
    prof = []
    for (pos, a), (_, a0) in zip(q0, s0):
        z = G.zrel(a); d0 = a0['G']/a0['G'].mean() - 1
        r = np.polyfit(d0, G.zrel(a0), 1)[0]
        prof.append((pos, z.std(), Q*G.C/(np.sqrt(2*np.pi)*z.std()), r))
    prof.sort()
    R56tot = prof[-2][3]
    bends = [(0.0, 0.5), (4.0, 4.5), (6.0, 6.5), (10.5, 11.0)]
    ds = 0.01; Garg = 0.0
    ps = [p[0] for p in prof]
    for s0_, s1_ in bends:
        for i in range(int((s1_-s0_)/ds)):
            s = s0_ + i*ds
            sz = np.interp(s, ps, [p[1] for p in prof])
            I0c = np.interp(s, ps, [p[2] for p in prof])
            r56 = np.interp(s, ps, [p[3] for p in prof])
            k = k0*200e-6/sz
            Zc = 1.881*Z0/(4*np.pi)*k**(1/3)/10.35**(2/3)
            Garg += k*(R56tot-r56)*(4*np.pi/Z0)*I0c*scale*Zc/(489.0*IA)*ds
    return Garg

try:
    ken = {sc: lsc_kernel(sc) for sc in (1.0, 0.45)}
    R56tot = np.polyfit(s0[-2][1]['G']/s0[-2][1]['G'].mean()-1, G.zrel(s0[-2][1]), 1)[0]
    Ccomp = 200e-6/G.zrel(q0[-1][1]).std()
    # growth rate per metre of bend at the *initial* wavenumber and current
    Gam1 = k0*abs(R56tot)*(4*np.pi/Z0)*150.0 * \
        (1.881*Z0/(4*np.pi)*k0**(1/3)/10.35**(2/3))/(489.0*IA)
    # same at the compressed wavenumber, for the sensitivity statement
    Gam1c = Ccomp*k0*abs(R56tot)*(4*np.pi/Z0)*150.0 * \
        (1.881*Z0/(4*np.pi)*(k0*Ccomp)**(1/3)/10.35**(2/3))/(489.0*IA)
    print('T7 kernel: G(full Z)=%.2f  G(0.45 Z)=%.2f  measured=%.2f'
          % (np.exp(ken[1.0]), np.exp(ken[0.45]), Gmeas['t_csr']))
    print('T7 closed form: Gamma(k0)=%.2f /m -> G=%.2f (L=0.5 m), %.1f (L=2 m); '
          'Gamma(k_f)=%.1f /m; measured Gamma=%.3f /m'
          % (Gam1, np.exp(Gam1*0.5), np.exp(Gam1*2.0), Gam1c,
             np.log(Gmeas['t_csr'])/2.0))
except Exception as exc:
    print('T7 kernel skipped:', exc)

# ---------------- fig 6: T7 gain band and kernel ----------------
if Gmeas:
    fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.8))
    names = list(Gmeas); vals = [Gmeas[n] for n in names]
    bb = ax[0].bar(range(len(names)), vals, color='0.75')
    for r_, v in zip(bb, vals):
        y_ = v + 0.015 if v > 0.995 else 1.03       # do not sit on the G=1 line
        ax[0].text(r_.get_x()+r_.get_width()/2, y_, '%.3f' % v,
                   ha='center', fontsize=7.5)
    ax[0].axhline(1.0, color='k', lw=.8)
    ax[0].set_xticks(range(len(names)))
    ax[0].set_xticklabels(names, rotation=40, ha='right', fontsize=6.5)
    ax[0].set_ylabel('$G=b_{\\rm coll}/b_{Q=0}$')
    ax[0].set_title('T7: G = %.3f default, %.3f-%.3f over the band'
                    % (Gmeas.get('t_csr', np.nan), min(csr_vals), max(csr_vals)))
    ax[0].set_ylim(0, 1.5)
    ax[0].grid(alpha=.3, axis='y')
    # measured per-bend energy-modulation increment vs the steady-state CSR prediction
    scr = [0.5, 5.0, 6.5, 11.0]
    Sb = screens('t_csr'); Ainc = []; Apre = []
    prev = 0.0
    for s_, (pos, a) in zip(scr, [Sb[1], Sb[3], Sb[5], Sb[7]]):
        z = G.zrel(a); k = k0*G.zrel(q0[0][1]).std()/z.std()
        A = 2*np.abs((a['dG']*np.exp(1j*k*z)).sum())/len(z)
        Ainc.append(A-prev); prev = A
        sz = z.std(); I0c = Q*G.C/(np.sqrt(2*np.pi)*sz)
        Zc = 1.881*Z0/(4*np.pi)*k**(1/3)/10.35**(2/3)
        Apre.append(Zc*(I0c*0.074)*0.5/MC2)
    w = 0.35; xx = np.arange(4)
    ax[1].bar(xx-w/2, Ainc, w, label='measured increment')
    ax[1].bar(xx+w/2, Apre, w, label='steady-state $Z$, $I(k)=I_0 b$')
    ax[1].set_xticks(xx); ax[1].set_xticklabels(['B1', 'B2', 'B3', 'B4'])
    ax[1].set_ylabel('$\\Delta A_{dG}$ per bend')
    ax[1].set_title('T7: energy modulation matches the steady-state $Z$')
    ax[1].legend(fontsize=7); ax[1].grid(alpha=.3, axis='y')
    fig.tight_layout(); fig.savefig(FIG+'fig6_gain_kernel.png', dpi=150)

# ======================================================================
# T8: T566 and the collective (charge-scaling) test
# ======================================================================
T8 = {}
S = s0[-2][1]
z11 = G.zrel(S); d11 = S['G']/S['G'].mean() - 1
M = np.vstack([d11, d11*d11]).T
(R56_fit, T566_fit), *_ = np.linalg.lstsq(M, z11, rcond=None)
print('T8 R56=%.3f mm  T566=%.2f mm  (z = R56 d + T566 d^2)' % (R56_fit*1e3, T566_fit*1e3))
T8['T566_mm'] = T566_fit*1e3
T8['R56_mm'] = R56_fit*1e3
# kinematic map check: the Q=0 exit bunching is R56+T566, not R56 alone
ze = G.zrel(q0[0][1]); de = q0[0][1]['G']/q0[0][1]['G'].mean() - 1
bq0 = B['q0'][-1, 2]
zmap = ze + R56_fit*de + T566_fit*de**2
kf = k0*ze.std()/zmap.std()          # the compressed wavenumber
bmap = G.bunching(zmap, kf)
bR = G.bunching(ze + R56_fit*de, kf)
print('T8 kinematic: b(exit) simulated %.4f  R56+map %.4f  R56 only %.4f'
      % (bq0, bmap, bR))
T8.update(b_q0=bq0, b_map=bmap, b_r56only=bR)

def t8_gain(tag, base):
    if not os.path.exists(RS + tag + '.gdf'):
        return None
    S = screens(tag)
    z = G.zrel(S[-1][1]); sz0 = G.zrel(S[0][1]).std()
    return G.bunching(z, k0*sz0/z.std())/G.bunching(G.zrel(base[-1][1]),
           k0*G.zrel(base[0][1]).std()/G.zrel(base[-1][1]).std())

pairs = [('t8_h0_q0', 't8_h0_q0', 0.0), ('t8_h0_q025', 't8_h0_q0', 0.25),
         ('t8_h0_q1', 't8_h0_q0', 1.0), ('t8_h0_q4', 't8_h0_q0', 4.0),
         ('t8_hc_q025', 'q0', 0.25), ('t8_hc_q1', 'q0', 1.0),
         ('t8_hc_q2', 'q0', 2.0)]
T8['scaling'] = {}
for tag, btag, Qn in pairs:
    if not ok(tag) or not ok(btag):
        print('MISSING/EMPTY: %s (T8 skipped)' % tag)
        continue
    g = t8_gain(tag, screens(btag))
    T8['scaling'].setdefault(tag.split('_')[1], []).append((Qn, g))
    print('T8 %-12s Q=%.2f nC  G=%.3f' % (tag, Qn, g))

if T8.get('scaling'):
    fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.8))
    for key, lab, mk in [('h0', 'h=0 (no compression)', 'o'),
                         ('hc', 'h=-34.4 m$^{-1}$ (compressed)', 's')]:
        pts = sorted(T8['scaling'].get(key, []))
        if len(pts) > 1:
            q = [p[0] for p in pts]; y = [p[1]-1 for p in pts]
            ax[0].plot(q, y, mk+'-', label=lab)
    ax[0].axhline(0, color='k', lw=.8)
    ax[0].set_xlabel('bunch charge  [nC]'); ax[0].set_ylabel('$G-1$')
    ax[0].set_title('T8: collective term is large and charge-dependent')
    ax[0].legend(fontsize=7); ax[0].grid(alpha=.3)
    lab = ['entry', '$R_{56}$ only', '$R_{56}+T_{566}$', 'GPT exit']
    val = [B['q0'][0, 2], bR, bmap, bq0]
    bb = ax[1].bar(range(4), val, color=['0.8', 'C1', 'C2', 'C0'])
    for r_, v in zip(bb, val):
        ax[1].text(r_.get_x()+r_.get_width()/2, v+0.001, '%.4f' % v,
                   ha='center', fontsize=8)
    ax[1].set_xticks(range(4)); ax[1].set_xticklabels(lab, fontsize=8)
    ax[1].set_ylabel('$b(k_f)$ at B4 exit')
    ax[1].set_title('T8: $T_{566}$ (%.0f mm) is the 22%% kinematic washout'
                    % (T566_fit*1e3))
    ax[1].set_ylim(0, 0.09); ax[1].grid(alpha=.3, axis='y')
    fig.tight_layout(); fig.savefig(FIG+'fig7_collective.png', dpi=150)

EXPECT = ['s0', 's0_b1_0', 'q0', 'lsc', 't_csr', 'both', 'csr_40k', 'csr_100k',
          'csr_nfac_4', 'csr_npts_16', 'csr_prec_6', 't7_nfac2', 't7_np05',
          't4_rho10.35', 't4_rho20.70', 't4b_rho10.35', 't4b_rho20.70',
          'lsc_drift', 'lsc_drift_n48', 'lsc_drift_n64', 'lsc_drift_n128', 'lsc_drift_n256',
          'lsc_drift_tree', 'lsc_drift_dir', 'lsc_drift_box10', 'lsc_drift_n40k',
          'lsc_drift_lam100', 't8_h0_q0', 't8_h0_q025', 't8_h0_q1', 't8_h0_q4',
          't8_hc_q025', 't8_hc_q1', 't8_hc_q2']
missing = [t for t in EXPECT if not ok(t)]
if missing:
    print('MISSING/EMPTY runs (%d/%d): %s' % (len(missing), len(EXPECT), ' '.join(missing)))

out = dict(r56=r56, r56_form=r56_form, r56_thin=r56_thin,
           missing=missing, T6={k: {kk: vv for kk, vv in v.items()} for k, v in T6.items()},
           T7=Gmeas, T8={k: v for k, v in T8.items()},
           R56_s=res[:, 1].tolist(), R56_pos=res[:, 0].tolist(),
           sigz=[G.zrel(S[0][1]).std() for S in (q0,)],
           bL={t: B[t][:, 2].tolist() for t in B},
           G_coll={t: B[t][-1, 2]/B['q0'][-1, 2] for t in B},
           scaling={str(k): v for k, v in sc.items()})
json.dump(out, open(FIG+'summary.json', 'w'), indent=1)
print('figures written')
if missing:
    print('run.sh is incomplete: %d expected .gdf missing or empty' % len(missing))
    sys.exit(1)
