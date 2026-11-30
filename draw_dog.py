#!/usr/bin/env python3
"""Local generator for the Cutest Dog Picture Showdown entry image.

Runs on this machine only (needs Pillow) and writes ``entry.png`` next
to this file. The submitted ``main.py`` is stdlib-only: the make.fun
sandbox has no Pillow, so it just copies the committed ``entry.png``
to ``$MAKEFUN_OUTPUT_DIR/entry.png``.

Deterministic: fixed seed, no timestamps, no randomness outside the
seeded generator — re-running this script reproduces ``entry.png``
byte for byte.

makefun anchor 0954b127dc258c1029370bb155e4f0753503cbc8 round 34423401

The picture: a golden-retriever puppy portrait, head big and centred,
huge dark eyes, floppy ears, pink tongue out in a happy pant, red
polka-dot bandana, on a warm sunny-cream background with a butterfly.
No text, no watermark.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = H = 1024 * S

FUR = (232, 169, 79)
FUR_DARK = (206, 138, 48)
FUR_LIGHT = (245, 200, 120)
CREAM = (255, 241, 214)
EAR = (178, 110, 38)
EAR_INNER = (214, 150, 84)
NOSE = (74, 48, 32)
EYE = (46, 28, 18)
TONGUE = (244, 130, 148)
TONGUE_DARK = (226, 96, 120)
BANDANA = (214, 69, 65)
BANDANA_DARK = (178, 48, 48)

rng = random.Random(20261201)


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- warm cream background, vertical gradient + sun glow ----
    top = (255, 243, 214)
    bottom = (255, 214, 150)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)],
               fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.55, -H * 0.35, W * 1.35, H * 0.45], fill=(255, 236, 170, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(120 * S // 2))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- soft bokeh dots ----
    for (bx, by, br, col, al) in [
        (0.12, 0.18, 0.035, (255, 255, 255), 90),
        (0.88, 0.14, 0.028, (255, 255, 255), 80),
        (0.06, 0.55, 0.022, (255, 220, 160), 70),
        (0.94, 0.52, 0.030, (255, 255, 255), 70),
        (0.85, 0.82, 0.020, (255, 255, 255), 60),
    ]:
        ellipse(d, [W * (bx - br), H * (by - br), W * (bx + br), H * (by + br)],
                fill=col + (al,))

    # ---- ground shadow ----
    ellipse(d, [W * 0.22, H * 0.845, W * 0.78, H * 0.925], fill=(190, 130, 60, 70))

    cx = W * 0.5
    # ---- body (sitting, mostly behind head) ----
    ellipse(d, [cx - W * 0.235, H * 0.60, cx + W * 0.235, H * 0.92], fill=FUR)
    # chest patch
    ellipse(d, [cx - W * 0.115, H * 0.63, cx + W * 0.115, H * 0.90], fill=CREAM)
    # front paws
    for sgn in (-1, 1):
        px = cx + sgn * W * 0.115
        ellipse(d, [px - W * 0.075, H * 0.845, px + W * 0.075, H * 0.925], fill=FUR_LIGHT)
        ellipse(d, [px - W * 0.055, H * 0.855, px + W * 0.055, H * 0.915], fill=CREAM)
        for k in (-1, 0, 1):
            x0 = px + k * W * 0.028
            d.line([(x0, H * 0.885), (x0, H * 0.915)], fill=(180, 120, 50, 160), width=3 * S)

    # ---- bandana ----
    d.polygon([(cx - W * 0.20, H * 0.615), (cx + W * 0.20, H * 0.615),
               (cx + W * 0.13, H * 0.70), (cx, H * 0.745), (cx - W * 0.13, H * 0.70)],
              fill=BANDANA)
    d.polygon([(cx - W * 0.20, H * 0.615), (cx + W * 0.20, H * 0.615),
               (cx + W * 0.175, H * 0.645), (cx - W * 0.175, H * 0.645)], fill=BANDANA_DARK)
    for (dx, dy) in [(-0.13, 0.655), (0.13, 0.655), (-0.06, 0.69), (0.06, 0.69), (0.0, 0.715)]:
        ellipse(d, [W * (0.5 + dx) - 7 * S, H * dy - 7 * S,
                    W * (0.5 + dx) + 7 * S, H * dy + 7 * S], fill=(255, 255, 255))

    # ---- floppy ears (behind head): soft rotated ellipses, drooping ----
    for sgn in (-1, 1):
        ear_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ed = ImageDraw.Draw(ear_layer)
        ex = cx + sgn * W * 0.235
        ed.ellipse([ex - W * 0.085, H * 0.20, ex + W * 0.085, H * 0.55], fill=EAR)
        ed.ellipse([ex - sgn * W * 0.015 - W * 0.05, H * 0.26,
                    ex - sgn * W * 0.015 + W * 0.05, H * 0.50], fill=EAR_INNER)
        ear_layer = ear_layer.rotate(sgn * 18, resample=Image.BICUBIC,
                                     center=(ex, H * 0.30))
        img = Image.alpha_composite(img.convert("RGBA"), ear_layer).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")

    # ---- head ----
    ellipse(d, [cx - W * 0.235, H * 0.155, cx + W * 0.235, H * 0.625], fill=FUR)
    # forehead: plain, clean fur (no tuft — it read as a sprout)
    # muzzle
    ellipse(d, [cx - W * 0.135, H * 0.40, cx + W * 0.135, H * 0.575], fill=CREAM)
    ellipse(d, [cx - W * 0.10, H * 0.44, cx + W * 0.10, H * 0.56], fill=(255, 246, 226))

    # ---- eyes (big, bright) ----
    for sgn in (-1, 1):
        ex = cx + sgn * W * 0.115
        ey = H * 0.315
        ellipse(d, [ex - W * 0.052, ey - H * 0.052, ex + W * 0.052, ey + H * 0.052],
                fill=(255, 255, 255))
        ellipse(d, [ex - W * 0.042, ey - H * 0.042, ex + W * 0.042, ey + H * 0.042],
                fill=EYE)
        ellipse(d, [ex - W * 0.020, ey - H * 0.030, ex + W * 0.020, ey + H * 0.010],
                fill=(255, 255, 255))
        ellipse(d, [ex + W * 0.022, ey + H * 0.018, ex + W * 0.032, ey + H * 0.028],
                fill=(255, 255, 255, 200))
        # happy upper lid line
        d.arc([ex - W * 0.055, ey - H * 0.075, ex + W * 0.055, ey + H * 0.035],
              start=180, end=360, fill=FUR_DARK, width=4 * S)
        # eyebrow tuft
        d.arc([ex - W * 0.045, ey - H * 0.105, ex + W * 0.045, ey - H * 0.055],
              start=200, end=340, fill=FUR_DARK, width=4 * S)

    # ---- blush ----
    for sgn in (-1, 1):
        bx = cx + sgn * W * 0.175
        ellipse(d, [bx - W * 0.038, H * 0.415, bx + W * 0.038, H * 0.455],
                fill=(244, 150, 130, 110))

    # ---- nose: rounded, soft ----
    ellipse(d, [cx - W * 0.05, H * 0.415, cx + W * 0.05, H * 0.46], fill=NOSE)
    d.polygon([(cx - W * 0.032, H * 0.45), (cx + W * 0.032, H * 0.45),
               (cx, H * 0.475)], fill=NOSE)
    ellipse(d, [cx - W * 0.028, H * 0.418, cx - W * 0.004, H * 0.436],
            fill=(255, 255, 255, 170))

    # ---- mouth + tongue (happy pant) ----
    d.arc([cx - W * 0.075, H * 0.46, cx, H * 0.53], start=10, end=170,
          fill=(120, 70, 40), width=4 * S)
    d.arc([cx, H * 0.46, cx + W * 0.075, H * 0.53], start=10, end=170,
          fill=(120, 70, 40), width=4 * S)
    # tongue
    d.rounded_rectangle([cx - W * 0.045, H * 0.50, cx + W * 0.045, H * 0.615],
                        radius=45 * S, fill=TONGUE)
    d.line([(cx, H * 0.52), (cx, H * 0.60)], fill=TONGUE_DARK, width=3 * S)

    # ---- whisker dots ----
    for sgn in (-1, 1):
        for (dx, dy) in [(0.075, 0.47), (0.095, 0.50), (0.075, 0.53)]:
            ellipse(d, [W * (0.5 + sgn * dx) - 2 * S, H * dy - 2 * S,
                        W * (0.5 + sgn * dx) + 2 * S, H * dy + 2 * S],
                    fill=(150, 100, 50, 140))

    # ---- fur speckles (seeded, deterministic) ----
    for _ in range(260):
        ang = rng.uniform(0, 2 * math.pi)
        rr = rng.uniform(0.05, 0.23)
        x = cx + math.cos(ang) * rr * W
        y = H * 0.39 + math.sin(ang) * rr * H * 0.85
        # keep speckles on the head/body fur, off the face features
        if abs(x - cx) < W * 0.14 and H * 0.40 < y < H * 0.58:
            continue
        if abs(x - cx) < W * 0.16 and H * 0.24 < y < H * 0.40:
            continue
        r = rng.uniform(1.0, 2.2) * S
        col = FUR_LIGHT if rng.random() < 0.5 else FUR_DARK
        ellipse(d, [x - r, y - r, x + r, y + r], fill=col + (70,))

    # ---- butterfly (top right): rounded wings ----
    bxx, byy = W * 0.82, H * 0.16
    for sgn in (-1, 1):
        x0, x1 = sorted((bxx + sgn * W * 0.005, bxx + sgn * W * 0.052))
        ellipse(d, [x0, byy - H * 0.038, x1, byy + H * 0.005], fill=(255, 170, 200))
        x0, x1 = sorted((bxx + sgn * W * 0.005, bxx + sgn * W * 0.04))
        ellipse(d, [x0, byy + H * 0.005, x1, byy + H * 0.038], fill=(255, 120, 170))
    d.line([(bxx, byy - H * 0.02), (bxx, byy + H * 0.045)], fill=(90, 60, 40), width=3 * S)
    d.arc([bxx - W * 0.012, byy - H * 0.035, bxx, byy - H * 0.015],
          start=180, end=270, fill=(90, 60, 40), width=2 * S)
    d.arc([bxx, byy - H * 0.035, bxx + W * 0.012, byy - H * 0.015],
          start=270, end=360, fill=(90, 60, 40), width=2 * S)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
