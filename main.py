#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Draws one 1024x1024 picture-book frame with PIL: a huge orange tabby sits
squarely on a keyboard, one paw still planted on a glowing red ENTER key,
the other raised in a "who, me?" shrug, wide innocent eyes on the viewer,
while the monitor behind it shows the gibberish email it just sent the boss:
"asdfghjkl;;;; / I QUIT!!!!" with a red SENT stamp.

Writes /output/entry.png (or argv[1] if given). Gate: PNG, 1024x1024,
<= 1 MiB. Rendered at 2x and downscaled for clean edges.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor; all coordinates below are in 1024-space
W = H = 1024

INK = (30, 42, 56)
TEAL_DARK = (16, 74, 84)
TEAL = (23, 107, 117)
CREAM = (255, 243, 214)
ORANGE = (245, 146, 44)
ORANGE_DARK = (214, 104, 24)
ORANGE_LIGHT = (255, 183, 92)
PINK = (244, 114, 140)
RED = (220, 48, 49)
KEY = (238, 234, 222)
KEY_DARK = (196, 198, 204)


def font(size, bold=True, mono=False):
    names = []
    if mono:
        names += ["DejaVuSansMono-Bold.ttf", "LiberationMono-Bold.ttf"]
    elif bold:
        names += ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"]
    else:
        names += ["DejaVuSans.ttf", "LiberationSans-Regular.ttf"]
    roots = [
        "/usr/share/fonts/truetype/dejavu/",
        "/usr/share/fonts/truetype/liberation/",
        "/usr/share/fonts/",
    ]
    for root in roots:
        for name in names:
            path = root + name
            if os.path.exists(path):
                return ImageFont.truetype(path, size * S)
    return ImageFont.load_default()


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), TEAL)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def box(self, b):
        return [v * S for v in b]

    def ellipse(self, b, fill, outline=INK, width=9):
        self.d.ellipse(self.box(b), fill=fill, outline=outline, width=width * S)

    def rrect(self, b, radius, fill, outline=INK, width=8):
        self.d.rounded_rectangle(
            self.box(b), radius=radius * S, fill=fill,
            outline=outline, width=width * S,
        )

    def poly(self, pts, fill, outline=INK, width=9):
        p = [(x * S, y * S) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if outline:
            self.d.line(p + [p[0]], fill=outline, width=width * S, joint="curve")

    def line(self, pts, fill, width=10):
        p = [(x * S, y * S) for x, y in pts]
        self.d.line(p, fill=fill, width=width * S, joint="curve")
        for x, y in (p[0], p[-1]):
            r = width * S / 2
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def arc(self, b, start, end, fill=INK, width=9):
        self.d.arc(self.box(b), start, end, fill=fill, width=width * S)

    def text(self, xy, s, fnt, fill, anchor="mm"):
        self.d.text((xy[0] * S, xy[1] * S), s, font=fnt, fill=fill, anchor=anchor)


def draw_background(c):
    # Vertical teal gradient wall.
    for y in range(H):
        t = y / H
        col = tuple(int(TEAL_DARK[i] + (TEAL[i] - TEAL_DARK[i]) * t) for i in range(3))
        c.d.line([(0, y * S), (W * S, y * S)], fill=col, width=S)
    # Soft glow behind the monitor.
    for r, alpha in [(560, 26), (470, 34), (390, 42)]:
        c.d.ellipse(c.box([512 - r, 300 - r, 512 + r, 300 + r]),
                    fill=(255, 240, 190, alpha))
    # A few wall dots, kept subtle so the gag stays the loudest thing.
    for x, y in [(60, 620), (950, 600), (90, 120), (945, 130), (55, 380), (970, 380)]:
        c.ellipse([x - 10, y - 10, x + 10, y + 10], (255, 255, 255, 60),
                  outline=None, width=1)


def draw_monitor(c):
    # Stand (mostly hidden behind the cat, edges peek out).
    c.poly([(462, 470), (562, 470), (592, 560), (432, 560)], INK)
    # Frame and glowing screen.
    c.rrect([64, 34, 960, 478], 34, INK, outline=INK, width=6)
    c.rrect([94, 62, 930, 450], 22, CREAM, outline=None, width=1)
    # Window bar with three dots.
    c.line([(94, 118), (930, 118)], (222, 205, 170), width=5)
    for i, col in enumerate([RED, (245, 180, 44), (62, 184, 110)]):
        x = 132 + i * 44
        c.ellipse([x - 14, 76, x + 14, 104], col, outline=None, width=1)
    c.text((560, 90), "NEW EMAIL", font(34), (140, 125, 95))
    # The crime, in letters big enough for a thumbnail. "I QUIT!!!!" sits
    # above the cat's ears so the twist is never hidden by the denial.
    c.text((128, 156), "TO: BOSS", font(54), INK, anchor="lm")
    c.text((128, 222), "asdfghjkl;;;;", font(62, mono=True), TEAL_DARK, anchor="lm")
    c.text((128, 302), "I QUIT!!!!", font(88), RED, anchor="lm")
    c.text((128, 382), "qwerrttyuiop|", font(54, mono=True), TEAL_DARK, anchor="lm")
    # SENT stamp, rotated, top-right of the screen.
    stamp = Image.new("RGBA", (316 * S, 122 * S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([8 * S, 8 * S, 308 * S, 114 * S], radius=18 * S,
                         outline=RED + (255,), width=10 * S)
    sd.text((158 * S, 62 * S), "SENT", font=font(70), fill=RED + (255,), anchor="mm")
    stamp = stamp.rotate(12, expand=True, resample=Image.BICUBIC)
    c.img.paste(stamp, (int(618 * S), int(116 * S)), stamp)
    c.d = ImageDraw.Draw(c.img, "RGBA")


def draw_keyboard(c):
    # Desk edge.
    c.d.rectangle(c.box([0, 700, 1024, 1024]), fill=(120, 74, 44))
    c.line([(0, 700), (1024, 700)], (90, 52, 30), width=8)
    # Keyboard body in slight perspective.
    c.poly([(96, 716), (928, 716), (1006, 1006), (18, 1006)],
           (52, 60, 78), outline=INK, width=10)
    # Key rows peeking out on both sides of the cat.
    rows = [
        (736, 46, "QWERTYUIOP"),
        (796, 52, "ASDFGHJKL;"),
        (862, 58, "ZXCVBNM,."),
    ]
    for y, h, letters in rows:
        n = len(letters)
        kw = 82
        x0 = 512 - (n * kw) / 2
        for i, ch in enumerate(letters):
            x = x0 + i * kw
            pressed = ch in "ASDF" and y == 796
            c.rrect([x + 4, y, x + kw - 4, y + h], 10,
                    (255, 214, 120) if pressed else KEY,
                    outline=INK, width=5)
            c.text((x + kw / 2, y + h / 2 + 2), ch, font(30), (90, 95, 110))
    # Spacebar along the front, cat's hind paws resting on it.
    c.rrect([300, 936, 724, 992], 14, KEY, outline=INK, width=6)
    # The big red ENTER key the right paw is still planted on.
    for r, alpha in [(150, 50), (118, 70)]:
        c.d.ellipse(c.box([838 - r, 858 - r * 0.62, 838 + r, 858 + r * 0.62]),
                    fill=(255, 90, 70, alpha))
    c.rrect([726, 806, 952, 912], 16, RED, outline=INK, width=8)
    # Label along the bottom edge, clear of the paw planted above it.
    c.text((940, 886), "ENTER", font(38), (255, 255, 255), anchor="rm")


def draw_tail(c):
    # Tail curling around the left side of the keyboard, tip flicking up.
    # Kept slimmer than the arms so it never reads as a third paw.
    pts = [(320, 918), (210, 958), (118, 936), (72, 856), (82, 766)]
    c.line(pts, INK, width=52)
    c.line(pts, ORANGE, width=38)
    for x, y in [(150, 940), (92, 888), (78, 820)]:
        c.line([(x - 17, y - 6), (x + 18, y + 8)], ORANGE_DARK, width=11)
    c.ellipse([56, 726, 110, 786], ORANGE_LIGHT)


def draw_cat_body(c):
    # Haunches + torso sitting squarely on the keys.
    c.ellipse([252, 580, 772, 972], ORANGE)
    c.ellipse([392, 690, 632, 960], CREAM, outline=None, width=1)
    # Side stripes.
    for x, y, dx in [(292, 720, 46), (284, 790, 52), (732, 720, -46), (740, 790, -52)]:
        c.line([(x, y), (x + dx, y + 16)], ORANGE_DARK, width=15)
    # Hind paws planted on the spacebar, toes showing.
    for cx in (352, 672):
        c.ellipse([cx - 78, 900, cx + 78, 982], ORANGE_LIGHT)
        for dx in (-38, 0, 38):
            c.line([(cx + dx, 918), (cx + dx, 946)], INK, width=7)


def draw_raised_paw(c):
    # Left arm raised in a shrug, pink toe beans facing the viewer:
    # the universal cat gesture for "who, me?"
    c.line([(330, 700), (238, 612)], INK, width=92)
    c.line([(330, 700), (238, 612)], ORANGE, width=74)
    c.ellipse([158, 486, 316, 644], ORANGE_LIGHT)
    c.ellipse([202, 562, 272, 626], PINK, outline=INK, width=6)
    for cx, cy in [(196, 528), (237, 508), (278, 528)]:
        c.ellipse([cx - 22, cy - 26, cx + 22, cy + 26], PINK,
                  outline=INK, width=6)


def draw_planted_paw(c):
    # Right arm reaching down, paw still flat on the ENTER key.
    c.line([(688, 720), (778, 810)], INK, width=92)
    c.line([(688, 720), (778, 810)], ORANGE, width=74)
    c.ellipse([700, 764, 862, 866], ORANGE_LIGHT)
    for dx in (-44, 0, 44):
        c.line([(781 + dx, 786), (781 + dx, 818)], INK, width=7)
    # Little "press" starbursts where paw meets key.
    for x, y in [(706, 770), (892, 762)]:
        for dx, dy in [(-26, 0), (26, 0), (0, -26), (0, 26),
                       (-18, -18), (18, -18), (-18, 18), (18, 18)]:
            c.line([(x + dx * 0.45, y + dy * 0.45), (x + dx, y + dy)],
                   (255, 205, 60), width=9)


def draw_head(c):
    # Ears, one slightly folded back in alarm.
    c.poly([(330, 500), (306, 330), (470, 410)], ORANGE)
    c.poly([(694, 500), (726, 344), (554, 410)], ORANGE)
    c.poly([(344, 466), (334, 378), (424, 420)], PINK, outline=None, width=1)
    c.poly([(680, 466), (700, 390), (600, 420)], PINK, outline=None, width=1)
    # Head.
    c.ellipse([286, 392, 738, 752], ORANGE)
    # Cream muzzle.
    c.ellipse([402, 596, 622, 736], CREAM, outline=None, width=1)
    # Forehead stripes.
    for dx in (-70, 0, 70):
        c.line([(512 + dx, 424), (512 + dx, 478)], ORANGE_DARK, width=16)
    # Cheek stripes.
    for x, y, dx in [(318, 600, 52), (706, 600, -52)]:
        c.line([(x, y), (x + dx, y + 12)], ORANGE_DARK, width=14)
    # Raised innocent brows.
    c.arc([368, 452, 492, 532], 200, 330, width=13)
    c.arc([532, 452, 656, 532], 210, 340, width=13)
    # Enormous wide eyes, pupils up at the viewer: caught, denying.
    for cx in (428, 596):
        c.ellipse([cx - 62, 492, cx + 62, 622], (255, 255, 255), width=9)
        c.ellipse([cx - 30, 516, cx + 30, 596], (38, 120, 90), outline=None, width=1)
        c.ellipse([cx - 17, 528, cx + 17, 584], INK, outline=None, width=1)
        c.ellipse([cx - 14, 520, cx + 8, 544], (255, 255, 255),
                  outline=None, width=1)
        c.ellipse([cx + 8, 562, cx + 22, 578], (255, 255, 255),
                  outline=None, width=1)
    # Tiny pink nose and a small round "o" mouth of pure innocence.
    c.poly([(486, 622), (538, 622), (512, 652)], PINK)
    c.ellipse([488, 664, 536, 712], (122, 52, 52), width=7)
    c.ellipse([500, 690, 524, 708], PINK, outline=None, width=1)
    # Blush.
    for cx in (356, 668):
        c.d.ellipse(c.box([cx - 42, 626, cx + 42, 672]),
                    fill=(244, 130, 130, 110))
    # Whiskers, stiff with surprise.
    for x0, y0, x1, y1 in [
        (420, 636, 286, 606), (420, 660, 292, 668), (420, 684, 306, 724),
        (604, 636, 738, 606), (604, 660, 732, 668), (604, 684, 718, 724),
    ]:
        c.line([(x0, y0), (x1, y1)], (255, 255, 255), width=7)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    c = Canvas()
    draw_background(c)
    draw_monitor(c)
    draw_keyboard(c)
    draw_tail(c)
    draw_cat_body(c)
    draw_raised_paw(c)
    draw_planted_paw(c)
    draw_head(c)
    img = c.img.resize((W, H), Image.LANCZOS)
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, "
          f"{os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
