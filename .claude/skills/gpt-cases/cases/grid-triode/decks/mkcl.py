"""Build an exact 1-D Child-Langmuir initial distribution for GPT (setfile input).

CL solution in a planar gap d with anode voltage V (cathode at 0):
    phi(z) = V (z/d)^(4/3)
    E(z)   = -(4V/3d) (z/d)^(1/3)
    v(z)   = v_a (z/d)^(2/3),  v_a = sqrt(2 e V / m)
    rho(z) = -(4 eps0 V / 9 d^(4/3)) z^(-2/3)      =>  dQ/dz = -I_CL / v(z)

Two modes:
  --mode fill   : particles spread over [z0, z1] with dN/dz ~ z^(-2/3), v = v(z)
  --mode stream : particles all at z0, birth times spread over [0, Tem*reps]

Usage: python mkcl.py out.gdf --mode fill --N 4000 --z0 1e-6 --z1 1.5e-4
"""
import argparse
import numpy as np
import easygdf

QE = 1.602176634e-19
ME = 9.1093837015e-31
C = 299792458.0
PI = np.pi
PERV = 2.334e-6  # A/V^1.5 per m^2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--mode", default="fill", choices=["fill", "stream"])
    ap.add_argument("--N", type=int, default=4000)
    ap.add_argument("--V", type=float, default=70.0)
    ap.add_argument("--d", type=float, default=1.5e-4)
    ap.add_argument("--R", type=float, default=4e-3)
    ap.add_argument("--z0", type=float, default=1e-6)
    ap.add_argument("--z1", type=float, default=1.5e-4)
    ap.add_argument("--jfac", type=float, default=1.0, help="multiplier on I_CL")
    ap.add_argument("--reps", type=float, default=6.0, help="stream: emission window in Tem")
    ap.add_argument("--seed", type=int, default=12345)
    ap.add_argument("--trans", default="disk", choices=["disk", "gauss", "square"])
    ap.add_argument("--Rsq", type=float, default=3.545e-3)
    ap.add_argument("--area", type=float, default=0.0, help="override emitting area for I_CL")
    ap.add_argument("--ntrunc", type=float, default=1.5)
    ap.add_argument("--profile", default="cl", choices=["cl", "uniform"],
                    help="cl: dN/dz ~ z^-2/3 and v(z); uniform: flat z, v(z)")
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)

    d, V, R = a.d, a.V, a.R
    if a.trans == "square":
        area = (2 * a.Rsq) ** 2
    else:
        area = PI * R ** 2
    if a.area > 0:
        area = a.area
    Icl = PERV * area / d ** 2 * V ** 1.5
    va = np.sqrt(2 * QE * V / ME)
    Tem = 3 * d / va
    z0, z1 = a.z0, a.z1

    N = a.N
    if a.trans == "square":
        x = (2 * rng.random(N) - 1) * a.Rsq
        y = (2 * rng.random(N) - 1) * a.Rsq
        phi = None
    elif a.trans == "disk":
        r = R * np.sqrt(rng.random(N))
    else:  # truncated gaussian, sigma = R/2, truncated at ntrunc sigma
        sig = R / 2
        u = rng.random(N)
        # sample a 2-D gaussian radius via inverse CDF, truncated at ntrunc*sig
        from scipy.special import gammaincinv
        r = sig * np.sqrt(2 * gammaincinv(1, u * (1 - np.exp(-a.ntrunc ** 2 / 2))))
    if a.trans != "square":
        phi = 2 * PI * rng.random(N)
        x, y = r * np.cos(phi), r * np.sin(phi)

    if a.mode == "fill":
        # N(z) ~ z^(1/3)  =>  z = z1 * u^3 mapped onto [z0,z1]
        u = rng.random(N)
        if a.profile == "cl":
            z = (z0 ** (1 / 3) + u * (z1 ** (1 / 3) - z0 ** (1 / 3))) ** 3
        else:
            z = z0 + u * (z1 - z0)
        t = np.zeros(N)
        # total charge from the CL column: Q = I_cl * Tem (times jfac)
        qtot = -a.jfac * Icl * Tem
        # for 'uniform' the same total charge is spread differently; keep it
        # honest by weighting to the same line charge at each z:
        #   dQ/dz = -I/v(z);  with equal weights that needs dN/dz ~ 1/v
    else:
        z = np.full(N, z0)
        qtot = -a.jfac * Icl * a.reps * Tem
        t = np.sort(rng.random(N)) * a.reps * Tem

    # velocity: uniform in time across the launch plane -> v = v(z)
    gamma = 1 + QE * V * (z / d) ** (4 / 3) / (ME * C ** 2)
    gbz = np.sqrt(gamma ** 2 - 1)

    q = np.full(N, -QE)
    m = np.full(N, ME)
    nmacro = np.abs(np.full(N, qtot / (N * QE)))

    easygdf.save_initial_distribution(
        a.out, x=x, y=y, z=z, GBx=np.zeros(N), GBy=np.zeros(N), GBz=gbz,
        t=t, m=m, q=q, nmacro=nmacro,
    )
    print(f"wrote {a.out}: N={N} mode={a.mode} profile={a.profile}")
    print(f"  Icl={Icl:.4f} A  Tem={Tem:.4e} s  qtot={qtot:.4e} C  "
          f"nmacro={nmacro[0]:.4e}")
    # "Cathode" pins a Dirichlet plane at z=0; the FAR plane sits at
    # mean_z + Nstd*sigma_z.  Print the Nstd that puts it on the anode:
    nstd = (d - z.mean()) / z.std()
    print(f"  z: mean={z.mean()*1e6:.2f} um  sigma={z.std()*1e6:.2f} um")
    print(f"  --> use  \"MeshBoxSize\",{nstd:.3f}  in the spacecharge3Dmesh line "
          f"(far plane lands on z=d)")


if __name__ == "__main__":
    main()
