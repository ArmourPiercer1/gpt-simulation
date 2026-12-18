"""Build the bitmaps used by the non-symplectic case.

  mcs_gauss.bmp     800x800, grey = 255*exp(-r^2/(2*sig_pix^2)), sig_pix = 60 px.
                    Fed to scatterbitmap as the angular probability map; the kick
                    scale is set by xres = gamma*beta*theta0 / 60.

  pp20_<p>um.bmp    pepper-pot mask, 33x33 holes, 150 um pitch, 20 um holes,
                    pixel size <p> um.  pp50_<p>um.bmp uses 50 um holes.
                    Fed to `aperture` (<128 = removed).

Bitmap index conventions (from the GPT sources, and they differ!):
  aperture.c      pixel i is centred at x = (i - N//2)*res           -> use ODD N
  scatterbitmap.c pixel i is centred at x = (i + 0.5 - N/2)*res     -> use EVEN N
"""
import os
import numpy as np
from mkbmp import write_gray_bmp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "decks", "bmps")

SIG_PIX = 60.0
NB = 800                                    # even -> symmetric for scatterbitmap


def scatter_map():
    i = np.arange(NB)
    d = (i + 0.5) - NB / 2.0
    X, Y = np.meshgrid(d, d)                # X = column (x-kick), Y = row (y-kick)
    g = np.exp(-(X ** 2 + Y ** 2) / (2 * SIG_PIX ** 2))
    img = np.round(255 * g).astype(np.uint8)
    # exact discrete rms of the realised distribution (grey-weighted, + in-pixel
    # uniform variance res^2/12 which is 1 px^2/12), as a sanity number
    w = img.astype(float) + 1e-300
    sig2 = (w * (X ** 2 + Y ** 2)).sum() / w.sum() + 1.0 / 12.0
    write_gray_bmp(os.path.join(OUT, "mcs_gauss.bmp"), img)
    return np.sqrt(sig2)                    # in pixels


def pepperpot(hole_um, pix_um, pitch_um=150.0, nhole=33, span_um=5010.0):
    n = int(round(span_um / pix_um))
    if n % 2 == 0:
        n += 1
    c = n // 2
    yy, xx = np.mgrid[0:n, 0:n]
    x = (xx - c) * pix_um
    y = (yy - c) * pix_um
    r = np.hypot(x, y)
    # distance to the nearest hole centre
    kx = np.round(x / pitch_um) * pitch_um
    ky = np.round(y / pitch_um) * pitch_um
    kx = np.clip(kx, -pitch_um * (nhole // 2), pitch_um * (nhole // 2))
    ky = np.clip(ky, -pitch_um * (nhole // 2), pitch_um * (nhole // 2))
    inside = np.hypot(x - kx, y - ky) <= hole_um / 2.0
    inside &= (np.abs(kx) <= pitch_um * (nhole // 2) + 1e-9)
    inside &= (np.abs(ky) <= pitch_um * (nhole // 2) + 1e-9)
    img = np.where(inside, 255, 0).astype(np.uint8)
    name = f"pp{int(hole_um)}_{pix_um:g}um.bmp".replace(".", "_") \
        if False else f"pp{int(hole_um)}_{str(pix_um).replace('.','p')}um.bmp"
    write_gray_bmp(os.path.join(OUT, name), img)
    return name, n


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    print("mcs_gauss.bmp sigma =", round(scatter_map(), 3), "px")
    for hole in (20.0, 50.0):
        for pix in (10.0, 5.0, 2.5):
            print(*pepperpot(hole, pix))
