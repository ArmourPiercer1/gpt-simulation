"""Pepper-pot reconstruction from a screen GDF.

Geometry: the mask sits AT the beam waist (z = 0), the screen is L2 downstream.
With the waist at the mask the local mean angle is zero, so each hole images to
itself (M = 1) and the pattern is the mask grid convolved with the local
divergence.  Only the pattern is used -- never the tracked angles:

    sigma_x(mask)   from the beamlet centroids/weights  (Gaussian fit + raw rms)
    sigma_x'(mask)  from the mean within-beamlet variance at the screen,
                    deconvolved for the hole (var = r^2/4 for a disk) and for the
                    Voronoi truncation at +-p/2 (a known geometric factor)
    eps_n           = gamma * sqrt(<x^2><x'^2> - <x x'>^2), <x x'> from the slope
                    of the centroid versus hole position

Usage: pp_recon.py file.gdf [hole_um] [pitch_um]
"""
import sys
import numpy as np
import easygdf
from scipy.stats import norm
from scipy.optimize import curve_fit

import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from pp_recon_lib import recon
from pp_recon_lib import norm
import numpy as np

f = sys.argv[1]
hole = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
pitch = float(sys.argv[3]) if len(sys.argv) > 3 else 150.0
v = recon(f, hole, pitch)
print(f"file             {f}")
print(f"L2 fixed 1.269 m  gamma 196.7  survivors {v['n']}  beamlets {v['n_beam']}")
print(f"sigma_x(mask)    rms {v['sx_rms']*1e6:8.2f} um   gauss-fit {v['sx_fit']*1e6:8.2f} um"
      f"   exact {v['sx_exact']*1e6:8.2f} um")
print(f"sigma_x'(mask)   pp {v['sxp_pp']*1e6:8.3f} urad   exact {v['sxp_exact']*1e6:8.3f} urad"
      f"   ratio {v['sxp_ratio']:.4f}")
print(f"  beamlet sigma at screen {v['beamlet_sigma']*1e6:7.2f} um  (truncated at"
      f" {v['tau']:.2f} sigma, correction {100*(1/__import__('pp_recon_lib').trunc_factor(v['tau'])-1):+.2f} %,"
      f" hole {v['hole_sigma']*1e6:.2f} um)")
print(f"<x x'>           pp {v['cov_pp']:+.3e} m   exact {v['cov_exact']:+.3e} m")
print(f"eps_n            rms-est <x^2>   {v["eps_rms"]*1e6:8.3f} um.rad  "
      f"({100*(v['eps_rms']/4e-6-1):+.1f} % vs input 4.000)")
print(f"                 gauss-fit <x^2> {v["eps_fit"]*1e6:8.3f} um.rad  "
      f"({100*(v['eps_fit']/4e-6-1):+.1f} %)")
print(f"                 gauss-fit, with <x x'> {v["eps_fit_cov"]*1e6:8.3f} um.rad"
      f"  ({100*(v['eps_fit_cov']/4e-6-1):+.1f} %)")
print(f"                 exact (angles)  {v["eps_exact"]*1e6:8.3f} um.rad  "
      f"({100*(v['eps_exact']/4e-6-1):+.1f} %)")
