#!/usr/bin/env python3
"""Build the six Roland-Garros posters for the room (src/keepsakes.js) from pictures of the originals.

    python3 tools/build-rg-posters.py <folder with the downloads>

The folder holds one picture per poster, named as in SOURCES below (where each one came from). Each is
trimmed, its paper evened out if it was photographed rather than scanned, set on a white mount with a
hairline bevel round the window, and saved as assets/posters/rg-<year>.jpg, 1600 px tall.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

SOURCES = {
    # year: (file, crop box or None, white point or None, where it came from)
    1980: ('1980-adami.jpg', None, None, 'rolandgarros.com, "Three emblematic Roland-Garros posters" (Galerie Lelong / FFT)'),
    1981: ('1981-arroyo.jpg', None, None, 'galerie123.com, original vintage poster 38186'),
    1982: ('1982-folon.jpg', None, None, 'galerie123.com, original vintage poster 38183'),
    1984: ('1984-aillaud.jpg', (21, 44, 1059, 1394), None, 'blog.mytennislessons.com, "36 Years of French Open Poster Art"'),
    1991: ('1991-miro.jpg', (6, 4, 913, 1196), 184, 'Google Arts & Culture, International Tennis Hall of Fame'),
    2025: ('2025-mathieu.jpg', None, None, 'rolandgarros.com, "2025 official poster: Marc-Antoine Mathieu"'),
}
MOUNT = (246, 241, 230)
H = 1600  # the finished picture's height, mount included


def build(src: Path, out: Path):
    for year, (name, box, white, _) in SOURCES.items():
        im = Image.open(src / name).convert('RGB')
        if box:
            im = im.crop(box)
        if white:  # a photograph of the paper: lift its grey to white, colours with it
            k = 248 / white
            im = im.point(lambda v: min(255, round(v * k)))
        inner_h = H - 2 * round(H * 0.085 * im.width / im.height)  # the mount's border, 8.5 % of the width
        im = im.resize((round(im.width * inner_h / im.height), inner_h), Image.LANCZOS)
        m = (H - inner_h) // 2
        canvas = Image.new('RGB', (im.width + 2 * m, H), MOUNT)
        canvas.paste(im, (m, m))
        d = ImageDraw.Draw(canvas)
        d.rectangle((m - 2, m - 2, m + im.width + 1, m + im.height + 1), outline=(120, 104, 84), width=2)  # the bevel's shadow
        d.rectangle((m - 7, m - 7, m + im.width + 6, m + im.height + 6), outline=(255, 255, 255), width=3)  # and its cut edge
        canvas.save(out / f'rg-{year}.jpg', quality=84, optimize=True, progressive=True)
        print(year, canvas.size)


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(__file__).resolve().parent.parent / 'assets' / 'posters')
