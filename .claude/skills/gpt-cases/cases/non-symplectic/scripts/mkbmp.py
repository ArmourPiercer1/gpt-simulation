"""Minimal 8-bit grayscale MS-Windows BMP writer (uncompressed, bottom-up).

No PIL needed.  Two uses in this case:
  * aperture masks  (white = pass, black = removed)
  * scatterbitmap angular probability maps (white = most probable kick)

Usage examples are at the bottom in __main__.
"""
import struct
import numpy as np


def write_gray_bmp(path, img):
    """img: 2D uint8 array, row 0 = TOP row of the picture."""
    img = np.asarray(img, dtype=np.uint8)
    h, w = img.shape
    row_bytes = (w + 3) // 4 * 4          # BMP rows padded to 4 bytes
    pad = row_bytes - w
    palette = b"".join(bytes((i, i, i, 0)) for i in range(256))
    off = 14 + 40 + len(palette)
    data = bytearray()
    for r in range(h - 1, -1, -1):        # bottom-up
        data += img[r].tobytes() + b"\x00" * pad
    filesize = off + len(data)
    hdr = struct.pack("<2sIHHI", b"BM", filesize, 0, 0, off)
    info = struct.pack("<IiiHHIIiiII", 40, w, h, 1, 8, 0, len(data),
                       2835, 2835, 256, 0)
    with open(path, "wb") as f:
        f.write(hdr + info + palette + data)
    return path
