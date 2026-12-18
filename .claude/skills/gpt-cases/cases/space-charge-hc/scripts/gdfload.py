import easygdf, numpy as np

MC_OVER_Q = 938.27208816e6/2.99792458e8   # E[V/m] = MC_OVER_Q * dp_norm/dt  (=3.1299 for protons)

def frames(path):
    """-> list of (t, dict of columns) for every tout/screen frame."""
    f = easygdf.load(path)
    out = []
    for b in f['blocks']:
        if b['name'] == 'time':
            d = {c['name']: np.asarray(c['value']) for c in b['children']}
            d['t'] = float(b['value'])
            out.append(d)
    return out

def E_from_kick(a, b):
    """(Ex,Ey) in V/m from the normalised-momentum change between frames a and b."""
    dt = b['t'] - a['t']
    return MC_OVER_Q*(b['Bx']-a['Bx'])/dt, MC_OVER_Q*(b['By']-a['By'])/dt, dt

def Er_direct(f):
    r = np.hypot(f['x'], f['y'])
    return (f['fEx']*f['x'] + f['fEy']*f['y'])/np.maximum(r,1e-18)
