#!/usr/bin/env python3
"""Turn a green-screen generation into a fish-sticker WebP.

Pipeline (see docs/how-the-stickers-are-made.md):
  chroma-key the pure-green background -> despill edges -> crop ->
  add a uniform white die-cut outline -> scale long edge to 1000 px -> WebP.

Usage:
  python3 scripts/make_sticker.py RAW_IMAGE stickers/<Order>/<Family>/<Genus>_<species>.webp
"""
import sys
import numpy as np
from PIL import Image, ImageFilter


def make_sticker(src: str, out: str) -> None:
    im = Image.open(src).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    greenness = g - np.maximum(r, b)
    alpha = np.clip((greenness - 10) * 8, 0, 255)
    fg = (255 - alpha).astype(np.uint8)
    # despill: cap the green channel near edges so no green fringe survives
    out_rgb = a.copy()
    out_rgb[:, :, 1] = np.minimum(out_rgb[:, :, 1], np.maximum(out_rgb[:, :, 0], out_rgb[:, :, 2]) + 30)
    img = Image.fromarray(np.dstack([out_rgb.astype(np.uint8), fg]).astype(np.uint8), "RGBA")
    mask = img.split()[3].point(lambda v: 255 if v > 40 else 0)
    img = img.crop(mask.getbbox())
    silhouette = img.split()[3].point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(21))
    canvas = Image.new("RGBA", img.size, (0, 0, 0, 0))
    canvas.paste(Image.new("RGBA", img.size, (255, 255, 255, 255)), (0, 0), silhouette)
    canvas.alpha_composite(img)
    w, h = canvas.size
    s = 1000 / max(w, h)
    canvas = canvas.resize((round(w * s), round(h * s)), Image.LANCZOS)
    canvas.save(out, "WEBP", quality=90, method=6)
    print(f"saved {out} {canvas.size}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    make_sticker(sys.argv[1], sys.argv[2])
