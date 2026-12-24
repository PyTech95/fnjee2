"""Mathematics, Class 11 — straight lines, conic sections and three-dimensional geometry."""
import math

from . import fig
from .core import Fraction as F
from .core import Q, br, family, fr, need, nf, sgn, tm
from .m9g import triple

M, C = "Mathematics", 11
QUADS = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 10, 11, 15), (2, 5, 14, 15), (1, 12, 12, 17), (8, 9, 12, 17), (4, 13, 16, 21), (6, 10, 15, 19), (2, 4, 4, 6), (4, 6, 12, 14), (3, 6, 6, 9)]


def line(a, b, c) -> str:
    """ax + by + c = 0 with whole-number coefficients, no common factor and a positive leading coefficient."""
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(c)) or 1
    a, b, c = a // g, b // g, c // g
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    parts = []
    for k, v in ((a, "x"), (b, "y")):
        if k:
            parts.append(tm(k, v, first=not parts))
    return " ".join(parts) + (f" {sgn(c)}" if c else "") + " = 0"


def norm_line(a, b, c):
    """The coefficients as line() prints them."""
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(c)) or 1
    a, b, c = a // g, b // g, c // g
    return (-a, -b, -c) if a < 0 or (a == 0 and b < 0) else (a, b, c)


def P(p):
    return f"({nf(p[0])}, {nf(p[1])})"


@family(M, C, "Straight Lines", "Slope of a line", "easy", n=700)
def m11_slope(r):
    t = r.int(1, 4)
    x1, y1, x2, y2 = r.int(-9, 9), r.int(-9, 9), r.int(-9, 9), r.int(-9, 9)
    need(x1 != x2 and y1 != y2)
    m = F(y2 - y1, x2 - x1)
    if t == 1:
        return Q(f"Find the slope of the line passing through the points {P((x1, y1))} and {P((x2, y2))}.", m, "", [1 / m, -m, F(y2 + y1, x2 + x1) if x2 + x1 else m + 1],
                 f"m = (y₂ − y₁)/(x₂ − x₁) = ({nf(y2)} − ({nf(y1)}))/({nf(x2)} − ({nf(x1)})) = {fr(m)}.", frac=True)
    if t == 2:
        return Q(f"Find the slope of a line perpendicular to the line joining the points {P((x1, y1))} and {P((x2, y2))}.", -1 / m, "", [m, 1 / m, -m],
                 f"Slope of the given line = {fr(m)}. The slope of a perpendicular line is its negative reciprocal: {fr(-1 / m)}.", frac=True)
    if t == 3:
        txt, deg = r.pick([("1", 45), ("−1", 135), ("√3", 60), ("−√3", 120), ("1/√3", 30), ("−1/√3", 150)])
        return Q(f"The slope of a line is {txt}. Find the angle that the line makes with the positive direction of the x-axis.", deg, "°", [x for x in (30, 45, 60, 120, 135, 150) if x != deg][:4],
                 f"tan θ = {txt}, with 0° ≤ θ < 180°, gives θ = {deg}°.", only={"mcq_single", "subjective"})
    mm, k = r.pick([F(1, 2), 1, 2, 3, F(-1, 2), -1, -2, F(3, 2), F(2, 3), -3, F(1, 3)]), None
    k = F(y1) + F(mm) * (x2 - x1)
    need(k.denominator == 1)
    return Q(f"The line through the points {P((x1, y1))} and ({nf(x2)}, k) has slope {fr(mm)}. Find the value of k.", k, "", [F(y1) - F(mm) * (x2 - x1), k + 1, F(y1) + F(mm) * (x2 + x1) if F(y1) + F(mm) * (x2 + x1) != k else k - 2],
             f"(k − ({nf(y1)}))/({nf(x2)} − ({nf(x1)})) = {fr(mm)}, so k = {nf(y1)} + ({fr(mm)}) × ({nf(x2 - x1)}) = {nf(k)}.")


@family(M, C, "Straight Lines", "Equation of a line and its intercepts", "medium", n=1100)
def m11_line(r):
    t = r.int(1, 5)
    x1, y1 = r.int(-8, 8), r.int(-8, 8)
    if t == 1:
        p, q = r.int(-5, 5), r.int(1, 4)
        need(p != 0)
        ans = line(p, -q, q * y1 - p * x1)
        return Q(f"Find the equation of the line that passes through the point {P((x1, y1))} and has slope {fr(F(p, q))}.", ans, "",
                 [line(p, q, -q * y1 - p * x1), line(p, -q, q * y1 + p * x1) if x1 else line(p, -q, q * y1 + 1), line(q, -p, p * y1 - q * x1) if abs(p) != q else line(p, -q, q * y1 - p * x1 + 2), line(p, -q, q * y1 - p * x1 + 3)],
                 f"y − ({nf(y1)}) = {fr(F(p, q))}(x − ({nf(x1)})). Clearing the brackets gives {ans}.")
    if t == 2:
        x2, y2 = r.int(-8, 8), r.int(-8, 8)
        need(x1 != x2 and y1 != y2)
        a, b = y2 - y1, x1 - x2
        c = -(a * x1 + b * y1)
        ans = line(a, b, c)
        return Q(f"Find the equation of the line passing through the points {P((x1, y1))} and {P((x2, y2))}.", ans, "",
                 [line(a, -b, -(a * x1 - b * y1)), line(b, a, -(b * x1 + a * y1)) if abs(a) != abs(b) else line(a, b, c + 2), line(a, b, c + 1), line(a, b, -c) if c else line(a, b, 3)],
                 f"Slope = ({nf(y2)} − {br(y1)})/({nf(x2)} − {br(x1)}) = {fr(F(y2 - y1, x2 - x1))}. Using the point {P((x1, y1))} and simplifying, the equation is {ans}.")
    a, b = r.int(-9, 9), r.int(-9, 9)
    need(a and b)
    xi, yi = r.int(-9, 9), r.int(-9, 9)
    if t == 3:
        need(xi and yi)
        c = math.lcm(abs(xi), abs(yi)) * r.pick([1, 1, 2])
        aa, bb = c // xi, c // yi
        eq = f"{tm(aa, 'x')} {tm(bb, 'y', first=False)} = {c}"
        if r.chance():
            return Q(f"Find the x-intercept of the line {eq}.", xi, "", [yi if yi != xi else -xi, c, -xi], f"Putting y = 0 gives {tm(aa, 'x')} = {c}, so x = {nf(xi)}.")
        return Q(f"Find the y-intercept of the line {eq}.", yi, "", [xi if yi != xi else -yi, c, -yi], f"Putting x = 0 gives {tm(bb, 'y')} = {c}, so y = {nf(yi)}.")
    if t == 4:
        need(xi > 0 and yi > 0)
        c = math.lcm(xi, yi)
        aa, bb = c // xi, c // yi
        eq = f"{tm(aa, 'x')} {tm(bb, 'y', first=False)} = {c}"
        f = fig.Fig(300, 260, pad=34).fit([(-0.12 * xi, -0.12 * yi), (1.25 * xi, 1.25 * yi)])
        f.path([(0, 0), (xi, 0), (0, yi)])
        f.arrow((-0.1 * xi, 0), (1.22 * xi, 0))
        f.arrow((0, -0.1 * yi), (0, 1.22 * yi))
        f.seg((1.15 * xi, -0.15 * yi), (-0.15 * xi, 1.15 * yi), color=fig.BLUE)
        f.text((0, 0), "O", dx=-10, dy=12, size=12)
        f.text((xi, 0), "A", dy=15, bold=True)
        f.text((0, yi), "B", dx=-12, bold=True)
        f.text((1.22 * xi, 0), "x", dy=13, size=12)
        f.text((0, 1.22 * yi), "y", dx=-10, size=12)
        return Q(f"The line {eq} meets the x-axis at A and the y-axis at B, as in the figure. Find the area of triangle OAB, where O is the origin.", F(xi * yi, 2), "square units",
                 [xi * yi, F(xi + yi, 2), F(xi * yi, 4)], f"The intercepts are OA = {xi} and OB = {yi}. Area = ½ × {xi} × {yi} = {nf(F(xi * yi, 2))} square units.", fig=f.svg(),
                 alt="The x- and y-axes with origin O and a straight line cutting the x-axis at A and the y-axis at B, forming the triangle OAB.")
    c = r.int(-12, 12)
    ans = line(b, -a, -(b * x1 - a * y1))
    par = r.chance()
    if par:
        ans = line(a, b, -(a * x1 + b * y1))
    return Q(f"Find the equation of the line through the point {P((x1, y1))} {'parallel' if par else 'perpendicular'} to the line {line(a, b, c)}.", ans, "",
             [line(b, -a, -(b * x1 - a * y1)) if par else line(a, b, -(a * x1 + b * y1)), line(a, -b, -(a * x1 - b * y1)) if par else line(b, a, -(b * x1 + a * y1)), line(a, b, c + 1) if par else line(b, -a, c + 1), line(a, b, a * x1 + b * y1 + 1)],
             f"A line {'parallel' if par else 'perpendicular'} to {line(a, b, c)} has the form {'ax + by + k = 0 with the same a and b' if par else 'bx − ay + k = 0'}. "
             f"Putting in {P((x1, y1))} to find k gives {ans}.")


@family(M, C, "Straight Lines", "Distance of a point from a line", "medium", n=900)
def m11_line_dist(r):
    t = r.int(1, 3)
    a, b, h = triple(r, 2, 40)
    a, b = a * r.pick([1, -1]), b * r.pick([1, -1])
    if t == 1:
        x0, y0, c = r.int(-8, 8), r.int(-8, 8), r.int(-20, 20)
        a, b, c = norm_line(a, b, c)                                   # as the line is printed
        h = math.isqrt(a * a + b * b)
        top = abs(a * x0 + b * y0 + c)
        d = F(top, h)
        need(d != 0)
        fq = d.denominator not in (1, 2, 4, 5, 10, 20, 25)
        val = fr(d) if fq else nf(d)
        return Q(f"Find the distance of the point {P((x0, y0))} from the line {line(a, b, c)}.", d, "units", [F(top, abs(a) + abs(b)), d * h, F(abs(a * x0 + b * y0), h) if c else d + 1],
                 f"d = |ax₁ + by₁ + c|/√(a² + b²) = |{nf(a)}({nf(x0)}) {sgn(b)}({nf(y0)}){' ' + sgn(c) if c else ''}|/√({nf(a * a)} + {nf(b * b)}) = {top}/{h}"
                 + ("" if val == f"{top}/{h}" else f" = {val}") + " units.", frac=fq)
    if t == 2:
        c1, c2 = r.int(-30, 30), r.int(-30, 30)
        need(c1 != c2 and math.gcd(math.gcd(abs(a), abs(b)), abs(c1)) == 1 and math.gcd(math.gcd(abs(a), abs(b)), abs(c2)) == 1)
        d = F(abs(c1 - c2), h)
        fq = d.denominator not in (1, 2, 4, 5, 10, 20, 25)
        return Q(f"Find the distance between the parallel lines {line(a, b, c1)} and {line(a, b, c2)}.", d, "units", [F(abs(c1 + c2), h) if c1 + c2 else d * 2, d * h, F(abs(c1 - c2), abs(a) + abs(b))],
                 f"d = |c₁ − c₂|/√(a² + b²) = {abs(c1 - c2)}/√({nf(a * a)} + {nf(b * b)}) = {fr(d) if fq else nf(d)} units.", frac=fq)
    p, q = r.int(1, 9), r.int(1, 9)
    k = F(-(p * q), 1)
    a1, b1 = r.int(1, 9), r.int(1, 9)
    b2 = r.int(1, 9)
    kk = F(-b1 * b2, a1)
    need(kk.denominator == 1)
    return Q(f"For what value of k are the lines {tm(a1, 'x')} {tm(b1, 'y', first=False)} = {r.int(1, 12)} and kx {tm(b2, 'y', first=False)} = {r.int(1, 12)} perpendicular to each other?", kk, "",
             [F(a1 * b2, b1) if F(a1 * b2, b1).denominator == 1 else -kk + 1, -kk, kk - 1],
             f"The lines are perpendicular when a₁a₂ + b₁b₂ = 0: {a1}k + {b1} × {b2} = 0, so k = {nf(kk)}.")


@family(M, C, "Conic Sections", "Circle", "medium", n=1000)
def m11_circle(r):
    t = r.int(1, 5)
    h, k, rad = r.int(-7, 7), r.int(-7, 7), r.int(1, 12)
    c = h * h + k * k - rad * rad
    eq = "x² + y²" + (f" {tm(-2 * h, 'x', first=False)}" if h else "") + (f" {tm(-2 * k, 'y', first=False)}" if k else "") + (f" {sgn(c)}" if c else "") + " = 0"
    if t == 1:
        need(h or k)
        return Q(f"Find the radius of the circle {eq}.", rad, "units", [rad * rad if rad > 1 else 4, abs(c) if abs(c) not in (0, rad) else rad + 2, rad + 1],
                 f"Here g = {nf(-h)}, f = {nf(-k)} and c = {nf(c)}. Radius = √(g² + f² − c) = √({h * h} + {k * k} − ({nf(c)})) = √{rad * rad} = {rad}.")
    if t == 2:
        need(h or k)
        return Q(f"Find the centre of the circle {eq}.", P((h, k)), "", [P((-h, -k)), P((2 * h, 2 * k)) if (h, k) != (0, 0) else P((1, 1)), P((k, h)) if h != k else P((h, -k)), P((-2 * h, -2 * k))],
                 f"Comparing with x² + y² + 2gx + 2fy + c = 0 gives g = {nf(-h)} and f = {nf(-k)}. The centre is (−g, −f) = {P((h, k))}.")
    if t == 3:
        f_ = fig.Fig(280, 260, pad=30).fit([(h - rad * 1.3, k - rad * 1.3), (h + rad * 1.3, k + rad * 1.3)])
        f_.circle((h, k), rad, fill=fig.SOFT)
        f_.seg((h, k), (h + rad * 0.8, k + rad * 0.6), color=fig.BLUE)
        f_.dot((h, k))
        f_.text((h, k), f"C{P((h, k))}", dy=14, size=12, bold=True)
        f_.text((h + rad * 0.4, k + rad * 0.3), f"{rad}", dx=-8, dy=-9, color=fig.BLUE, size=13)
        return Q(f"Find the equation of the circle with centre {P((h, k))} and radius {rad} units, shown in the figure.", eq, "",
                 ["x² + y²" + (f" {tm(2 * h, 'x', first=False)}" if h else "") + (f" {tm(2 * k, 'y', first=False)}" if k else " + 2y") + (f" {sgn(c)}" if c else "") + " = 0",
                  "x² + y²" + (f" {tm(-2 * h, 'x', first=False)}" if h else "") + (f" {tm(-2 * k, 'y', first=False)}" if k else "") + f" {sgn(h * h + k * k + rad * rad)} = 0",
                  "x² + y²" + (f" {tm(-h, 'x', first=False)}" if h else " − x") + (f" {tm(-k, 'y', first=False)}" if k else "") + (f" {sgn(c)}" if c else " − 1") + " = 0",
                  "x² + y²" + (f" {tm(-2 * h, 'x', first=False)}" if h else "") + (f" {tm(-2 * k, 'y', first=False)}" if k else "") + f" {sgn(c - rad)} = 0"],
                 f"(x − ({nf(h)}))² + (y − ({nf(k)}))² = {rad}². Expanding and collecting terms gives {eq}.", fig=f_.svg(),
                 alt=f"A circle with its centre C marked at {P((h, k))} and a radius of length {rad} drawn from the centre to the circle.")
    if t == 4:
        a, b, hh = triple(r, 2, 40)
        dx, dy = a * r.pick([1, -1]), b * r.pick([1, -1])
        x1, y1, x2, y2 = h - dx, k - dy, h + dx, k + dy
        need(max(abs(x1), abs(x2), abs(y1), abs(y2)) <= 40)
        return Q(f"The points {P((x1, y1))} and {P((x2, y2))} are the ends of a diameter of a circle. Find the radius of the circle.", hh, "units", [2 * hh, abs(dx) + abs(dy), hh + 1],
                 f"Diameter = √(({nf(x2)} − ({nf(x1)}))² + ({nf(y2)} − ({nf(y1)}))²) = √{4 * hh * hh} = {2 * hh}. Radius = {hh} units.")
    a, b, L = triple(r, 2, 30)
    need(rad < L)
    # a point at distance d from the centre with d² − r² a perfect square
    cand = [(dx, dy, math.isqrt(dx * dx + dy * dy - rad * rad)) for dx in range(-14, 15) for dy in range(-14, 15)
            if dx * dx + dy * dy > rad * rad and math.isqrt(dx * dx + dy * dy - rad * rad) ** 2 == dx * dx + dy * dy - rad * rad]
    need(cand)
    dx, dy, tl = r.pick(cand)
    need(tl > 0)
    return Q(f"Find the length of the tangent drawn from the point {P((h + dx, k + dy))} to the circle {eq}.", tl, "units", [math.isqrt(dx * dx + dy * dy) or tl + 1, tl * tl if tl > 1 else 3, tl + rad],
             f"Length of the tangent = √S₁, where S₁ is the value of x² + y² + 2gx + 2fy + c at the point. Here S₁ = {tl * tl}, so the length is {tl} units.")


@family(M, C, "Conic Sections", "Parabola", "medium", n=450)
def m11_parabola(r):
    a = r.pick([F(1, 4), F(1, 2), F(3, 4), 1, F(5, 4), F(3, 2), 2, F(5, 2), 3, 4, 5, 6, 7, 8, 9, 10, 12])
    a = F(a)
    kind = r.int(1, 4)                                                   # y² = 4ax, y² = −4ax, x² = 4ay, x² = −4ay
    eq = {1: f"y² = {tm(4 * a, 'x')}", 2: f"y² = {tm(-4 * a, 'x')}", 3: f"x² = {tm(4 * a, 'y')}", 4: f"x² = {tm(-4 * a, 'y')}"}[kind]
    focus = {1: (a, 0), 2: (-a, 0), 3: (0, a), 4: (0, -a)}[kind]
    direc = {1: f"x = {fr(-a)}", 2: f"x = {fr(a)}", 3: f"y = {fr(-a)}", 4: f"y = {fr(a)}"}[kind]
    t = r.int(1, 3)
    fp = lambda p: f"({fr(p[0])}, {fr(p[1])})"                           # noqa: E731
    if t == 1:
        return Q(f"Find the coordinates of the focus of the parabola {eq}.", fp(focus), "", [fp((-focus[0], -focus[1])), fp((focus[1], focus[0])), fp((4 * focus[0], 4 * focus[1])), fp((-focus[1], -focus[0]))],
                 f"Comparing with the standard form gives 4a = {fr(4 * a)}, so a = {fr(a)}. The focus is {fp(focus)}.")
    if t == 2:
        others = [f"x = {fr(a)}", f"x = {fr(-a)}", f"y = {fr(a)}", f"y = {fr(-a)}", f"x = {fr(-4 * a)}" if kind <= 2 else f"y = {fr(-4 * a)}"]
        return Q(f"Find the equation of the directrix of the parabola {eq}.", direc, "", [o for o in others if o != direc],
                 f"Comparing with the standard form gives a = {fr(a)}. The directrix is the line {direc}.")
    return Q(f"Find the length of the latus rectum of the parabola {eq}.", 4 * a, "units", [a, 2 * a, 8 * a], f"Length of the latus rectum = 4a = {fr(4 * a)} units.")


@family(M, C, "Conic Sections", "Ellipse and hyperbola", "medium", n=800)
def m11_ellipse(r):
    p, q, h = triple(r, 2, 30)
    t = r.int(1, 4)
    if r.chance():                                                       # ellipse: a = h, b = p, c = q
        a, b, c = h, p, q
        vert = r.chance(0.3)
        eq = f"x²/{b * b} + y²/{a * a} = 1" if vert else f"x²/{a * a} + y²/{b * b} = 1"
        name = "ellipse"
    else:                                                                # hyperbola: a = p, b = q, c = h
        a, b, c = p, q, h
        vert = False
        eq = f"x²/{a * a} − y²/{b * b} = 1"
        name = "hyperbola"
    rel = f"c² = a² {'−' if name == 'ellipse' else '+'} b² = {a * a} {'−' if name == 'ellipse' else '+'} {b * b} = {c * c}"
    if t == 1:
        return Q(f"Find the eccentricity of the {name} {eq}.", F(c, a), "", [F(b, a), F(a, c) if name == "ellipse" else F(c, b), F(c * c, a * a)], f"a = {a} and b = {b}; {rel}, so c = {c}. e = c/a = {fr(F(c, a))}.", frac=True)
    if t == 2:
        foci = f"(0, ±{c})" if vert else f"(±{c}, 0)"
        return Q(f"Find the coordinates of the foci of the {name} {eq}.", foci, "", [f"(±{c}, 0)" if vert else f"(0, ±{c})", f"(±{a}, 0)", f"(±{b}, 0)" if b != c else f"(±{a + b}, 0)", f"(0, ±{a})" if not vert else f"(0, ±{b})"],
                 f"a = {a} and b = {b}; {rel}, so c = {c}. The foci are {foci}.")
    if t == 3:
        lr = F(2 * b * b, a)
        return Q(f"Find the length of the latus rectum of the {name} {eq}.", lr, "units", [F(2 * a * a, b), F(b * b, a), F(2 * b, a)], f"Length of the latus rectum = 2b²/a = (2 × {b * b})/{a} = {fr(lr)} units.", frac=lr.denominator != 1)
    if name == "ellipse":
        major = r.chance()
        return Q(f"Find the length of the {'major' if major else 'minor'} axis of the ellipse {eq}.", 2 * a if major else 2 * b, "units", [2 * b if major else 2 * a, a if major else b, 2 * c],
                 f"a² = {a * a} and b² = {b * b}, so a = {a} and b = {b}. The {'major' if major else 'minor'} axis has length {'2a' if major else '2b'} = {2 * a if major else 2 * b} units.")
    return Q(f"Find the distance between the foci of the hyperbola {eq}.", 2 * c, "units", [c, 2 * a, 2 * b], f"{rel}, so c = {c}. Distance between the foci = 2c = {2 * c} units.")


def P3(p):
    return f"({nf(p[0])}, {nf(p[1])}, {nf(p[2])})"


@family(M, C, "Introduction to Three Dimensional Geometry", "Distance and section formulae in space", "easy", n=1000)
def m11_3d(r):
    t = r.int(1, 5)
    x1, y1, z1 = r.int(-7, 7), r.int(-7, 7), r.int(-7, 7)
    if t == 1:
        a, b, c, d = r.pick(QUADS)
        a, b, c = r.mix([a, b, c])
        A, B = (x1, y1, z1), (x1 + a * r.pick([1, -1]), y1 + b * r.pick([1, -1]), z1 + c * r.pick([1, -1]))
        return Q(f"Find the distance between the points {P3(A)} and {P3(B)}.", d, "units", [a + b + c, d + 1, d - 1],
                 f"Distance = √({a}² + {b}² + {c}²) = √{d * d} = {d} units.")
    if t == 2:
        a, b, h = triple(r, 3, 60)
        other = r.int(-9, 9)
        axis, pt = r.pick([("x-axis", (other, a, b)), ("y-axis", (a, other, b)), ("z-axis", (a, b, other))])
        pt = tuple(v * r.pick([1, -1]) if v != other else v for v in pt)
        return Q(f"Find the distance of the point {P3(pt)} from the {axis}.", h, "units", [abs(other) if abs(other) != h else h + 2, a + b, math.isqrt(a * a + b * b + other * other) or h + 1],
                 f"The distance of (x, y, z) from the {axis} is the square root of the sum of the squares of the other two coordinates: √({a}² + {b}²) = {h} units.")
    x2, y2, z2 = r.int(-9, 9), r.int(-9, 9), r.int(-9, 9)
    if t == 3:
        need((x1 + x2) % 2 == 0 and (y1 + y2) % 2 == 0 and (z1 + z2) % 2 == 0 and (x1, y1, z1) != (x2, y2, z2))
        mid = ((x1 + x2) // 2, (y1 + y2) // 2, (z1 + z2) // 2)
        return Q(f"Find the mid-point of the line segment joining the points {P3((x1, y1, z1))} and {P3((x2, y2, z2))}.", P3(mid), "",
                 [P3((x2 - x1, y2 - y1, z2 - z1)), P3((x1 + x2, y1 + y2, z1 + z2)), P3((mid[0] + 1, mid[1], mid[2] - 1)), P3((mid[1], mid[0], mid[2])) if mid[0] != mid[1] else P3((mid[0], mid[1], -mid[2] - 1))],
                 f"Mid-point = (({nf(x1)} {sgn(x2)})/2, ({nf(y1)} {sgn(y2)})/2, ({nf(z1)} {sgn(z2)})/2) = {P3(mid)}.")
    if t == 4:
        m, n = r.pick([(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2), (1, 4), (4, 1), (3, 4), (2, 5)])
        pt = (F(m * x2 + n * x1, m + n), F(m * y2 + n * y1, m + n), F(m * z2 + n * z1, m + n))
        need(all(v.denominator == 1 for v in pt) and (x1, y1, z1) != (x2, y2, z2))
        wrong = (F(n * x2 + m * x1, m + n), F(n * y2 + m * y1, m + n), F(n * z2 + m * z1, m + n))
        return Q(f"Find the point that divides the line segment joining {P3((x1, y1, z1))} and {P3((x2, y2, z2))} internally in the ratio {m} : {n}.", P3(pt), "",
                 [P3(wrong) if all(v.denominator == 1 for v in wrong) and wrong != pt else P3((pt[0] + 1, pt[1], pt[2])), P3((pt[0], pt[1] - 1, pt[2] + 1)), P3((pt[2], pt[1], pt[0])) if pt[0] != pt[2] else P3((pt[0] - 2, pt[1], pt[2])), P3((pt[0], -pt[1] - 1, pt[2]))],
                 f"Each coordinate is ({m} × second + {n} × first)/({m} + {n}). This gives {P3(pt)}.")
    x3, y3, z3 = r.int(-9, 9), r.int(-9, 9), r.int(-9, 9)
    need((x1 + x2 + x3) % 3 == 0 and (y1 + y2 + y3) % 3 == 0 and (z1 + z2 + z3) % 3 == 0)
    g = ((x1 + x2 + x3) // 3, (y1 + y2 + y3) // 3, (z1 + z2 + z3) // 3)
    return Q(f"Find the centroid of the triangle whose vertices are {P3((x1, y1, z1))}, {P3((x2, y2, z2))} and {P3((x3, y3, z3))}.", P3(g), "",
             [P3((x1 + x2 + x3, y1 + y2 + y3, z1 + z2 + z3)), P3((g[0] + 1, g[1] - 1, g[2])), P3((g[0], g[1], g[2] + 2)), P3((-g[0] - 1, g[1], g[2]))],
             f"Centroid = (sum of the x-coordinates/3, sum of the y-coordinates/3, sum of the z-coordinates/3) = {P3(g)}.")
