"""Draws all of Bin Hero's art with Pillow: the UI kit, the item stickers, the bins and the room scenes.

Everything is original and generated from code (no downloaded images):
  * item stickers come from the shape lists in main/icons.lua (the same drawings the game used
    before), redrawn with rounded corners, soft shading and a dark sticker outline;
  * bins, stars, hearts, bin symbols, buttons and shadows are drawn here from basic shapes;
  * the room backgrounds (kitchen, school, bathroom, garage & garden, trap wave, title) are flat
    vector-style scenes drawn from rectangles, ellipses and polygons.

Usage:  python tools/make_art.py      (writes assets/images/** and assets/*.atlas)
Needs:  Pillow
"""
import math
import os
import re

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "assets", "images")
INK = (36, 46, 58)


def hexc(h, a=None):
    h = h.strip('"')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    al = int(h[6:8], 16) if len(h) >= 8 else 255
    if a is not None:
        al = a
    return (r, g, b, al)


def shade(c, f):
    """f < 1 darkens, f > 1 lightens (towards white)."""
    r, g, b = c[:3]
    if f <= 1:
        return (int(r * f), int(g * f), int(b * f)) + tuple(c[3:])
    t = f - 1
    return (int(r + (255 - r) * t), int(g + (255 - g) * t), int(b + (255 - b) * t)) + tuple(c[3:])


def save(img, *parts):
    path = os.path.join(OUT, *parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, optimize=True)
    return path


# ---------------------------------------------------------------------------
# geometry helpers (unit coordinates, y up, centred on 0,0)
# ---------------------------------------------------------------------------

def rrect_pts(w, h, r, seg=10):
    r = max(0.0, min(r, w / 2, h / 2))
    pts = []
    corners = [(w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)]
    for cx, cy, a0 in corners:
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def ellipse_pts(w, h, n=72, a0=0.0, a1=360.0):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((w / 2 * math.cos(a), h / 2 * math.sin(a)))
    return pts


def arc_pts(w, h, fill, inner):
    outer = ellipse_pts(w, h, 72, 0, fill)
    if inner <= 0:
        return outer + [(0, 0)]
    k = inner / (w / 2)
    inn = [(x * k, y * k) for x, y in ellipse_pts(w, h, 72, 0, fill)]
    return outer + list(reversed(inn))


def xform(pts, x, y, rot):
    a = math.radians(rot or 0)
    ca, sa = math.cos(a), math.sin(a)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]


class Canvas:
    """Unit-space drawing surface. (0,0) at `origin` (pixels), y axis up, `k` pixels per unit."""

    def __init__(self, wpx, hpx, k, origin):
        self.img = Image.new("RGBA", (wpx, hpx), (0, 0, 0, 0))
        self.k = k
        self.ox, self.oy = origin

    def px(self, pts):
        return [(self.ox + x * self.k, self.oy - y * self.k) for x, y in pts]

    def mask(self, pts):
        m = Image.new("L", self.img.size, 0)
        ImageDraw.Draw(m).polygon(self.px(pts), fill=255)
        return m

    def fill(self, pts, col, grad=0.0, outline=None, ow=0.0):
        """Fills a polygon. grad > 0 adds a light-top/dark-bottom shade; outline draws an inner stroke."""
        m = self.mask(pts)
        bbox = m.getbbox()
        if not bbox:
            return m
        layer = Image.new("RGBA", self.img.size, col[:3] + (255,))
        if grad > 0:
            x0, y0, x1, y1 = bbox
            g = Image.new("RGBA", (1, 256))
            for i in range(256):
                t = i / 255
                if t < 0.5:
                    g.putpixel((0, i), (255, 255, 255, int(255 * grad * (0.5 - t) * 2)))
                else:
                    g.putpixel((0, i), (0, 0, 0, int(255 * grad * 0.8 * (t - 0.5) * 2)))
            g = g.resize((x1 - x0, y1 - y0))
            layer.alpha_composite(g, (x0, y0))
        if outline is not None and ow > 0:
            n = max(3, int(ow * self.k) | 1)
            inner = m.filter(ImageFilter.MinFilter(n))
            ring = Image.composite(Image.new("L", m.size, 255), Image.new("L", m.size, 0), m)
            ring.paste(0, mask=inner)
            layer.paste(Image.new("RGBA", m.size, outline[:3] + (255,)), mask=ring)
        a = col[3] if len(col) > 3 else 255
        if a < 255:
            m = m.point(lambda v: v * a // 255)
        layer.putalpha(m)
        self.img.alpha_composite(layer)
        return m

    def rect(self, x, y, w, h, col, r=0, rot=0, **kw):
        return self.fill(xform(rrect_pts(w, h, r), x, y, rot), col, **kw)

    def ellipse(self, x, y, w, h, col, rot=0, **kw):
        return self.fill(xform(ellipse_pts(w, h), x, y, rot), col, **kw)

    def poly(self, pts, col, **kw):
        return self.fill(pts, col, **kw)


def sticker(img, k, outline_u=2.0, shadow=True, ink=INK):
    """Adds a dark outline ring around the silhouette and a soft shadow under it."""
    a = img.split()[3].point(lambda v: 255 if v > 10 else 0)
    n = max(3, int(outline_u * k) * 2 + 1)
    dil = a.filter(ImageFilter.MaxFilter(n))
    base = Image.new("RGBA", img.size, (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        sm = dil.point(lambda v: v * 70 // 255)
        sh.putalpha(sm)
        sh = sh.transform(sh.size, Image.AFFINE, (1, 0, 0, 0, 1, -int(1.8 * k)))
        sh = sh.filter(ImageFilter.GaussianBlur(1.2 * k))
        base.alpha_composite(sh)
    ol = Image.new("RGBA", img.size, ink + (255,))
    ol.putalpha(dil)
    base.alpha_composite(ol)
    base.alpha_composite(img)
    return base


# ---------------------------------------------------------------------------
# items: parse main/icons.lua
# ---------------------------------------------------------------------------

def parse_icons():
    src = open(os.path.join(ROOT, "main", "icons.lua"), encoding="utf-8").read()
    body = src[src.index("M.ICONS = {"):src.index("\nlocal cache")]
    icons = {}
    for m in re.finditer(r"\n\t(\w+) = \{(.*?)\n\t\},", body, re.S):
        name, block = m.group(1), m.group(2)
        shapes = []
        for s in re.finditer(r'\{\s*"([bea])",([^{}]*)\}', block):
            vals = [v.strip() for v in s.group(2).split(",") if v.strip()]
            out = []
            for v in vals:
                if v == "SH":
                    out.append("00000022")
                elif v.startswith('"'):
                    out.append(v.strip('"'))
                else:
                    out.append(float(v))
            shapes.append((s.group(1), out))
        icons[name] = shapes
    return icons


def shape_pts(kind, v):
    x, y, w, h, col = v[0], v[1], v[2], v[3], v[4]
    if kind == "b":
        rot = v[5] if len(v) > 5 else 0
        mn = min(w, h)
        r = mn / 2 if mn <= 6 else min(7.0, mn * 0.2)
        pts = rrect_pts(w, h, r)
    elif kind == "e":
        rot = v[5] if len(v) > 5 else 0
        pts = ellipse_pts(w, h)
    else:
        fill = v[5] if len(v) > 5 else 360
        inner = v[6] if len(v) > 6 else 0
        rot = v[7] if len(v) > 7 else 0
        pts = arc_pts(w, h, fill, inner)
    return xform(pts, x, y, rot), col, (w, h)


def draw_item(shapes, S=2, SS=4):
    k = S * SS
    geo = []
    for kind, v in shapes:
        if v[4] == "00000022":
            continue  # the old flat drop shadows: the sticker gets a real one
        pts, col, wh = shape_pts(kind, v)
        geo.append((pts, hexc(col), wh))
    xs = [abs(p[0]) for g in geo for p in g[0]] or [10]
    ys = [abs(p[1]) for g in geo for p in g[0]] or [10]
    m = 5
    hx, hy = math.ceil(max(xs) + m), math.ceil(max(ys) + m)
    c = Canvas(int(2 * hx * k), int(2 * hy * k), k, (hx * k, hy * k))
    for pts, col, (w, h) in geo:
        big = w * h > 260 and col[3] == 255
        c.fill(pts, col, grad=0.22 if big else 0.0, outline=shade(col, 0.72) if big else None, ow=1.1)
    img = sticker(c.img, k, outline_u=1.9)
    img = img.resize((img.width // SS, img.height // SS), Image.LANCZOS)
    return img


# ---------------------------------------------------------------------------
# bins
# ---------------------------------------------------------------------------

BINS = {
    "paper": ("1f5fbf", "174a96"), "yellow": ("f2c230", "c99a0e"), "glass": ("1e8a46", "156834"),
    "bio": ("7a4a24", "5b3617"), "mixed": ("2b2d31", "141518"), "pszok": ("c62e2e", "8f1d1d"),
}


def draw_bin(col, lid, S=2, SS=4):
    """A wheelie bin in unit space: body centre (0,-10) 108x150, lid at y=72. Image centred on (0,0)."""
    k = S * SS
    hx, hy = 66, 100
    c = Canvas(2 * hx * k, 2 * hy * k, k, (hx * k, hy * k))
    body, lidc = hexc(col), hexc(lid)
    # wheels
    for wx in (-36, 36):
        c.ellipse(wx, -84, 20, 20, (40, 44, 52, 255))
        c.ellipse(wx, -84, 8, 8, (150, 156, 166, 255))
    # body: tapers towards the bottom
    pts = [(-54, 62), (54, 62), (47, -84), (-47, -84)]
    # round the corners a little by drawing a rounded rect and the taper polygon
    c.poly(pts, body, grad=0.28, outline=shade(body, 0.7), ow=1.6)
    # grooves
    for gx in (-26, 0, 26):
        c.poly([(gx - 4, 40), (gx + 4, 40), (gx + 3.5, -62), (gx - 3.5, -62)], shade(body, 0.86, ) if col != "2b2d31" else (58, 61, 68, 255))
    # rim under the lid
    c.rect(0, 58, 112, 10, shade(lidc, 0.95), r=3)
    # handle bar at the back of the lid
    c.rect(0, 90, 40, 10, shade(lidc, 0.85), r=5)
    # lid
    c.rect(0, 74, 122, 24, lidc, r=8, grad=0.35, outline=shade(lidc, 0.7), ow=1.4)
    # highlight strip on the body
    c.poly([(-44, 50), (-36, 50), (-33, -70), (-40, -70)], (255, 255, 255, 46))
    img = sticker(c.img, k, outline_u=2.0)
    return img.resize((img.width // SS, img.height // SS), Image.LANCZOS)


# ---------------------------------------------------------------------------
# UI kit (white shapes, tinted in the game)
# ---------------------------------------------------------------------------

def aa_shape(size, draw_fn, SS=4):
    big = Image.new("L", (size[0] * SS, size[1] * SS), 0)
    draw_fn(ImageDraw.Draw(big), SS)
    m = big.resize(size, Image.LANCZOS)
    img = Image.new("RGBA", size, (255, 255, 255, 0))
    img.putalpha(m)
    return img


def rr_tex(r, pad=1):
    s = 2 * r + 8
    return aa_shape((s, s), lambda d, k: d.rounded_rectangle([pad * k, pad * k, (s - pad) * k - 1, (s - pad) * k - 1], radius=r * k, fill=255))


def shadow_tex():
    s, r = 112, 18
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).rounded_rectangle([28, 28, s - 28, s - 28], radius=r, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(9))
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    img.putalpha(m)
    return img


def star_pts(cx, cy, ro, ri, k):
    pts = []
    for i in range(10):
        a = math.radians(90 + 36 * i)
        r = ro if i % 2 == 0 else ri
        pts.append(((cx + r * math.cos(a)) * k, (cy - r * math.sin(a)) * k))
    return pts


def rounded_star(size, ro_frac=0.47, ri_frac=0.22, round_px=6):
    s = size
    def fn(d, k):
        d.polygon(star_pts(s / 2, s / 2 + s * 0.02, s * ro_frac, s * ri_frac, k), fill=255)
    img = aa_shape((s, s), fn)
    a = img.split()[3]
    # round the tips: blur + threshold
    a = a.filter(ImageFilter.GaussianBlur(round_px / 2)).point(lambda v: 0 if v < 100 else min(255, (v - 100) * 3))
    img.putalpha(a)
    return img


def heart_pts(s, k, inset=0.0):
    pts = []
    for i in range(200):
        t = 2 * math.pi * i / 200
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        sc = s / 36 * (1 - inset)
        pts.append(((s / 2 + x * sc) * k, (s / 2 - y * sc - s * 0.04) * k))
    return pts


def outline_of(img, width):
    a = img.split()[3]
    inner = a.filter(ImageFilter.MinFilter(width * 2 + 1))
    ring = a.copy()
    ring.paste(0, mask=inner)
    out = Image.new("RGBA", img.size, (255, 255, 255, 0))
    out.putalpha(ring)
    return out


def shine_of(img, frac=0.5):
    """White highlight on the upper part of a shape (tinted white in the game)."""
    a = img.split()[3]
    w, h = img.size
    grad = Image.new("L", (w, h), 0)
    for y in range(h):
        t = y / h
        v = int(255 * max(0, (frac - t) / frac)) if t < frac else 0
        ImageDraw.Draw(grad).line([(0, y), (w, y)], fill=v)
    inner = a.filter(ImageFilter.MinFilter(9))
    m = Image.composite(grad, Image.new("L", (w, h), 0), inner)
    out = Image.new("RGBA", img.size, (255, 255, 255, 0))
    out.putalpha(m)
    return out


def symbol_tex(key, s=64):
    def fn(d, k):
        c = s / 2 * k
        if key == "paper":
            q = s * 0.36 * k
            d.rounded_rectangle([c - q, c - q, c + q, c + q], radius=5 * k, fill=255)
        elif key == "yellow":
            q = s * 0.44 * k
            d.polygon([(c, c - q), (c + q, c), (c, c + q), (c - q, c)], fill=255)
        elif key == "glass":
            q = s * 0.42 * k
            d.ellipse([c - q, c - q, c + q, c + q], fill=255)
        elif key == "bio":
            pts = []
            for i in range(61):
                t = i / 60
                y = -0.38 + 0.76 * t
                wdt = 0.25 * math.sin(math.pi * t) ** 0.8
                pts.append((y, wdt))
            poly = [(p[1], p[0]) for p in pts] + [(-p[1], p[0]) for p in reversed(pts)]
            a = math.radians(-40)
            out = []
            for x, y in poly:
                X = x * math.cos(a) - y * math.sin(a)
                Y = x * math.sin(a) + y * math.cos(a)
                out.append((c + X * s * k, c + Y * s * k))
            d.polygon(out, fill=255)
        elif key == "mixed":
            q, t = s * 0.40 * k, s * 0.12 * k
            for sgn in (1, -1):
                pts = []
                for px_, py_ in [(-q, -t), (q, -t), (q, t), (-q, t)]:
                    a = math.radians(45 * sgn)
                    pts.append((c + px_ * math.cos(a) - py_ * math.sin(a), c + px_ * math.sin(a) + py_ * math.cos(a)))
                d.polygon(pts, fill=255)
        else:
            q = s * 0.46 * k
            d.ellipse([c - q, c - q, c + q, c + q], fill=255)
            qi = s * 0.30 * k
            d.ellipse([c - qi, c - qi, c + qi, c + qi], fill=0)
            bw = s * 0.075 * k
            d.rounded_rectangle([c - bw, c - s * 0.24 * k, c + bw, c + s * 0.06 * k], radius=bw, fill=255)
            d.ellipse([c - bw, c + s * 0.12 * k, c + bw, c + s * 0.27 * k], fill=255)
    return aa_shape((s, s), fn)


def hand_tex():
    """A cartoon pointing hand (tutorial ghost hand), drawn in unit space."""
    k = 8
    c = Canvas(64 * k, 80 * k, k, (32 * k, 40 * k))
    skin, cuff = (255, 224, 189, 255), (91, 140, 255, 255)
    c.rect(0, -26, 34, 14, cuff, r=4)
    c.rect(0, -6, 38, 34, skin, r=12)
    c.rect(-9, 18, 12, 40, skin, r=6)            # index finger
    for fx, fy in ((4, 6), (13, 2)):
        c.rect(fx, fy, 10, 18, skin, r=5)
    c.ellipse(-20, -2, 12, 22, skin, rot=-25)     # thumb
    c.rect(-9, 32, 7, 7, (255, 240, 225, 255), r=3)  # nail
    img = sticker(c.img, k, outline_u=2.2, shadow=True)
    return img.resize((img.width // 4, img.height // 4), Image.LANCZOS)


def make_ui():
    out = {}
    for r in (8, 14, 22, 32):
        out["rr%d" % r] = rr_tex(r)
    out["shadow"] = shadow_tex()
    out["circle"] = aa_shape((128, 128), lambda d, k: d.ellipse([2 * k, 2 * k, 126 * k, 126 * k], fill=255))
    out["ring"] = aa_shape((128, 128), lambda d, k: (d.ellipse([2 * k, 2 * k, 126 * k, 126 * k], fill=255), d.ellipse([14 * k, 14 * k, 114 * k, 114 * k], fill=0)))
    # soft radial glow
    g = Image.new("L", (128, 128), 0)
    for y in range(128):
        for x in range(128):
            d = math.hypot(x - 63.5, y - 63.5) / 64
            g.putpixel((x, y), int(255 * max(0, 1 - d) ** 2))
    glow = Image.new("RGBA", (128, 128), (255, 255, 255, 0))
    glow.putalpha(g)
    out["glow"] = glow
    # vertical gradient (opaque at the bottom)
    gv = Image.new("RGBA", (8, 128), (255, 255, 255, 0))
    for y in range(128):
        for x in range(8):
            gv.putpixel((x, y), (255, 255, 255, int(255 * y / 127)))
    out["grad"] = gv
    st = rounded_star(128)
    out["star"] = st
    out["star_o"] = outline_of(st, 7)
    out["star_hl"] = shine_of(st, 0.55)
    ht = aa_shape((128, 128), lambda d, k: d.polygon(heart_pts(128, k), fill=255))
    out["heart"] = ht
    out["heart_o"] = outline_of(ht, 7)
    out["heart_hl"] = shine_of(ht, 0.5)
    for key in BINS:
        out["sym_" + key] = symbol_tex(key)
    out["hand"] = hand_tex()
    # lock
    def lock(d, k):
        d.rounded_rectangle([18 * k, 54 * k, 110 * k, 120 * k], radius=12 * k, fill=255)
        d.arc([34 * k, 10 * k, 94 * k, 80 * k], 180, 360, fill=255, width=14 * k)
        d.rectangle([34 * k, 44 * k, 48 * k, 60 * k], fill=255)
        d.rectangle([80 * k, 44 * k, 94 * k, 60 * k], fill=255)
        d.ellipse([56 * k, 74 * k, 72 * k, 90 * k], fill=0)
        d.rectangle([60 * k, 84 * k, 68 * k, 104 * k], fill=0)
    out["lock"] = aa_shape((128, 128), lock)
    # sparkle (four-pointed star)
    def sparkle(d, k):
        c = 64 * k
        pts = []
        for i in range(8):
            a = math.radians(90 + 45 * i)
            r = 62 * k if i % 2 == 0 else 14 * k
            pts.append((c + r * math.cos(a), c - r * math.sin(a)))
        d.polygon(pts, fill=255)
    out["sparkle"] = aa_shape((128, 128), sparkle)
    return out


# ---------------------------------------------------------------------------
# room scenes: drawn at half resolution of the 720x1280 game screen, y up
# ---------------------------------------------------------------------------

SC = 0.5      # scene pixels per game unit
SSS = 3       # supersampling


class Scene(Canvas):
    def __init__(self):
        k = SC * SSS
        super().__init__(int(720 * k), int(1280 * k), k, (0, 1280 * k))

    def vgrad(self, y0, y1, c0, c1, x0=0, x1=720):
        k = self.k
        h = int((y1 - y0) * k)
        g = Image.new("RGBA", (1, max(1, h)))
        for i in range(max(1, h)):
            t = i / max(1, h - 1)
            g.putpixel((0, i), tuple(int(c1[j] + (c0[j] - c1[j]) * t) for j in range(3)) + (255,))
        g = g.resize((int((x1 - x0) * k), max(1, h)))
        self.img.alpha_composite(g, (int(x0 * k), int((1280 - y1) * k)))

    def r(self, x0, y0, x1, y1, col, rad=0, **kw):
        return self.rect((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, hexc(col) if isinstance(col, str) else col, r=rad, **kw)

    def e(self, x, y, w, h, col, **kw):
        return self.ellipse(x, y, w, h, hexc(col) if isinstance(col, str) else col, **kw)

    def p(self, pts, col, **kw):
        return self.poly(pts, hexc(col) if isinstance(col, str) else col, **kw)

    def done(self):
        return self.img.resize((int(720 * SC), int(1280 * SC)), Image.LANCZOS)


def cloud(s, x, y, w, col="ffffff"):
    s.e(x, y, w, w * 0.42, col)
    s.e(x - w * 0.22, y + w * 0.12, w * 0.5, w * 0.42, col)
    s.e(x + w * 0.18, y + w * 0.16, w * 0.46, w * 0.46, col)


def tree(s, x, y, h, leaf="7cc36a", trunk="9c6b43"):
    s.r(x - h * 0.06, y, x + h * 0.06, y + h * 0.45, trunk, rad=h * 0.03)
    s.e(x, y + h * 0.62, h * 0.62, h * 0.55, shade(hexc(leaf), 0.88))
    s.e(x - h * 0.16, y + h * 0.72, h * 0.42, h * 0.4, leaf)
    s.e(x + h * 0.14, y + h * 0.78, h * 0.4, h * 0.38, shade(hexc(leaf), 1.08))


def scene_menu():
    s = Scene()
    s.vgrad(0, 1280, hexc("8fd3ff"), hexc("e9f8ff"))
    # sun and rays
    for i in range(12):
        a0 = math.radians(i * 30)
        a1 = math.radians(i * 30 + 13)
        L = 900
        s.p([(560, 1130), (560 + L * math.cos(a0), 1130 + L * math.sin(a0)), (560 + L * math.cos(a1), 1130 + L * math.sin(a1))], (255, 255, 255, 34))
    s.e(560, 1130, 190, 190, (255, 244, 190, 120))
    s.e(560, 1130, 130, 130, "ffe680")
    cloud(s, 140, 1170, 170)
    cloud(s, 640, 930, 130)
    cloud(s, 90, 880, 110)
    # far hills
    s.e(120, 430, 700, 360, "b7e3a6")
    s.e(640, 400, 760, 400, "a7dc95")
    # town silhouette
    houses = [(40, 90, 120, "f7c59f"), (150, 80, 150, "ffd77a"), (250, 110, 110, "f4a6a6"), (470, 90, 140, "a9c8f5"), (580, 100, 115, "ffd77a"), (680, 80, 135, "c8b6e8")]
    for hx, hw, hh, col in houses:
        s.r(hx - hw / 2, 470, hx + hw / 2, 470 + hh, col)
        s.p([(hx - hw / 2 - 8, 470 + hh), (hx + hw / 2 + 8, 470 + hh), (hx, 470 + hh + hw * 0.45)], shade(hexc(col), 0.72))
        s.r(hx - 14, 470 + hh * 0.35, hx + 14, 470 + hh * 0.65, "ffffffaa", rad=3)
    # near hill + grass
    s.e(360, 300, 1300, 520, "8fd07a")
    s.e(-60, 260, 640, 380, "7cc36a")
    s.e(800, 240, 600, 360, "86ca72")
    tree(s, 70, 430, 190)
    tree(s, 660, 410, 220, leaf="6fbf5f")
    s.r(0, 0, 720, 300, "7cc36a")
    for i in range(40):
        gx = (i * 97) % 720
        gy = 40 + (i * 53) % 230
        s.e(gx, gy, 14, 6, "6fb55e")
    return s.done()


def scene_kitchen():
    s = Scene()
    s.r(0, 0, 720, 1280, "fbf0de")
    # upper cabinets
    s.r(0, 1000, 720, 1280, "e9c79d")
    for i in range(4):
        x0 = 20 + i * 175
        s.r(x0, 1020, x0 + 160, 1160, "f2d6b0", rad=10)
        s.r(x0 + 70, 1030, x0 + 90, 1038, "b88a5a", rad=4)
    s.r(0, 990, 720, 1004, "d1ab7d")
    # window
    s.r(200, 600, 520, 930, "ffffff", rad=12)
    s.vgrad(620, 910, hexc("bfe6ff"), hexc("e8f7ff"), 220, 500)
    cloud(s, 300, 830, 90)
    s.e(450, 660, 220, 90, "a7dc95")
    s.r(355, 620, 365, 910, "ffffff")
    s.r(220, 760, 500, 770, "ffffff")
    s.r(186, 586, 534, 604, "e0c09a", rad=6)
    # plant on the sill
    s.r(240, 604, 290, 650, "e07a5f", rad=6)
    for a in (-30, 0, 30):
        s.e(265 + a * 0.6, 670 + (10 if a == 0 else 0), 22, 46, "6fbf5f", rot=a)
    # backsplash tiles
    for row in range(8):
        for col in range(13):
            x0 = col * 60 - (30 if row % 2 else 0)
            y0 = 236 + row * 44
            if 590 < y0 < 940 and 180 < x0 + 30 < 540:
                continue
            s.r(x0 + 2, y0 + 2, x0 + 58, y0 + 42, "f6e6cc", rad=4)
    # hanging utensils
    s.r(560, 930, 700, 938, "b0b7c0", rad=3)
    for i, (ux, ul) in enumerate(((585, 120), (625, 150), (665, 110))):
        s.r(ux - 3, 930 - ul, ux + 3, 930, "9aa3ad", rad=2)
        if i == 0:
            s.e(ux, 930 - ul, 26, 34, "9aa3ad")
        elif i == 1:
            s.r(ux - 12, 930 - ul - 20, ux + 12, 930 - ul + 6, "9aa3ad", rad=4)
        else:
            s.e(ux, 930 - ul, 18, 18, "9aa3ad")
    # counter + lower cabinets
    s.r(0, 196, 720, 236, "8d6e63")
    s.r(0, 226, 720, 236, "a1887f")
    s.r(0, 0, 720, 196, "d9b48a")
    for i in range(4):
        x0 = 12 + i * 178
        s.r(x0, 14, x0 + 166, 182, "e5c49c", rad=8)
    return s.done()


def scene_school():
    s = Scene()
    s.r(0, 0, 720, 1280, "e4f1ea")
    s.r(0, 0, 720, 420, "cfe4d8")
    s.r(0, 414, 720, 424, "b9d4c4")
    # chalkboard
    s.r(50, 640, 670, 1020, "b88a5a", rad=10)
    s.r(66, 656, 654, 1004, "3f6b57", rad=4)
    s.r(80, 630, 640, 646, "a37549", rad=4)
    ch = (235, 242, 238, 150)
    # chalk doodles: recycling triangle of arrows, "A+", a sun, lines of writing
    cx, cy, R = 200, 840, 80
    for i in range(3):
        a0 = math.radians(90 + 120 * i)
        a1 = math.radians(90 + 120 * (i + 1))
        p0 = (cx + R * math.cos(a0), cy + R * math.sin(a0))
        p1 = (cx + R * math.cos(a1), cy + R * math.sin(a1))
        m0 = (p0[0] + (p1[0] - p0[0]) * 0.15, p0[1] + (p1[1] - p0[1]) * 0.15)
        m1 = (p0[0] + (p1[0] - p0[0]) * 0.78, p0[1] + (p1[1] - p0[1]) * 0.78)
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        nx, ny = -math.sin(ang) * 5, math.cos(ang) * 5
        s.p([(m0[0] + nx, m0[1] + ny), (m1[0] + nx, m1[1] + ny), (m1[0] - nx, m1[1] - ny), (m0[0] - nx, m0[1] - ny)], ch)
        tx, ty = math.cos(ang) * 22, math.sin(ang) * 22
        s.p([(m1[0] + nx * 3, m1[1] + ny * 3), (m1[0] + tx, m1[1] + ty), (m1[0] - nx * 3, m1[1] - ny * 3)], ch)
    for i, w in enumerate((260, 210, 240, 150)):
        s.r(340, 930 - i * 50, 340 + w, 940 - i * 50, ch, rad=5)
    # clock
    s.e(600, 1150, 110, 110, "ffffff", outline=hexc("9aa3ad"), ow=8)
    s.r(597, 1150, 603, 1190, "37474f", rad=3)
    s.r(600, 1147, 630, 1153, "37474f", rad=3)
    # posters
    s.r(60, 1080, 200, 1220, "ffd77a", rad=8)
    s.e(130, 1160, 60, 60, "f4a261")
    s.r(80, 1100, 180, 1112, "ffffff", rad=5)
    s.r(240, 1090, 380, 1210, "a9c8f5", rad=8)
    s.r(260, 1170, 360, 1180, "ffffff", rad=5)
    s.r(260, 1145, 340, 1155, "ffffff", rad=5)
    # wooden floor
    s.r(0, 0, 720, 236, "d2a679")
    for row in range(5):
        y0 = row * 48
        s.r(0, y0 + 44, 720, y0 + 48, "b98c5f")
        off = (row * 130) % 260
        for x0 in range(-off, 720, 260):
            s.r(x0, y0, x0 + 4, y0 + 44, "b98c5f")
    s.r(0, 232, 720, 246, "a07548")
    return s.done()


def scene_bathroom():
    s = Scene()
    s.r(0, 0, 720, 1280, "c9ece8")
    for row in range(20):
        for col in range(12):
            s.r(col * 64 + 3, row * 64 + 3, col * 64 + 61, row * 64 + 61, "dcf4f1", rad=6)
    # mirror
    s.e(360, 940, 300, 380, "b4c3c9")
    s.e(360, 940, 270, 350, "eef9ff")
    s.p([(270, 860), (300, 860), (420, 1060), (390, 1060)], (255, 255, 255, 170))
    s.p([(320, 860), (334, 860), (444, 1040), (430, 1040)], (255, 255, 255, 140))
    # shelf with bottles
    s.r(230, 700, 490, 714, "ffffff", rad=5)
    for bx, bh, col in ((270, 60, "f48fb1"), (310, 44, "81d4fa"), (420, 70, "ce93d8"), (455, 40, "a5d6a7")):
        s.r(bx - 13, 714, bx + 13, 714 + bh, col, rad=8)
        s.r(bx - 6, 714 + bh, bx + 6, 714 + bh + 10, shade(hexc(col), 0.8), rad=3)
    # towel rail and towel
    s.r(560, 850, 700, 860, "b0bec5", rad=5)
    s.r(580, 640, 680, 856, "ffab91", rad=10)
    s.r(580, 680, 680, 700, "ff8a65")
    s.r(580, 720, 680, 730, "ffccbc")
    # bathtub on the left
    s.r(-40, 236, 230, 470, "ffffff", rad=40)
    s.r(-40, 440, 236, 470, "eef2f4", rad=12)
    s.r(150, 470, 162, 560, "b0bec5", rad=5)
    s.r(150, 548, 200, 560, "b0bec5", rad=5)
    for i in range(6):
        s.e(60 + i * 26, 480 + (i % 2) * 14, 30, 26, (255, 255, 255, 230))
    # floor
    s.r(0, 0, 720, 236, "8fc9c3")
    for row in range(4):
        for col in range(12):
            if (row + col) % 2 == 0:
                s.r(col * 60, row * 60, col * 60 + 60, row * 60 + 60, "a3d6d0")
    s.r(0, 230, 720, 242, "79b8b1")
    return s.done()


def scene_garage():
    s = Scene()
    s.vgrad(400, 1280, hexc("a9dcff"), hexc("eaf7ff"))
    s.e(140, 1120, 120, 120, "ffe680")
    cloud(s, 470, 1150, 150)
    cloud(s, 220, 980, 100)
    s.e(520, 520, 900, 360, "b7e3a6")
    # garage on the left
    s.r(-20, 236, 300, 820, "e8d9c4")
    s.p([(-40, 820), (320, 820), (140, 940)], "c0705a")
    s.r(30, 236, 260, 640, "b7a58d", rad=6)
    for i in range(7):
        s.r(30, 280 + i * 52, 260, 286 + i * 52, "a8957c")
    s.r(130, 450, 160, 460, "8d7b63", rad=4)
    # fence
    for i in range(10):
        x0 = 300 + i * 44
        s.p([(x0, 236), (x0 + 36, 236), (x0 + 36, 470), (x0 + 18, 492), (x0, 470)], "f4e3c8", outline=hexc("dcc7a6"), ow=4)
    s.r(300, 300, 720, 316, "e6d2b2")
    s.r(300, 410, 720, 426, "e6d2b2")
    # tree
    tree(s, 630, 380, 420, leaf="7cc36a")
    # flowers
    for i, (fx, col) in enumerate(((330, "f06292"), (380, "ffd54f"), (430, "ba68c8"), (500, "ff8a65"), (560, "64b5f6"))):
        s.r(fx - 2, 236, fx + 2, 290, "5d9c4a")
        for a in range(5):
            ang = math.radians(a * 72)
            s.e(fx + 10 * math.cos(ang), 296 + 10 * math.sin(ang), 13, 13, col)
        s.e(fx, 296, 9, 9, "fff3b0")
    # grass
    s.r(0, 0, 720, 240, "8fd07a")
    s.r(0, 226, 720, 244, "7cc36a")
    for i in range(36):
        gx = (i * 83) % 720
        gy = 20 + (i * 47) % 190
        s.e(gx, gy, 16, 6, "7cc36a")
    return s.done()


def scene_boss():
    s = Scene()
    s.vgrad(0, 1280, hexc("3a1236"), hexc("6b1e2e"))
    for i in range(10):
        a0 = math.radians(60 + i * 6)
        a1 = math.radians(63 + i * 6)
        L = 1600
        s.p([(360, -100), (360 + L * math.cos(a0), -100 + L * math.sin(a0)), (360 + L * math.cos(a1), -100 + L * math.sin(a1))], (255, 210, 120, 16))
    s.e(360, 640, 900, 900, (255, 120, 120, 26))
    # hazard stripes at the floor
    s.r(0, 0, 720, 236, "2a0f24")
    for i in range(-2, 16):
        x0 = i * 60
        s.p([(x0, 206), (x0 + 30, 206), (x0 + 60, 236), (x0 + 30, 236)], (242, 194, 48, 200))
    s.r(0, 200, 720, 208, (242, 194, 48, 200))
    return s.done()


def scene_paper():
    """Soft neutral backdrop for the menus and info screens."""
    s = Scene()
    s.vgrad(0, 1280, hexc("dff3e6"), hexc("f4fbf6"))
    cols = ["1f5fbf", "f2c230", "1e8a46", "7a4a24", "c62e2e", "8e99a4"]
    import random
    rnd = random.Random(7)
    for i in range(70):
        x, y = rnd.uniform(0, 720), rnd.uniform(0, 1280)
        c = hexc(cols[i % len(cols)], 40)
        kind = i % 3
        if kind == 0:
            s.e(x, y, 16, 16, c)
        elif kind == 1:
            s.rect(x, y, 14, 14, c, r=3, rot=rnd.uniform(0, 90))
        else:
            s.rect(x, y, 26, 7, c, r=3, rot=rnd.uniform(0, 180))
    s.e(90, 1180, 420, 420, (255, 255, 255, 90))
    s.e(660, 260, 380, 380, (255, 255, 255, 90))
    return s.done()


# ---------------------------------------------------------------------------

def atlas(path, images, margin=2, extrude=2):
    lines = []
    for img in images:
        lines.append('images {\n  image: "%s"\n  sprite_trim_mode: SPRITE_TRIM_MODE_OFF\n}\n' % img)
    lines.append("margin: %d\nextrude_borders: %d\ninner_padding: 0\nmax_page_width: 0\nmax_page_height: 0\n" % (margin, extrude))
    with open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(lines))


def main():
    only = os.environ.get("ONLY", "")
    if not only or "ui" in only:
        ui = make_ui()
        paths = []
        for name, img in ui.items():
            save(img, "ui", name + ".png")
            paths.append("/assets/images/ui/%s.png" % name)
        for key, (col, lid) in BINS.items():
            save(draw_bin(col, lid), "ui", "bin_" + key + ".png")
            paths.append("/assets/images/ui/bin_%s.png" % key)
        atlas("assets/ui.atlas", sorted(paths))
        print("ui:", len(paths))
    if not only or "items" in only:
        icons = parse_icons()
        paths = []
        for name, shapes in icons.items():
            save(draw_item(shapes), "items", name + ".png")
            paths.append("/assets/images/items/%s.png" % name)
        atlas("assets/items.atlas", sorted(paths))
        print("items:", len(paths))
    if not only or "bg" in only:
        scenes = {"menu": scene_menu, "kitchen": scene_kitchen, "school": scene_school, "bathroom": scene_bathroom,
                  "garage": scene_garage, "boss": scene_boss, "paper": scene_paper}
        paths = []
        for name, fn in scenes.items():
            save(fn(), "bg", name + ".png")
            paths.append("/assets/images/bg/%s.png" % name)
        atlas("assets/bg.atlas", sorted(paths), margin=0, extrude=1)
        print("bg:", len(paths))


if __name__ == "__main__":
    main()
