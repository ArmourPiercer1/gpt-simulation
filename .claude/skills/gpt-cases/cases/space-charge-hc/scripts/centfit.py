import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gdfload import frames
f = frames(sys.argv[1] if len(sys.argv) > 1 else 'cent.gdf')
b=0.11886986; g=1.0071414; bg=b*g
mp=1.67262192369e-27; c=2.99792458e8; q=1.602176634e-19
Brho=bg*mp*c/q; L=0.84; Lq=0.10
def A_of(k,Ls):
    if k==0: return np.array([[1,Ls],[0,1]])
    kk=np.sqrt(abs(k))
    if k>0: return np.array([[np.cos(kk*Ls),np.sin(kk*Ls)/kk],[-kk*np.sin(kk*Ls),np.cos(kk*Ls)]])
    return np.array([[np.cosh(kk*Ls),np.sinh(kk*Ls)/kk],[kk*np.sinh(kk*Ls),np.cosh(kk*Ls)]])
def Mto(s,G):
    segs=[(0.0,0.1,G/Brho),(0.1,0.42,0),(0.42,0.52,-G/Brho),(0.52,0.84,0)]
    M=np.eye(2); n=int(np.floor(s/L+1e-12)); rem=s-n*L
    for _ in range(n):
        for z0,z1,k in segs: M=A_of(k,z1-z0)@M
    for z0,z1,k in segs:
        a=z0; bb=min(z1,rem)
        if bb<=a: continue
        M=A_of(k,bb-a)@M
        if bb>=rem: break
    return M
xs=np.array([d['x'].mean() for d in f]); xps=np.array([(d['Bx']/d['Bz']).mean() for d in f])
ss=np.array([(d['t']-f[0]['t'])*b*c for d in f])
print('  s    x_meas   xp_meas   x_model(10) xp_model(10)')
for i in [2,4,6,8,16,24,32,40,48]:
    M=Mto(ss[i],10.0); print('%6.1f %9.3e %9.3e   %9.3e %9.3e'%(ss[i]*1e3,xs[i],xps[i],M[0,0]*1e-3,M[1,0]*1e-3))
print('period: meas M11=%.4f M21=%.4f'%(xs[8]/1e-3,xps[8]/1e-3))
for G in [9.0,9.25,9.5,9.75,10.0,10.25]:
    M=Mto(L,G); print('G=%.2f model M11=%.4f M21=%.4f'%(G,M[0,0],M[1,0]))
# fit G
from scipy.optimize import minimize_scalar
def cost(G):
    M=Mto(L,G); return (M[0,0]-xs[8]/1e-3)**2+(M[1,0]-xps[8]/1e-3)**2
r=minimize_scalar(cost,bounds=(8,12),method='bounded')
print('best fit G=%.3f  M11=%.4f M21=%.4f'%(r.x,Mto(L,r.x)[0,0],Mto(L,r.x)[1,0]))
