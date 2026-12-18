"""Exact E-field of a uniformly charged finite cylinder, by direct quadrature.
Returns E_r, E_z at arbitrary axisymmetric probe points (r,z), beam centred at z=0,
radius A, half-length H, density rho."""
import numpy as np

EPS0 = 8.8541878128e-12

def _ring_ErEz(r, dz, rp):
    """field at (r,dz) from a unit-density ring of radius rp (per unit length drp*dzp... )
    integrate over phi numerically"""
    ph = np.linspace(0, 2*np.pi, 721)[:-1]
    dphi = 2*np.pi/720
    # source point (rp cos, rp sin, dz_src)
    rp2 = rp[:, None]
    dx = r - rp2*np.cos(ph)[None, :]
    dy = 0 - rp2*np.sin(ph)[None, :]
    R = np.sqrt(dx*dx + dy*dy + dz*dz)
    inv3 = 1.0/(R**3)
    return (dx*inv3).sum(axis=1)*dphi, (dz*inv3).sum(axis=1)*dphi

def E_cylinder(r, z, A=5e-3, H=10e-3, rho=1.821e-4, nz=400, nr=200):
    """E_r,E_z at radius r, height z for uniform cylinder r<A, |z|<H."""
    rp = (np.arange(nr)+0.5)*A/nr
    drp = A/nr
    zp = (np.arange(nz)+0.5)*(2*H)/nz - H
    dzp = 2*H/nz
    Er = 0.0; Ez = 0.0
    for zz in zp:
        a, b = _ring_ErEz(r, z-zz, rp)   # arrays over rp
        # volume weight: rho/(4 pi eps0) * 2 pi rp drp dzp
        w = rho/(4*np.pi*EPS0)*rp*drp*dzp
        Er += (a*w).sum()
        Ez += (b*w).sum()
    return Er, Ez

if __name__ == '__main__':
    A, H, rho = 5e-3, 10e-3, 1.8208e-4
    print('rho=%.5e  infinite-cyl slope=%.5e  E_r(a,inf)=%.5e'%(rho, rho/(2*EPS0), rho*A/(2*EPS0)))
    for z in [0.0, 5e-3, 9e-3]:
        for r in [2.5e-4, 1e-3, 2.5e-3, 4.5e-3, 4.999e-3, 5.001e-3, 7.5e-3]:
            Er, Ez = E_cylinder(r, z, A, H, rho, nz=200, nr=100)
            print('z=%.4f r=%.4f  Er=%.6e Ez=%.6e  Er/r=%.4e'%(z, r, Er, Ez, Er/r))
