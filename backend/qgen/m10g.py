"""Mathematics, Class 10 — triangles, coordinate geometry, heights and distances, circles, mensuration (with figures)."""
import math

from . import fig
from .core import Fraction as F
from .core import Q, br, dp2, family, fr, need, nf, sgn, tm
from .fig import Fig
from .m9g import cos, sin, tri_sides, triple

M, C = "Mathematics", 10


@family(M, C, "Triangles", "Basic proportionality theorem", "medium", n=520)
def m10_bpt(r):
    p, q = r.int(1, 6), r.int(1, 6)
    k1, k2 = r.pick([1, 1.5, 2, 2.5, 3, 4]), r.pick([1, 1.2, 1.5, 2, 3, 3.5])
    need(p != q and k1 != k2)
    AD, DB, AE, EC = p * k1, q * k1, p * k2, q * k2
    AB, AC = AD + DB, AE + EC
    BC = r.pick([0.7, 0.85, 1.0]) * max(AB, AC)
    need(abs(AB - AC) < 0.9 * BC and BC < 0.95 * (AB + AC))
    B, Cc, A = tri_sides(BC, AC, AB)
    t = p / (p + q)
    D, E = (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])), (A[0] + t * (Cc[0] - A[0]), A[1] + t * (Cc[1] - A[1]))
    ask = r.pick(["AD", "DB", "AE", "EC"])
    val = {"AD": AD, "DB": DB, "AE": AE, "EC": EC}
    lab = {k: ("x" if k == ask else f"{nf(v)} cm") for k, v in val.items()}
    g = fig.centroid([A, B, Cc])

    def extra(f, pts):
        f.seg(D, E, color=fig.BLUE)
        f.away(D, g, "D", bold=True)
        f.away(E, g, "E", bold=True)
        f.side(A, D, lab["AD"], g, size=12)
        f.side(D, B, lab["DB"], g, size=12)
        f.side(A, E, lab["AE"], g, size=12)
        f.side(E, Cc, lab["EC"], g, size=12)
    svg = fig.triangle(A, B, Cc, "ABC", extra=extra, w=350, h=250)
    given = ", ".join(f"{k} = {nf(v)} cm" for k, v in val.items() if k != ask)
    v = val[ask]
    return Q(f"In triangle ABC, DE is parallel to BC, with D on AB and E on AC. If {given}, find {ask}.", v, "cm",
             [val["DB" if ask == "AD" else "AD"] * val["EC"] / val["AE"] if ask in ("AD", "DB") else v + 1, v + 0.5, v * 2, abs(AD + AE - v) + 1],
             f"By the basic proportionality theorem, AD/DB = AE/EC, i.e. {nf(AD) if ask != 'AD' else 'x'}/{nf(DB) if ask != 'DB' else 'x'} = "
             f"{nf(AE) if ask != 'AE' else 'x'}/{nf(EC) if ask != 'EC' else 'x'}. Solving, {ask} = {nf(v)} cm.", fig=svg,
             alt="Triangle ABC with a line DE parallel to BC, D on AB and E on AC; three of the lengths AD, DB, AE and EC are given and the fourth is marked x.")


@family(M, C, "Triangles", "Similar triangles", "medium", n=420)
def m10_similar(r):
    a, b, c = r.int(3, 14), r.int(4, 15), r.int(5, 16)
    need(a < b + c and b < a + c and c < a + b and len({a, b, c}) == 3)
    k = r.pick([F(1, 2), F(3, 2), 2, F(5, 2), 3, 4, F(2, 3), F(4, 3)])
    pa, pb, pc = a * k, b * k, c * k
    need(all(F(x).denominator in (1, 2) for x in (pa, pb, pc)))
    t = r.int(1, 3)
    if t == 1:
        return Q(f"Triangles ABC and PQR are similar, with AB = {a} cm, BC = {b} cm and PQ = {nf(pa)} cm. Find QR.", pb, "cm",
                 [F(b * a, 1) / pa if F(b * a) / pa != pb else pb + 1, pb + 1, b + (pa - a), pb * 2],
                 f"Corresponding sides are proportional: AB/PQ = BC/QR, so {a}/{nf(pa)} = {b}/QR and QR = {nf(pb)} cm.")
    per, pper = a + b + c, (a + b + c) * k
    if t == 2:
        return Q(f"Triangle ABC is similar to triangle PQR. The perimeter of triangle ABC is {per} cm, AB = {a} cm and PQ = {nf(pa)} cm. "
                 f"Find the perimeter of triangle PQR.", pper, "cm", [per + (pa - a), pper + 2, F(per * a) / pa if F(per * a) / pa != pper else pper + 3, pper * 2],
                 f"The ratio of the perimeters of similar triangles equals the ratio of corresponding sides: perimeter of PQR = {per} × {nf(pa)}/{a} = {nf(pper)} cm.")
    return Q(f"The perimeters of two similar triangles are {per} cm and {nf(pper)} cm. If one side of the first triangle is {c} cm, "
             f"find the corresponding side of the second triangle.", pc, "cm", [F(c * per) / pper if F(c * per) / pper != pc else pc + 1, pc + 2, c + (pper - per), pc * 2],
             f"Corresponding sides are in the ratio of the perimeters: side = {c} × {nf(pper)}/{per} = {nf(pc)} cm.")


@family(M, C, "Triangles", "Similar triangles: shadows", "easy", n=300)
def m10_shadow(r):
    # the thing measured, with the greatest height it can sensibly have (m)
    what, cap = r.pick([("tower", 120), ("building", 90), ("tree", 30), ("lamp post", 12), ("flagstaff", 30), ("chimney", 60), ("electric pole", 15), ("minar", 75)])
    ref, h1 = r.pick([("A vertical pole", r.int(2, 12)), ("A vertical stick", r.pick([1, 1.5, 2, 2.5, 3])), ("A vertical pole", r.int(2, 8))])
    s1, m = r.pick([1, 1.5, 2, 2.5, 3, 4, 5, 6, 7.5, 8, 9, 10, 12]), r.int(2, 30)
    need(h1 != s1 and 0.3 <= h1 / s1 <= 3)                      # the sun neither on the horizon nor overhead
    h2, s2 = h1 * m, s1 * m
    need(h2 <= cap and h2 >= 3 * h1 * (1 if cap > 15 else 0.5) and h2 == int(h2))
    return Q(f"{ref} {nf(h1)} m {'high' if 'pole' in ref else 'long'} casts a shadow {nf(s1)} m long on the ground. At the same time, a {what} casts a shadow {nf(s2)} m long. "
             f"Find the height of the {what}.", h2, "m", [s2, s1 * s2 / h1 if s1 * s2 / h1 != h2 else h2 + 2, h2 + h1, h1 + s2],
             f"The {ref.split()[-1]} and the {what} with their shadows form similar triangles, so height/{nf(s2)} = {nf(h1)}/{nf(s1)}. "
             f"Height = {nf(h1)} × {nf(s2)}/{nf(s1)} = {nf(h2)} m.")


@family(M, C, "Triangles", "Pythagoras theorem", "easy", n=260)
def m10_pythagoras(r):
    a, b, c = triple(r, 6, 130)
    t = r.int(1, 3)
    A, B, P = (0, 0), (a, 0), (a, b)
    if t == 1:
        obj = r.pick(["ladder", "ladder", "bamboo pole"])
        need(c <= (26 if obj == "ladder" else 15) and b > a)        # it leans steeply, as ladders do
        svg = fig.triangle(A, B, P, "ABC", sides={"AB": f"{a} m", "BC": "?", "CA": f"{c} m"}, right="B")
        return Q(f"A {obj} {c} m long leans against a vertical wall with its foot {a} m away from the wall. How high up the wall does it reach?", b, "m",
                 [c - a, b + 1, c + a - b if c + a - b not in (b, c - a) else b + 3, b - 1],
                 f"Height = √({c}² − {a}²) = √{b * b} = {b} m.", fig=svg,
                 alt=f"A right-angled triangle formed by the ground, a wall and a {obj}; the base is {a} m and the {obj} is {c} m long.")
    if t == 2:
        d1, d2 = r.pick([("east", "north"), ("west", "south"), ("north", "east"), ("south", "west")])
        name = r.name()
        return Q(f"{name} walks {a} m due {d1} and then {b} m due {d2}. How far is {name} from the starting point?", c, "m",
                 [a + b, c + 1, abs(a - b) + c // 2, c - 2],
                 f"The two parts of the walk are at right angles, so distance = √({a}² + {b}²) = √{c * c} = {c} m.")
    return Q(f"The two shorter sides of a right-angled triangle are {a} cm and {b} cm. Find the length of its hypotenuse.", c, "cm",
             [a + b, c + 2, c - 1, a * b // 2 if a * b // 2 != c else c + 5], f"Hypotenuse = √({a}² + {b}²) = √{c * c} = {c} cm.")


def pt(p):
    return f"({nf(p[0])}, {nf(p[1])})"


@family(M, C, "Coordinate Geometry", "Distance formula", "easy", n=560)
def m10_distance(r):
    a, b, c = triple(r, 3, 45)
    x1, y1 = r.int(-8, 8), r.int(-8, 8)
    sx, sy = r.pick([1, -1]), r.pick([1, -1])
    x2, y2 = x1 + sx * a, y1 + sy * b
    need(abs(x2) <= 30 and abs(y2) <= 30)
    A, B = (x1, y1), (x2, y2)
    t = r.int(1, 3)
    work = f"√[({nf(x2)} − {br(x1)})² + ({nf(y2)} − {br(y1)})²] = √({a * a} + {b * b}) = √{c * c} = {c}"
    if t == 1:
        return Q(r.pick([f"Find the distance between the points A{pt(A)} and B{pt(B)}.", f"What is the distance between the points {pt(A)} and {pt(B)}?"]),
                 c, "units", [a + b, c + 1, abs(a - b) if abs(a - b) not in (0, c) else c + 3, c - 1], f"Distance = {work} units.")
    if t == 2:
        return Q(f"Find the distance of the point P({nf(sx * a)}, {nf(sy * b)}) from the origin.", c, "units", [a + b, c + 1, max(a, b), c + 2],
                 f"Distance from the origin = √(x² + y²) = √({a * a} + {b * b}) = {c} units.")
    y_other = y1 - sy * b
    two = sorted([y2, y_other])
    ans = f"{nf(two[0])} or {nf(two[1])}"
    return Q(f"The distance between the points P({nf(x1)}, {nf(y1)}) and Q({nf(x2)}, y) is {c} units. Find the possible values of y.", ans, "",
             [f"{nf(-two[0])} or {nf(-two[1])}", f"{nf(two[0] + 1)} or {nf(two[1] + 1)}", f"{nf(two[1])} only", f"{nf(two[0] - 2)} or {nf(two[1] + 2)}"],
             f"({nf(x2)} − {br(x1)})² + (y − {br(y1)})² = {c * c} gives (y {sgn(-y1)})² = {b * b}, so y {sgn(-y1)} = ±{b}. Hence y = {ans}.")


@family(M, C, "Coordinate Geometry", "Section formula", "medium", n=720)
def m10_section(r):
    m, n = r.int(1, 5), r.int(1, 5)
    x1, y1 = r.int(-9, 9), r.int(-9, 9)
    px, py = r.int(-6, 6), r.int(-6, 6)
    t = r.int(1, 3)
    if t == 2:
        m = n = 1
    need(math.gcd(m, n) == 1)
    # P divides AB in m : n  →  B = P + (n/m)(P − A) must have whole-number coordinates
    bx, by = F(px * (m + n) - n * x1, m), F(py * (m + n) - n * y1, m)
    need(bx.denominator == 1 and by.denominator == 1 and (bx, by) != (x1, y1) and abs(bx) <= 20 and abs(by) <= 20)
    A, B, P = (x1, y1), (int(bx), int(by)), (px, py)
    if t == 2:
        return Q(f"Find the coordinates of the mid-point of the line segment joining A{pt(A)} and B{pt(B)}.", pt(P), "",
                 [pt((px + 1, py)), pt((B[0] - x1, B[1] - y1)), pt((py, px)) if px != py else pt((px, py + 1)), pt((2 * px, 2 * py)) if P != (0, 0) else pt((1, 1))],
                 f"Mid-point = (({nf(x1)} {sgn(B[0])})/2, ({nf(y1)} {sgn(B[1])})/2) = {pt(P)}.")
    need(m != n)
    if t == 1:
        return Q(f"Find the coordinates of the point which divides the line segment joining A{pt(A)} and B{pt(B)} internally in the ratio {m} : {n}.", pt(P), "",
                 [pt((F(n * B[0] + m * x1, m + n), F(n * B[1] + m * y1, m + n))) if (n * B[0] + m * x1) % (m + n) == 0 and (n * B[1] + m * y1) % (m + n) == 0 else pt((px + 1, py - 1)),
                  pt((py, px)) if px != py else pt((px - 1, py)), pt((px, -py)) if py else pt((px, 2)), pt((px + 2, py))],
                 f"x = ({m} × {br(B[0])} + {n} × {br(x1)})/({m} + {n}) = {nf(px)} and y = ({m} × {br(B[1])} + {n} × {br(y1)})/({m} + {n}) = {nf(py)}. The point is {pt(P)}.")
    need(B[0] != x1)
    return Q(f"In what ratio does the point P{pt(P)} divide the line segment joining A{pt(A)} and B{pt(B)}?", f"{m} : {n}", "",
             [f"{n} : {m}", f"{m} : {m + n}", f"{m + n} : {n}", f"1 : {m + n}"],
             f"Let the ratio be k : 1. Then ({tm(B[0], 'k')} {sgn(x1)})/(k + 1) = {nf(px)}, which gives k = {fr(F(m, n))}. The ratio is {m} : {n}.")


def rt_fig(base, height, labels, w=330, h=220):
    """A right-angled triangle standing on the ground: P (observer) – F (foot) – T (top)."""
    P, Fp, T = (0.0, 0.0), (float(base), 0.0), (float(base), float(height))
    f = Fig(w, h, pad=40).fit([P, Fp, T])
    f.path([P, Fp, T])
    f.right(Fp, P, T, 9)
    g = fig.centroid([P, Fp, T])
    if "base" in labels:
        f.side(P, Fp, labels["base"], g, size=13)
    if "height" in labels:
        f.side(Fp, T, labels["height"], g, size=13)
    if "hyp" in labels:
        f.side(P, T, labels["hyp"], g, size=13)
    if "angle" in labels:
        f.angle(P, Fp, T, labels["angle"], r=30)
    return f.svg()


@family(M, C, "Some Applications of Trigonometry", "Heights and distances", "medium", n=650)
def m10_heights(r):
    th, k = r.pick([30, 45, 60]), r.int(4, 60)
    tan = {30: 1 / math.sqrt(3), 45: 1.0, 60: math.sqrt(3)}[th]
    obj, low, cap = r.pick([("tower", 15, 150), ("building", 8, 100), ("tree", 4, 30), ("pole", 4, 20), ("lighthouse", 15, 60), ("chimney", 12, 80),
                            ("flagstaff", 4, 30), ("temple", 10, 60)])
    t = r.int(1, 5)
    need(t in (3, 4) or low <= k * (math.sqrt(3) if th == 60 else 1) <= cap)
    alt = "A right-angled triangle showing a vertical height, the distance along the ground and the line of sight, with the angle at the ground marked."
    r3 = lambda n: f"{n}√3"                                                          # noqa: E731
    if t == 1:      # height from distance
        if th == 45:
            d, h, hs, ds = k, k, f"{k}", f"{k}"
        elif th == 60:
            d, h, hs, ds = k, k * math.sqrt(3), r3(k), f"{k}"
        else:
            d, h, hs, ds = k * math.sqrt(3), k, f"{k}", r3(k)
        num = th != 60
        q = f"The angle of elevation of the top of a {obj} from a point on the ground, {ds} m away from its foot, is {th}°. Find the height of the {obj}."
        sol = f"tan {th}° = height/distance, so height = {ds} × tan {th}° = {hs} m."
        svg = rt_fig(d, h, {"base": f"{ds} m", "angle": f"{th}°", "height": "h"})
        if num:
            return Q(q, k, "m", [k * 2, k * 3, k + 5, k // 2 if k % 2 == 0 else k + 3], sol, fig=svg, alt=alt)
        return Q(q, f"{hs} m", "", [f"{k} m", f"{k}/√3 m", f"{2 * k} m", f"{k}√2 m"], sol, fig=svg, alt=alt)
    if t == 2:      # distance from height
        if th == 45:
            h, d, hs, ds, num = k, k, f"{k}", f"{k}", True
        elif th == 30:
            h, d, hs, ds, num = k, k * math.sqrt(3), f"{k}", r3(k), False
        else:
            h, d, hs, ds, num = k * math.sqrt(3), k, r3(k), f"{k}", True
        q = f"From a point on the ground, the angle of elevation of the top of a {obj} {hs} m high is {th}°. Find the distance of the point from the foot of the {obj}."
        sol = f"tan {th}° = height/distance, so distance = {hs} ÷ tan {th}° = {ds} m."
        svg = rt_fig(d, h, {"height": f"{hs} m", "angle": f"{th}°", "base": "d"})
        if num:
            return Q(q, k, "m", [k * 2, k * 3, k + 4, k + 10], sol, fig=svg, alt=alt)
        return Q(q, f"{ds} m", "", [f"{k} m", f"{k}/√3 m", f"{2 * k} m", f"{k}√2 m"], sol, fig=svg, alt=alt)
    if t == 3:      # kite / string
        need(th in (30, 60))
        if th == 30:
            h, L, hs = k, 2 * k, f"{k}"
        else:
            h, L, hs = k * math.sqrt(3), 2 * k, r3(k)
        svg = rt_fig(h / tan, h, {"height": f"{hs} m", "angle": f"{th}°", "hyp": "?"})
        return Q(f"A kite is flying at a height of {hs} m above the ground. Its string, held at the ground, makes an angle of {th}° with the ground. "
                 "Find the length of the string, assuming there is no slack.", L, "m", [k, L + k, 3 * k, L * 2],
                 f"sin {th}° = height/length, so length = {hs} ÷ sin {th}° = {L} m.", fig=svg, alt=alt)
    if t == 4:      # ladder
        L = 2 * k
        need(th in (30, 60) and k <= 16 and (th == 60 or k <= 6))
        foot = k if th == 60 else None
        ladder = "A ladder" if L <= 20 else "The ladder of a fire engine,"
        if th == 60:
            svg = rt_fig(k, k * math.sqrt(3), {"hyp": f"{L} m", "angle": "60°", "base": "?"})
            return Q(f"{ladder} {L} m long{',' if L > 20 else ''} leans against a vertical wall and makes an angle of 60° with the ground. How far is the foot of the ladder from the wall?",
                     foot, "m", [L, k + 2, 3 * k, k + 5], f"cos 60° = distance/{L}, so distance = {L} × 1/2 = {k} m.", fig=svg, alt=alt)
        svg = rt_fig(k * math.sqrt(3), k, {"hyp": f"{L} m", "angle": "30°", "height": "?"})
        return Q(f"A ladder {L} m long leans against a low wall and makes an angle of 30° with the ground. How high up the wall does it reach?",
                 k, "m", [L, k + 2, 3 * k, k + 5], f"sin 30° = height/{L}, so height = {L} × 1/2 = {k} m.", fig=svg, alt=alt)
    if th == 45:    # the sun's elevation
        hs, ss = f"{k}", f"{k}"
    elif th == 30:
        hs, ss = f"{k}", r3(k)
    else:
        hs, ss = r3(k), f"{k}"
    return Q(f"A {obj} {hs} m high casts a shadow {ss} m long on level ground. Find the angle of elevation of the sun.", th, "°",
             [x for x in (30, 45, 60, 90, 15) if x != th],
             f"tan θ = height/shadow = {hs}/{ss} = {'1' if th == 45 else '1/√3' if th == 30 else '√3'}, so θ = {th}°.", only={"mcq_single", "subjective"})


@family(M, C, "Circles", "Length of a tangent", "medium", n=150)
def m10_tangent_len(r):
    a, b, c = triple(r, 5, 65)
    O, P, T = (0.0, 0.0), (float(c), 0.0), (a * a / c, a * b / c)
    f = Fig(340, 220).fit([(-a, -a), (c, a)])
    f.circle(O, a)
    f.seg(O, T, color=fig.BLUE)
    f.seg(T, P)
    f.seg(O, P, dash=True, color=fig.GREY)
    f.right(T, O, P, 8)
    f.dot(O)
    f.text(O, "O", dx=-11, dy=10, bold=True)
    f.text(P, "P", dx=12, bold=True)
    f.away(T, O, "T", bold=True)
    alt = "A circle with centre O, an external point P and a tangent PT touching the circle at T; the radius OT is joined."
    ask = r.pick(["tan", "op", "rad"])
    if ask == "tan":
        return Q(f"From a point P, {c} cm away from the centre of a circle of radius {a} cm, a tangent PT is drawn to the circle. Find the length of PT.", b, "cm",
                 [c - a, b + 1, c + a - b if c + a - b != b else b + 4, b + 2],
                 f"The radius OT is perpendicular to the tangent, so PT = √(OP² − OT²) = √({c}² − {a}²) = √{b * b} = {b} cm.", fig=f.svg(), alt=alt)
    if ask == "op":
        return Q(f"The length of the tangent drawn from a point P to a circle of radius {a} cm is {b} cm. Find the distance of P from the centre of the circle.", c, "cm",
                 [a + b, c + 1, c - 1, b + 2 if b + 2 != c else b + 4],
                 f"OT is perpendicular to PT, so OP = √(OT² + PT²) = √({a}² + {b}²) = √{c * c} = {c} cm.", fig=f.svg(), alt=alt)
    return Q(f"A tangent PT of length {b} cm is drawn to a circle from a point P which is {c} cm from the centre. Find the radius of the circle.", a, "cm",
             [c - b, a + 1, a + 2, c + b - a if c + b - a != a else a + 5],
             f"Radius = √(OP² − PT²) = √({c}² − {b}²) = √{a * a} = {a} cm.", fig=f.svg(), alt=alt)


@family(M, C, "Circles", "Two tangents from an external point", "medium", n=140)
def m10_two_tangents(r):
    a = r.int(40, 110, 2)
    R = 1.6
    d = R / sin(a / 2)
    O, P = (0.0, 0.0), (d, 0.0)
    A, B = (R * sin(a / 2), R * cos(a / 2)), (R * sin(a / 2), -R * cos(a / 2))
    f = Fig(340, 220).fit([(-R, -R), (d, R)])
    f.circle(O, R)
    for u, v in ((P, A), (P, B), (O, A), (O, B)):
        f.seg(u, v)
    f.dot(O)
    f.text(O, "O", dx=-11, bold=True)
    f.text(P, "P", dx=12, bold=True)
    f.away(A, O, "A", bold=True)
    f.away(B, O, "B", bold=True)
    f.angle(P, A, B, f"{a}°", r=26)
    alt = f"A circle with centre O and two tangents PA and PB drawn from an external point P; the angle APB is marked {a} degrees."
    ask = r.pick(["AOB", "POA", "OAB"])
    v = {"AOB": 180 - a, "POA": 90 - a // 2, "OAB": a // 2}[ask]
    why = {"AOB": f"∠OAP = ∠OBP = 90°, so in quadrilateral OAPB, ∠AOB = 180° − {a}° = {v}°.",
           "POA": f"OP bisects ∠APB, so ∠APO = {a // 2}°. In right triangle OAP, ∠POA = 90° − {a // 2}° = {v}°.",
           "OAB": f"∠AOB = 180° − {a}° = {180 - a}°. Since OA = OB, ∠OAB = (180° − {180 - a}°)/2 = {v}°."}[ask]
    return Q(f"PA and PB are tangents to a circle with centre O from an external point P. If ∠APB = {a}°, find ∠{ask}.", v, "°",
             [x for x in (180 - a, 90 - a // 2, a // 2, a, 90) if x != v], why, fig=f.svg(), alt=alt)


def sector_fig(rr, th, label_r, label_t):
    R = 3.0
    pts = [(R * cos(th * i / 30), R * sin(th * i / 30)) for i in range(31)]
    f = Fig(300, 230).fit([(0, 0), (R, 0)] + pts)
    f.path([(0, 0)] + pts, fill=fig.SOFT)
    f.text((0, 0), "O", dx=-10, dy=10, bold=True)
    f.text((R / 2, 0), label_r, dy=15, color=fig.BLUE, size=13)
    f.angle((0, 0), (R, 0), pts[-1], label_t, r=28)
    return f.svg()


@family(M, C, "Areas Related to Circles", "Sector and arc of a circle", "medium", n=330)
def m10_sector(r):
    rr, th = r.pick([7, 14, 21, 28, 35, 42, 3.5, 10.5]), r.pick([30, 36, 40, 45, 60, 72, 90, 120, 135, 150])
    area, arc = th * 22 * rr * rr / (360 * 7), th * 44 * rr / (360 * 7)
    dp2(area, arc)
    svg = sector_fig(rr, th, f"{nf(rr)} cm", f"{th}°")
    alt = f"A sector of a circle with centre O, radius {nf(rr)} cm and angle {th} degrees at the centre."
    t = r.int(1, 4)
    if t == 1:
        return Q(f"Find the area of a sector of a circle of radius {nf(rr)} cm if the angle of the sector is {th}°. (Use π = 22/7.)", area, "cm²",
                 [arc, 22 * rr * rr / 7, area * 2, area / 2], f"Area of the sector = (θ/360) × πr² = ({th}/360) × (22/7) × {nf(rr)}² = {nf(area)} cm².", fig=svg, alt=alt)
    if t == 2:
        return Q(f"Find the length of an arc of a circle of radius {nf(rr)} cm which subtends an angle of {th}° at the centre. (Use π = 22/7.)", arc, "cm",
                 [area if area != arc else arc * 3, 44 * rr / 7, arc * 2, arc / 2], f"Length of the arc = (θ/360) × 2πr = ({th}/360) × 2 × (22/7) × {nf(rr)} = {nf(arc)} cm.", fig=svg, alt=alt)
    if t == 3:
        mins = th // 6
        need(th % 6 == 0 and mins in (5, 6, 10, 12, 15, 20, 25))
        clock = "a clock" if rr <= 14 else "a wall clock" if rr <= 21 else "a large station clock"
        return Q(f"The minute hand of {clock} is {nf(rr)} cm long. Find the area swept by it in {mins} minutes. (Use π = 22/7.)", area, "cm²",
                 [arc if arc != area else area * 3, area * 2, 22 * rr * rr / 7, area / 2],
                 f"In {mins} minutes the minute hand turns through {mins} × 6° = {th}°. Area swept = ({th}/360) × (22/7) × {nf(rr)}² = {nf(area)} cm².")
    per = arc + 2 * rr
    return Q(f"Find the perimeter of a sector of a circle of radius {nf(rr)} cm and central angle {th}°. (Use π = 22/7.)", per, "cm",
             [arc, per + rr, arc + rr, per * 2], f"Arc length = ({th}/360) × 2 × (22/7) × {nf(rr)} = {nf(arc)} cm. Perimeter = arc + 2r = {nf(arc)} + {nf(2 * rr)} = {nf(per)} cm.",
             fig=svg, alt=alt)


@family(M, C, "Areas Related to Circles", "Circumference and area of a circle", "easy", n=380)
def m10_wheel(r):
    t = r.int(1, 4)
    if t == 1:
        D, N = r.pick([35, 42, 56, 63, 70, 84, 98, 140]), r.pick([100, 200, 250, 400, 500, 1000, 1500])
        dist = 22 * D * N / 700
        return Q(f"The diameter of a wheel is {D} cm. How many complete revolutions does it make in covering a distance of {nf(dist)} m? (Use π = 22/7.)", N, "",
                 [N * 2, N // 2, N + 100, N * 7 // 22 * 10 if N * 7 // 22 * 10 not in (N, 0) else N + 50],
                 f"Circumference = π × {D} = {nf(22 * D / 7)} cm = {nf(22 * D / 700)} m. Number of revolutions = {nf(dist)} ÷ {nf(22 * D / 700)} = {N}.")
    R, rr = r.int(2, 9) * 7, r.int(1, 6) * 7
    if t == 2:
        need(R > rr)
        v = 22 * (R * R - rr * rr) // 7
        return Q(f"Find the area of the ring between two concentric circles of radii {R} cm and {rr} cm. (Use π = 22/7.)", v, "cm²",
                 [22 * (R - rr) ** 2 // 7, 22 * (R * R + rr * rr) // 7, 44 * (R - rr) // 7 * 7, v + 154],
                 f"Area of the ring = π(R² − r²) = (22/7)({R}² − {rr}²) = (22/7) × {R * R - rr * rr} = {v} cm².")
    if t == 3:
        c = 44 * R // 7
        return Q(f"The circumference of a circle is {c} cm. Find its area. (Use π = 22/7.)", 22 * R * R // 7, "cm²",
                 [44 * R * R // 7, 22 * R * R // 14, c * R, 22 * R * R // 7 + 154],
                 f"2πr = {c} gives r = {R} cm. Area = πr² = (22/7) × {R}² = {22 * R * R // 7} cm².")
    k = 30 * R // 7
    return Q(f"The circumference of a circle exceeds its diameter by {k} cm. Find the radius of the circle. (Use π = 22/7.)", R, "cm",
             [2 * R, R + 7, R // 2 if R % 2 == 0 else R + 14, R + 3.5],
             f"2πr − 2r = {k}, so 2r(22/7 − 1) = {k}, i.e. 2r × 15/7 = {k}. Hence r = {R} cm.")


@family(M, C, "Surface Areas and Volumes", "Conversion of solids", "medium", n=520)
def m10_recast(r):
    t = r.int(1, 5)
    if t == 1:
        rr, m = r.int(1, 6), r.int(2, 6)
        return Q(f"A solid metallic sphere of radius {rr * m} cm is melted and recast into small spheres, each of radius {rr} cm. How many small spheres are obtained?",
                 m ** 3, "", [m * m, m, 3 * m, m ** 3 + m], f"Number = volume of the big sphere ÷ volume of a small sphere = ({rr * m}/{rr})³ = {m}³ = {m ** 3}.")
    if t == 2:
        R, rho = r.int(3, 12, 3), r.int(2, 12)
        h = F(4 * R ** 3, 3 * rho * rho)
        need(h.denominator == 1 and 1 <= h <= 200)
        return Q(f"A metallic sphere of radius {R} cm is melted and recast into a cylinder of radius {rho} cm. Find the height of the cylinder.", int(h), "cm",
                 [int(h) * 3, F(R ** 3, rho * rho) if F(R ** 3, rho * rho) != h else h + 2, int(h) + rho, int(h) * 2],
                 f"Volumes are equal: (4/3)π × {R}³ = π × {rho}² × h, so h = (4 × {R ** 3})/(3 × {rho * rho}) = {int(h)} cm.")
    if t == 3:
        R, H, rr, h = r.int(4, 14), r.int(4, 30), r.int(1, 6), r.int(2, 12)
        n = F(3 * R * R * H, rr * rr * h)
        need(n.denominator == 1 and 4 <= n <= 600 and rr < R)
        return Q(f"A solid cylinder of radius {R} cm and height {H} cm is melted and recast into cones, each of radius {rr} cm and height {h} cm. "
                 "How many cones are formed?", int(n), "", [int(n) // 3 if int(n) % 3 == 0 else int(n) + 6, int(n) * 3, int(n) + 3, int(n) * 2],
                 f"Number of cones = (π × {R}² × {H}) ÷ [(1/3)π × {rr}² × {h}] = (3 × {R * R * H})/{rr * rr * h} = {int(n)}.")
    if t == 4:
        s = r.pick([2, 3, 4, 5])
        L, B, H = s * r.int(2, 9), s * r.int(2, 7), s * r.int(1, 6)
        n = L * B * H // s ** 3
        return Q(f"A solid cuboid of lead measuring {L} cm × {B} cm × {H} cm is melted and recast into cubes of edge {s} cm. How many cubes are made?", n, "",
                 [n * s, L * B * H // (s * s), n + s, n // 2 if n % 2 == 0 else n + 9],
                 f"Number of cubes = ({L} × {B} × {H}) ÷ {s}³ = {L * B * H} ÷ {s ** 3} = {n}.")
    rr, h = r.int(3, 12, 3), r.int(4, 20)
    k = rr * rr * (h + 2 * rr) // 3
    need((rr * rr * (h + 2 * rr)) % 3 == 0)
    return Q(f"A toy is in the form of a cone of radius {rr} cm and height {h} cm mounted on a hemisphere of the same radius. Find the volume of the toy.",
             f"{k}π cm³", "", [f"{rr * rr * h // 3}π cm³", f"{rr * rr * (h + rr) // 3 if (rr * rr * (h + rr)) % 3 == 0 else k + 9}π cm³", f"{3 * k}π cm³", f"{k + rr * rr}π cm³"],
             f"Volume = (1/3)πr²h + (2/3)πr³ = (1/3)π × {rr}² × ({h} + 2 × {rr}) = {k}π cm³.")
