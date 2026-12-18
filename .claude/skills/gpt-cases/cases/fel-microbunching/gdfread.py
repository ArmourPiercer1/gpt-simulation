import numpy as np, easygdf

C = 2.99792458e8

def load(path, kind='position'):
    """Return list of (group_value, {name: ndarray}) for screen (kind='position')
    or tout/snapshot (kind='time') blocks."""
    d = easygdf.load(path)
    out = []
    for b in d['blocks']:
        if b['name'] != kind:
            continue
        arrs = {c['name']: np.asarray(c['value']) for c in b['children']}
        out.append((float(b['value']), arrs))
    out.sort(key=lambda x: x[0])
    return out

def scalars(path):
    d = easygdf.load(path)
    return {b['name']: b['value'] for b in d['blocks']
            if b['name'] not in ('@logo', 'position', 'time')}

def zrel(a):
    """longitudinal position relative to bunch centroid at a screen, from crossing time."""
    t = a['t']
    return -C * (t - np.median(t))

def bunching(z, k, nfft=1 << 16):
    """b(k) = |sum exp(i k z)| / N   (exact DFT at requested k, no binning)."""
    return abs(np.exp(1j * k * z).sum()) / len(z)

def spectrum(z, nfft=1 << 15):
    """FFT of the unbinned z-histogram (linear grid), normalised: b(k)=|FFT|/N.
    With linear-grid FFT of an unbinned set this equals |sum exp(ikz)|/N exactly."""
    L = z.max() - z.min()
    pad = 4.0
    zmin = z.mean() - pad * L / 2
    zmax = z.mean() + pad * L / 2
    return zmin, zmax

def fft_b(z, nbins=None, pad=4):
    """Binned FFT: bins over [mean-pad*L/2, mean+pad*L/2] with a fixed width so that the
    same k grid is used at every screen.  Returns (k, b)."""
    L = z.std() * 2
    if nbins is None:
        nbins = 2048
    lo = z.mean() - pad * L
    hi = z.mean() + pad * L
    h, edges = np.histogram(z, bins=nbins, range=(lo, hi))
    k = 2 * np.pi * np.fft.rfftfreq(nbins, d=(hi - lo) / nbins)
    b = np.abs(np.fft.rfft(h)) / h.sum()
    return k, b
