"""Figures for the generated questions, drawn to scale as small SVGs (plain shapes and text only)."""
from __future__ import annotations

import math

INK, BLUE, SOFT, GREY, WARM = "#1e293b", "#1d4ed8", "#eff6ff", "#94a3b8", "#b45309"


def _esc(s: str) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Fig:
    """A drawing in ordinary x–y coordinates (y upwards). Call fit() with the points that must be visible first."""

    def __init__(self, w=340, h=230, pad=36):
        self.w, self.h, self.pad, self.el = w, h, pad, []
        self.s, self.ox, self.oy = 1.0, 0.0, float(h)

    def fit(self, pts):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        dx, dy = (max(xs) - min(xs)) or 1.0, (max(ys) - min(ys)) or 1.0
        self.s = min((self.w - 2 * self.pad) / dx, (self.h - 2 * self.pad) / dy)
        self.ox = (self.w - self.s * dx) / 2 - self.s * min(xs)
        self.oy = (self.h + self.s * dy) / 2 + self.s * min(ys)
        return self

    def P(self, p):
        return round(self.ox + self.s * p[0], 1), round(self.oy - self.s * p[1], 1)

    # ---- shapes
    def seg(self, a, b, dash=False, color=INK, w=1.8):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        d = ' stroke-dasharray="5 4"' if dash else ""
        self.el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{d}/>')

    def path(self, pts, close=True, fill=SOFT, color=INK, w=1.8):
        s = " ".join(f"{x},{y}" for x, y in (self.P(p) for p in pts))
        tag = "polygon" if close else "polyline"
        self.el.append(f'<{tag} points="{s}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>')

    def circle(self, c, r, fill="none", color=INK, w=1.8):
        x, y = self.P(c)
        self.el.append(f'<circle cx="{x}" cy="{y}" r="{round(self.s * r, 1)}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>')

    def ellipse(self, c, rx, ry, fill="none", dash=False, color=INK, w=1.6):
        x, y = self.P(c)
        d = ' stroke-dasharray="5 4"' if dash else ""
        self.el.append(f'<ellipse cx="{x}" cy="{y}" rx="{round(self.s * rx, 1)}" ry="{round(self.s * ry, 1)}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}/>')

    def dot(self, p, r=3.2, color=INK):
        x, y = self.P(p)
        self.el.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def text(self, p, s, dx=0, dy=0, size=14, color=INK, bold=False, anchor="middle"):
        x, y = self.P(p)
        b = ' font-weight="bold"' if bold else ""
        self.el.append(f'<text x="{round(x + dx, 1)}" y="{round(y + dy + size * 0.35, 1)}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{b}>{_esc(s)}</text>')

    # ---- labels placed clear of the drawing
    def away(self, p, centre, s, d=15, **kw):
        """A label at p, pushed d pixels away from centre (for the names of the corners)."""
        (x, y), (cx, cy) = self.P(p), self.P(centre)
        n = math.hypot(x - cx, y - cy) or 1.0
        self.text(p, s, dx=d * (x - cx) / n, dy=d * (y - cy) / n, **kw)

    def side(self, a, b, s, centre, d=14, **kw):
        """A label at the middle of ab, on the side away from centre (for lengths)."""
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        (x1, y1), (x2, y2), (cx, cy), (mx, my) = self.P(a), self.P(b), self.P(centre), self.P(m)
        nx, ny = -(y2 - y1), (x2 - x1)
        n = math.hypot(nx, ny) or 1.0
        nx, ny = nx / n, ny / n
        if (mx - cx) * nx + (my - cy) * ny < 0:
            nx, ny = -nx, -ny
        kw.setdefault("color", BLUE)
        d += 3.1 * len(str(s)) * abs(nx)                      # room for the width of the label beside a steep side
        self.text(m, s, dx=d * nx, dy=d * ny, **kw)

    def angle(self, v, a, b, label="", r=22, color=WARM, size=13):
        """An arc at v between the rays towards a and b, with its label on the bisector."""
        (vx, vy), (ax, ay), (bx, by) = self.P(v), self.P(a), self.P(b)
        t1, t2 = math.atan2(ay - vy, ax - vx), math.atan2(by - vy, bx - vx)
        d = (t2 - t1) % (2 * math.pi)
        if d > math.pi:
            t1, t2, d = t2, t1, 2 * math.pi - d
        x1, y1 = vx + r * math.cos(t1), vy + r * math.sin(t1)
        x2, y2 = vx + r * math.cos(t2), vy + r * math.sin(t2)
        self.el.append(f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{color}" stroke-width="1.5"/>')
        if label:
            tm = t1 + d / 2
            k = r + 6 + 3.6 * len(str(label))
            self.el.append(f'<text x="{vx + k * math.cos(tm):.1f}" y="{vy + k * math.sin(tm) + size * 0.35:.1f}" font-size="{size}" fill="{color}" text-anchor="middle">{_esc(label)}</text>')

    def right(self, v, a, b, k=10):
        """The small square of a right angle at v."""
        (vx, vy), (ax, ay), (bx, by) = self.P(v), self.P(a), self.P(b)
        ua, ub = math.hypot(ax - vx, ay - vy) or 1.0, math.hypot(bx - vx, by - vy) or 1.0
        p1 = (vx + k * (ax - vx) / ua, vy + k * (ay - vy) / ua)
        p3 = (vx + k * (bx - vx) / ub, vy + k * (by - vy) / ub)
        p2 = (p1[0] + p3[0] - vx, p1[1] + p3[1] - vy)
        self.el.append(f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.3"/>')

    def arrow(self, a, b, color=INK, w=1.6):
        self.seg(a, b, color=color, w=w)
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        t = math.atan2(y2 - y1, x2 - x1)
        pts = " ".join(f"{x2 - 9 * math.cos(t + s):.1f},{y2 - 9 * math.sin(t + s):.1f}" for s in (0.4, -0.4))
        self.el.append(f'<polygon points="{x2},{y2} {pts}" fill="{color}"/>')

    def svg(self) -> str:
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'font-family="Arial, Helvetica, sans-serif" font-size="14"><rect width="{self.w}" height="{self.h}" fill="#ffffff"/>'
                + "".join(self.el) + "</svg>")


def centroid(pts):
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


def triangle(A, B, C, names="ABC", sides=None, angles=None, right=None, extra=None, w=340, h=230):
    """A triangle with its corner names. sides: {"AB": "5 cm"}; angles: {"A": "60°"}; right: name of the right-angled
    corner; extra(fig, pts) may add more lines."""
    pts = dict(zip(names, (A, B, C)))
    f = Fig(w, h).fit([A, B, C])
    f.path([A, B, C])
    g = centroid([A, B, C])
    for n, p in pts.items():
        f.away(p, g, n, bold=True)
    for k, s in (sides or {}).items():
        f.side(pts[k[0]], pts[k[1]], s, g)
    for k, s in (angles or {}).items():
        o = [pts[n] for n in names if n != k]
        f.angle(pts[k], o[0], o[1], s)
    if right:
        o = [pts[n] for n in names if n != right]
        f.right(pts[right], o[0], o[1])
    if extra:
        extra(f, pts)
    return f.svg()


def on_circle(c, r, deg):
    return c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg))


def solid(kind, r, h, labels, w=300, h_px=230):
    """A sketch of a cylinder or a cone with its measurements written on it (labels: {"r": "7 cm", "h": …, "l": …})."""
    hh = min(max(h, 0.8 * r), 3.0 * r)                      # keep the sketch readable for very tall or flat solids
    ry = 0.24 * r
    f = Fig(w, h_px, pad=44).fit([(-r, -ry), (r, -ry), (-r, hh + ry), (r, hh + ry)])
    if kind == "cylinder":
        f.path([(-r, 0), (-r, hh), (r, hh), (r, 0)], close=False, fill="none")
        f.ellipse((0, hh), r, ry, fill=SOFT)
        f.ellipse((0, 0), r, ry, dash=True)
        f.seg((0, hh), (r, hh), color=BLUE)
        f.dot((0, hh), 2.6)
        if "r" in labels:                                   # above the rim, clear of the outline
            f.text((r / 2, hh + 0.87 * ry), labels["r"], dy=-7, color=BLUE, size=13)
        if "h" in labels:
            f.text((r, hh / 2), labels["h"], dx=10, color=BLUE, size=13, anchor="start")
    else:
        f.ellipse((0, 0), r, ry, fill=SOFT)
        f.seg((-r, 0), (0, hh))
        f.seg((r, 0), (0, hh))
        f.seg((0, 0), (0, hh), dash=True, color=GREY)
        f.seg((0, 0), (r, 0), color=BLUE)
        f.dot((0, 0), 2.6)
        if "r" in labels:
            f.text((r / 2, 0), labels["r"], dy=14, color=BLUE, size=13)
        if "h" in labels:
            f.text((0, hh / 2), labels["h"], dx=-8, color=BLUE, size=13, anchor="end")
        if "l" in labels:
            f.text((r / 2, hh / 2), labels["l"], dx=12, color=BLUE, size=13, anchor="start")
    return f.svg()


def plane(points, lo=-6, hi=6, segs=(), w=300, h=300):
    """The x–y plane with named points: points = [("P", (3, 4)), …]; segs = [((x1, y1), (x2, y2)), …]."""
    f = Fig(w, h, pad=22).fit([(lo, lo), (hi, hi)])
    for k in range(lo + 1, hi):
        if k:
            f.seg((k, -0.12), (k, 0.12), color=GREY, w=1)
            f.seg((-0.12, k), (0.12, k), color=GREY, w=1)
    f.arrow((lo, 0), (hi, 0))
    f.arrow((0, lo), (0, hi))
    f.text((hi, 0), "x", dx=-4, dy=14, size=13)
    f.text((0, hi), "y", dx=-12, dy=6, size=13)
    f.text((0, 0), "O", dx=-10, dy=13, size=12)
    for a, b in segs:
        f.seg(a, b, color=BLUE)
    for name, p in points:
        f.dot(p, color=BLUE)
        f.text(p, name, dx=(12 if p[0] >= 0 else -12), dy=(-11 if p[1] >= 0 else 13), size=13, bold=True,
               anchor="start" if p[0] >= 0 else "end")
    return f.svg()


def graph(pts, xlabel, ylabel, xticks, yticks, w=340, h=230):
    """A line graph through pts on labelled axes (velocity–time graphs and the like). Each axis has its own scale."""
    xm, ym = float(max(xticks)), float(max(yticks))
    X, Y = (lambda x: 4.0 * x / xm), (lambda y: 2.5 * y / ym)
    f = Fig(w, h, pad=38).fit([(-0.25, -0.3), (4.5, 2.95)])
    f.arrow((0, 0), (4.45, 0))
    f.arrow((0, 0), (0, 2.9))
    for x in xticks:
        f.seg((X(x), 0), (X(x), -0.06), color=GREY, w=1)
        f.text((X(x), 0), f"{x:g}", dy=13, size=11)
    for y in yticks:
        f.seg((0, Y(y)), (-0.06, Y(y)), color=GREY, w=1)
        f.text((0, Y(y)), f"{y:g}", dx=-8, size=11, anchor="end")
    for x, y in pts:
        if x and y:
            f.seg((X(x), 0), (X(x), Y(y)), dash=True, color=GREY, w=1)
            f.seg((0, Y(y)), (X(x), Y(y)), dash=True, color=GREY, w=1)
    f.path([(X(x), Y(y)) for x, y in pts], close=False, fill="none", color=BLUE, w=2.4)
    f.text((0, 0), "O", dx=-9, dy=12, size=11)
    f.text((4.45, 0), xlabel, dy=27, size=12, anchor="end")
    f.text((0, 2.9), ylabel, dx=6, dy=-9, size=12, anchor="start")
    return f.svg()


def incline(theta, block="m", w=320, h=210):
    """A block resting on a plane inclined at theta degrees to the horizontal."""
    t = math.radians(theta)
    L = 5.0
    A, B, Cc = (0.0, 0.0), (L * math.cos(t), 0.0), (L * math.cos(t), L * math.sin(t))
    u, nr = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    m = (0.58 * Cc[0], 0.58 * Cc[1])
    bw, bh = 0.95, 0.62
    box = [(m[0] + sx * bw / 2 * u[0] + k * bh * nr[0], m[1] + sx * bw / 2 * u[1] + k * bh * nr[1]) for sx, k in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
    f = Fig(w, h, pad=30).fit([A, B, Cc] + box)
    f.path([A, B, Cc])
    f.right(B, A, Cc, 9)
    f.path(box, fill="#dbeafe")
    cx, cy = centroid(box)
    f.text((cx, cy), block, size=12, bold=True)
    f.angle(A, B, Cc, f"{theta}°", r=34)
    return f.svg()


def network(kind, labels, w=340, h=170, cap=False):
    """Resistors (boxes) or capacitors (cap=True: pairs of plates) between the terminals A and B.
    kind: 'series', 'parallel', or 'mixed' (the first in series with the rest in parallel)."""
    f = Fig(w, h, pad=24).fit([(0, -1.6), (10, 1.6)])

    def box(cx, cy, label):
        if cap:
            f.path([(cx - 0.13, cy - 0.1), (cx + 0.13, cy - 0.1), (cx + 0.13, cy + 0.1), (cx - 0.13, cy + 0.1)], fill="#ffffff", color="#ffffff", w=2.4)
            f.seg((cx - 0.13, cy - 0.42), (cx - 0.13, cy + 0.42), w=2.2)
            f.seg((cx + 0.13, cy - 0.42), (cx + 0.13, cy + 0.42), w=2.2)
            f.text((cx, cy), label, dy=-24, size=12, color=BLUE)
            return
        f.path([(cx - 0.8, cy - 0.28), (cx + 0.8, cy - 0.28), (cx + 0.8, cy + 0.28), (cx - 0.8, cy + 0.28)], fill="#ffffff")
        f.text((cx, cy), label, dy=-17, size=12, color=BLUE)

    def par(x1, x2, labs):
        ys = [1.0, -1.0] if len(labs) == 2 else [1.3, 0.0, -1.3]
        f.seg((x1, ys[0]), (x1, ys[-1]))
        f.seg((x2, ys[0]), (x2, ys[-1]))
        for y, lab in zip(ys, labs):
            f.seg((x1, y), (x2, y))
            box((x1 + x2) / 2, y, lab)

    if kind == "series":
        f.seg((0.4, 0), (9.6, 0))
        n = len(labels)
        for i, lab in enumerate(labels):
            box(0.4 + 9.2 * (i + 1) / (n + 1), 0, lab)
    elif kind == "parallel":
        f.seg((0.4, 0), (3.2, 0))
        f.seg((6.8, 0), (9.6, 0))
        par(3.2, 6.8, labels)
    else:
        f.seg((0.4, 0), (5.2, 0))
        box(2.8, 0, labels[0])
        f.seg((8.4, 0), (9.6, 0))
        par(5.2, 8.4, labels[1:])
    for x, name in ((0.4, "A"), (9.6, "B")):
        f.dot((x, 0))
        f.text((x, 0), name, dy=16, bold=True)
    return f.svg()
