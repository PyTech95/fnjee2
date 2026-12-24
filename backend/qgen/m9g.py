"""Mathematics, Class 9 — geometry and mensuration, with figures drawn to scale."""
import math

from . import fig
from .core import Q, ex, family, need, nf, sgn, sig, tm
from .fig import Fig

M, C = "Mathematics", 9
TRI = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37)]
cos, sin = (lambda d: math.cos(math.radians(d))), (lambda d: math.sin(math.radians(d)))


def triple(r, kmax=4, cmax=100):
    a, b, c = r.pick(TRI)
    k = r.int(1, kmax)
    need(c * k <= cmax)
    return (a * k, b * k, c * k) if r.chance() else (b * k, a * k, c * k)


def tri_angles(a1, a2, base=4.0):
    """Corners of a triangle with angle a1 at (0, 0) and a2 at (base, 0)."""
    L = base * sin(a2) / sin(180 - a1 - a2)
    return (0.0, 0.0), (base, 0.0), (L * cos(a1), L * sin(a1))


def tri_sides(a, b, c):
    """B, C, A for BC = a, CA = b, AB = c."""
    x = (a * a + c * c - b * b) / (2 * a)
    return (0.0, 0.0), (float(a), 0.0), (x, math.sqrt(max(c * c - x * x, 0.0)))


def heronian(cmax=41):
    out = []
    for a in range(3, cmax):
        for b in range(a, cmax):
            for c in range(b, min(a + b, cmax)):
                k = (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
                rt = math.isqrt(k)
                if rt * rt == k and rt % 4 == 0 and rt // 4 >= 6 and c < 0.94 * (a + b) and a * 2.2 > c:
                    out.append((a, b, c, rt // 4))
    return out


HERON = heronian()


# ----------------------------------------------------------------------------- lines and angles
@family(M, C, "Lines and Angles", "Linear pair of angles", "easy", n=420)
def m9_linear_pair(r):
    th = r.int(25, 155, 5)
    need(th != 90)
    A, B, O, P = (-4, 0), (4, 0), (0, 0), (3.4 * cos(th), 3.4 * sin(th))

    def draw(l1, l2):
        f = Fig(340, 190).fit([A, B, P, (0, -0.6), (0, 2.2)])
        f.seg(A, B)
        f.seg(O, P)
        f.dot(O)
        for p, n in ((A, "A"), (B, "B"), (O, "O")):
            f.text(p, n, dy=15, bold=True)
        f.away(P, O, "C", bold=True)
        f.angle(O, B, P, l1, r=24)
        f.angle(O, A, P, l2, r=32)
        return f.svg()
    if r.chance(0.4):
        g, x = (th, 180 - th) if r.chance() else (180 - th, th)
        svg = draw(f"{g}°", "x") if g == th else draw("x", f"{g}°")
        return Q(f"In the figure, AOB is a straight line and {'∠BOC' if g == th else '∠AOC'} = {g}°. Find the value of x.", x, "°", [g, abs(90 - g), 360 - g, 180 - g + 10],
                 f"∠AOC and ∠BOC form a linear pair, so x + {g}° = 180° and x = {x}°.", fig=svg,
                 alt=f"A straight line AOB with a ray OC from O. One of the two angles at O is marked {g} degrees and the other is marked x.")
    x, a, c = r.int(8, 30), r.int(2, 5), r.int(1, 4)
    b, d = th - a * x, 180 - th - c * x
    need(abs(b) <= 60 and abs(d) <= 60 and b and d)
    e1, e2 = f"({ex(a, b)})°", f"({ex(c, d)})°"
    return Q(f"In the figure, AOB is a straight line, ∠BOC = {e1} and ∠AOC = {e2}. Find the value of x.", x, "",
             [x + 5, x - 3, F2(180 - b - d, a), x + 10],
             f"The two angles form a linear pair: {e1[:-1]} + {e2[:-1]} = 180, so {tm(a + c, 'x')} = {180 - b - d} and x = {x}.",
             fig=draw(e1, e2), alt="A straight line AOB with a ray OC from O; the two angles at O are marked with expressions in x.")


def F2(p, q):
    return p // q if p % q == 0 else round(p / q, 1)


POS = {"ra": ((1, 0), 1), "la": ((-1, 0), 1), "lb": ((-1, 0), -1), "rb": ((1, 0), -1)}
PAIRS = [("ra", "ra", "corresponding", 1), ("la", "la", "corresponding", 1), ("lb", "lb", "corresponding", 1),
         ("rb", "rb", "corresponding", 1), ("lb", "ra", "alternate interior", 1), ("rb", "la", "alternate interior", 1),
         ("la", "rb", "alternate exterior", 1), ("ra", "lb", "alternate exterior", 1),
         ("lb", "la", "co-interior", 0), ("rb", "ra", "co-interior", 0)]


def trans_fig(t, marks):
    yl = 1.3
    d = yl / math.tan(math.radians(t))
    P, Qp = (d, yl), (-d, -yl)
    u = (cos(t), sin(t))
    f = Fig(340, 220, pad=26).fit([(-4.3, -2.6), (4.3, 2.6)])
    f.seg((-4, yl), (4, yl))
    f.seg((-4, -yl), (4, -yl))
    e = 2.5 / math.tan(math.radians(t))
    f.seg((e, 2.5), (-e, -2.5))
    f.text((4, yl), "l", dx=10, size=14)
    f.text((4, -yl), "m", dx=11, size=14)
    for pt, pos, label in marks:
        X = P if pt == "P" else Qp
        hx, s = POS[pos]
        f.angle(X, (X[0] + hx[0], X[1]), (X[0] + s * u[0], X[1] + s * u[1]), label, r=19)
    return f.svg()


def ang_at(pos, t):
    return t if pos in ("ra", "lb") else 180 - t


@family(M, C, "Lines and Angles", "Parallel lines and a transversal", "easy", n=170)
def m9_transversal_fig(r):
    t = r.pick(list(range(35, 76)) + list(range(105, 146)))
    p1, p2, name, same = r.pick(PAIRS)
    g, x = ang_at(p1, t), ang_at(p2, t)
    flip = r.chance()
    marks = [("Q", p2, f"{x}°"), ("P", p1, "x")] if flip else [("P", p1, f"{g}°"), ("Q", p2, "x")]
    if flip:
        g, x = x, g
    why = f"x and {g}° are {name} angles, so x = {g}°." if same else \
        f"x and {g}° are co-interior angles, so x + {g}° = 180° and x = {x}°."
    return Q(r.pick([f"In the figure, lines l and m are parallel and are cut by a transversal. If the marked angle is {g}°, find the value of x.",
                     f"In the figure, l ∥ m and one of the angles is {g}°. Find the value of x."]), x, "°",
             [180 - x, abs(90 - x), x + 10 if x + 10 != 180 - x else x + 20, 360 - x], why, fig=trans_fig(t, marks),
             alt=f"Two parallel lines l and m cut by a transversal. One angle is marked {g} degrees and another angle is marked x.")


@family(M, C, "Lines and Angles", "Parallel lines and a transversal", "medium", n=450)
def m9_transversal_alg(r):
    x, th, a, c = r.int(10, 40), r.int(40, 140, 5), r.int(2, 6), r.int(1, 5)
    kind = r.pick(["co-interior", "alternate interior", "corresponding"])
    other = 180 - th if kind == "co-interior" else th
    b, d = th - a * x, other - c * x
    need(abs(b) <= 70 and abs(d) <= 70 and b and d and (kind == "co-interior" or a != c))
    e1, e2 = f"({ex(a, b)})°", f"({ex(c, d)})°"
    if kind == "co-interior":
        work = f"Co-interior angles are supplementary: {e1[:-1]} + {e2[:-1]} = 180, so {tm(a + c, 'x')} = {180 - b - d} and x = {x}."
    else:
        work = f"{kind.capitalize()} angles are equal: {ex(a, b)} = {ex(c, d)}, so {tm(a - c, 'x')} = {nf(d - b)} and x = {x}."
    return Q(f"Two parallel lines are cut by a transversal. A pair of {kind} angles measure {e1} and {e2}. Find the value of x.",
             x, "", [x + 5, x - 5 if x > 14 else x + 8, x + 10, 2 * x], work)


@family(M, C, "Lines and Angles", "Angle sum property of a triangle", "easy", n=520)
def m9_tri_angles(r):
    t = r.int(1, 3)
    if t == 1:
        a, b = r.int(30, 100, 5), r.int(25, 95, 5)
        c = 180 - a - b
        need(c >= 20)
        A, B, P = tri_angles(a, b)
        svg = fig.triangle(A, B, P, "ABC", angles={"A": f"{a}°", "B": f"{b}°", "C": "x"})
        return Q(r.pick([f"In the figure, ∠A = {a}° and ∠B = {b}°. Find the value of x.",
                         f"In triangle ABC shown in the figure, ∠A = {a}° and ∠B = {b}°. Find x."]), c, "°",
                 [180 - a, 180 - b, a + b, c + 10], f"The angles of a triangle add up to 180°: x = 180° − {a}° − {b}° = {c}°.", fig=svg,
                 alt=f"Triangle ABC with angle A marked {a} degrees, angle B marked {b} degrees and angle C marked x.")
    if t == 2:
        p, q, s = r.int(1, 9), r.int(1, 9), r.int(1, 9)
        tot = p + q + s
        need(180 % tot == 0 and len({p, q, s}) >= 2)
        k = 180 // tot
        big = r.chance()
        v = max(p, q, s) * k if big else min(p, q, s) * k
        return Q(f"The angles of a triangle are in the ratio {p} : {q} : {s}. Find the {'largest' if big else 'smallest'} angle.", v, "°",
                 [min(p, q, s) * k if big else max(p, q, s) * k, sorted([p, q, s])[1] * k, k, 180 - v],
                 f"Let the angles be {tm(p, 'x')}, {tm(q, 'x')} and {tm(s, 'x')}. Then {tot}x = 180°, so x = {k}°. The {'largest' if big else 'smallest'} angle is {v}°.")
    x = r.int(10, 28)
    a, b = r.int(-10, 30, 5), r.int(-10, 30, 5)
    c = 180 - 6 * x - a - b
    need(abs(c) <= 40 and x + a > 0 and c and (a or b))
    return Q(f"The angles of a triangle are ({ex(1, a)})°, ({ex(2, b)})° and ({ex(3, c)})°. Find the value of x.", x, "",
             [x + 5, x - 5, x + 2, 2 * x], f"({ex(1, a)}) + ({ex(2, b)}) + ({ex(3, c)}) = 180, so 6x {sgn(a + b + c)} = 180 and x = {x}.")


@family(M, C, "Lines and Angles", "Exterior angle of a triangle", "easy", n=380)
def m9_exterior(r):
    a, b = r.int(30, 85, 5), r.int(30, 80, 5)
    e = a + b
    need(e <= 150 and e != 90)
    B, Cc, A = tri_angles(b, 180 - e)
    D = (Cc[0] + 1.5, 0.0)
    ask = r.pick(["ext", "A", "B"])
    lab = {"A": f"{a}°", "B": f"{b}°", "ext": f"{e}°"}
    lab[ask] = "x"
    f = Fig(340, 220).fit([A, B, D, (0, -0.4)])
    f.path([A, B, Cc])
    f.seg(Cc, D)
    for p, n in ((B, "B"), (Cc, "C"), (D, "D")):
        f.text(p, n, dy=15, bold=True)
    f.away(A, fig.centroid([A, B, Cc]), "A", bold=True)
    f.angle(A, B, Cc, lab["A"])
    f.angle(B, A, Cc, lab["B"])
    f.angle(Cc, D, A, lab["ext"], r=20)
    v = {"ext": e, "A": a, "B": b}[ask]
    why = f"x = {a}° + {b}° = {e}°." if ask == "ext" else f"{e}° = x + {b if ask == 'A' else a}°, so x = {v}°."
    nm = {"A": "∠BAC", "B": "∠ABC", "ext": "∠ACD"}
    given = " and ".join(f"{nm[k]} = {lab[k]}" for k in ("A", "B", "ext") if k != ask)
    return Q(f"In the figure, side BC of triangle ABC is produced to D. If {given}, find the value of x.", v, "°",
             [180 - v, 180 - e if ask != "ext" else abs(a - b) + 20, v + 10, e + 10 if ask != "ext" else 180 - e],
             "An exterior angle of a triangle equals the sum of the two interior opposite angles: " + why, fig=f.svg(),
             alt="Triangle ABC with side BC produced to D. Two of the angles A, B and the exterior angle ACD are given and the third is marked x.")


# ----------------------------------------------------------------------------- triangles
@family(M, C, "Triangles", "Angles of an isosceles triangle", "easy", n=110)
def m9_isosceles(r):
    top = r.int(20, 140, 2)
    base = (180 - top) // 2
    B, Cc, A = tri_angles(base, base)
    if r.chance():
        svg = fig.triangle(A, B, Cc, "ABC", angles={"A": f"{top}°", "B": "x"})
        return Q(f"In triangle ABC, AB = AC and ∠A = {top}°. Find ∠B.", base, "°", [180 - top, top, 90 - top // 2 + 10, base + 5],
                 f"Angles opposite equal sides are equal, so ∠B = ∠C = (180° − {top}°)/2 = {base}°.", fig=svg,
                 alt=f"Isosceles triangle ABC with AB equal to AC; angle A is marked {top} degrees and angle B is marked x.")
    svg = fig.triangle(A, B, Cc, "ABC", angles={"B": f"{base}°", "A": "x"})
    return Q(f"In triangle ABC, AB = AC and ∠B = {base}°. Find ∠A.", top, "°", [180 - base, base, 90 - base, top + 10],
             f"∠C = ∠B = {base}° (angles opposite equal sides), so ∠A = 180° − 2 × {base}° = {top}°.", fig=svg,
             alt=f"Isosceles triangle ABC with AB equal to AC; angle B is marked {base} degrees and angle A is marked x.")


@family(M, C, "Triangles", "Triangle inequality", "medium", n=300)
def m9_third_side(r):
    a, b = r.int(3, 20), r.int(3, 20)
    need(a != b and abs(a - b) >= 2)
    lo, hi = abs(a - b), a + b
    v = r.int(lo + 1, hi - 1)
    wrong = r.mix([hi, lo, hi + r.int(1, 6), max(1, lo - 1), hi + 8])
    return Q(f"Two sides of a triangle are {a} cm and {b} cm long. Which of the following can be the length of its third side?", v, "cm",
             wrong, f"The third side must be greater than {max(a, b)} − {min(a, b)} = {lo} cm and less than {a} + {b} = {hi} cm. "
             f"Only {v} cm lies between these.", noint=True, only={"mcq_single"})


# ----------------------------------------------------------------------------- quadrilaterals
@family(M, C, "Quadrilaterals", "Angle sum property of a quadrilateral", "easy", n=260)
def m9_quad_ratio(r):
    ps = [r.int(1, 9) for _ in range(4)]
    tot = sum(ps)
    need(360 % tot == 0 and len(set(ps)) >= 3 and max(ps) * 360 // tot < 180)
    k = 360 // tot
    big = r.chance()
    v = (max(ps) if big else min(ps)) * k
    return Q(f"The angles of a quadrilateral are in the ratio {' : '.join(map(str, ps))}. Find the {'largest' if big else 'smallest'} angle.", v, "°",
             [(min(ps) if big else max(ps)) * k, sorted(ps)[1] * k, sorted(ps)[2] * k, k],
             f"Let the angles be {', '.join(tm(p, 'x') for p in ps)}. Their sum is 360°, so {tot}x = 360° and x = {k}°. "
             f"The {'largest' if big else 'smallest'} angle is {v}°.")


def pgram(th, labels, b=4.2, s=2.6):
    A, B, D = (0.0, 0.0), (b, 0.0), (s * cos(th), s * sin(th))
    Cc = (B[0] + D[0], D[1])
    f = Fig(340, 200).fit([A, B, Cc, D])
    f.path([A, B, Cc, D])
    g = fig.centroid([A, B, Cc, D])
    pts = {"A": A, "B": B, "C": Cc, "D": D}
    for n, p in pts.items():
        f.away(p, g, n, bold=True)
    order = "ABCD"
    for n, lab in labels.items():
        i = order.index(n)
        f.angle(pts[n], pts[order[i - 1]], pts[order[(i + 1) % 4]], lab)
    return f.svg()


@family(M, C, "Quadrilaterals", "Angles of a parallelogram", "easy", n=420)
def m9_pgram_angles(r):
    th = r.int(50, 130, 5)
    need(th != 90)
    if r.chance(0.45):
        find = r.pick(["B", "C", "D"])
        v = th if find == "C" else 180 - th
        why = "Opposite angles of a parallelogram are equal" if find == "C" else "Adjacent angles of a parallelogram are supplementary"
        return Q(f"In parallelogram ABCD, ∠A = {th}°. Find ∠{find}.", v, "°", [180 - v, abs(90 - th), v + 10, 360 - th],
                 f"{why}, so ∠{find} = {v}°.", fig=pgram(th, {"A": f"{th}°", find: "x"}),
                 alt=f"Parallelogram ABCD with angle A marked {th} degrees and angle {find} marked x.")
    x, a, c = r.int(8, 30), r.int(2, 5), r.int(1, 4)
    b, d = th - a * x, 180 - th - c * x
    need(abs(b) <= 60 and abs(d) <= 60 and b and d)
    e1, e2 = f"({ex(a, b)})°", f"({ex(c, d)})°"
    if r.chance():
        return Q(f"Two adjacent angles of a parallelogram are {e1} and {e2}. Find the value of x.", x, "", [x + 5, x - 2, x + 10, 2 * x],
                 f"Adjacent angles of a parallelogram are supplementary: {e1[:-1]} + {e2[:-1]} = 180, so {tm(a + c, 'x')} = {180 - b - d} and x = {x}.")
    big = max(th, 180 - th)
    return Q(f"Two adjacent angles of a parallelogram are {e1} and {e2}. Find the larger of these two angles.", big, "°",
             [180 - big, x, big + 10, 90],
             f"{e1[:-1]} + {e2[:-1]} = 180 gives x = {x}. The angles are {th}° and {180 - th}°, so the larger angle is {big}°.")


@family(M, C, "Quadrilaterals", "Diagonals of a rhombus", "medium", n=110)
def m9_rhombus(r):
    a, b, c = triple(r, 5, 60)
    d1, d2 = 2 * a, 2 * b
    A, Cc, B, D = (-a, 0), (a, 0), (0, -b), (0, b)
    f = Fig(320, 220).fit([A, B, Cc, D])
    f.path([A, B, Cc, D])
    f.seg(A, Cc, dash=True, color=fig.GREY)
    f.seg(B, D, dash=True, color=fig.GREY)
    f.right((0, 0), Cc, D, 9)
    for p, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")):
        f.away(p, (0, 0), n, bold=True)
    f.text((0, 0), "O", dx=-10, dy=12, size=12)
    alt = "Rhombus ABCD with its diagonals AC and BD crossing at right angles at O."
    if r.chance():
        return Q(f"The diagonals of a rhombus are {d1} cm and {d2} cm long. Find the length of each side of the rhombus.", c, "cm",
                 [a + b, d1 + d2 - c * 2 if d1 + d2 - 2 * c > 0 else c + 2, 2 * c, c + 1],
                 f"The diagonals of a rhombus bisect each other at right angles, so each side = √({a}² + {b}²) = √{c * c} = {c} cm.",
                 fig=f.svg(), alt=alt)
    return Q(f"Each side of a rhombus is {c} cm and one of its diagonals is {d1} cm long. Find the length of the other diagonal.", d2, "cm",
             [b, 2 * (c - a), d2 + 2, c + a],
             f"Half of the given diagonal is {a} cm. Half of the other diagonal = √({c}² − {a}²) = √{b * b} = {b} cm, so the diagonal is {d2} cm.",
             fig=f.svg(), alt=alt)


@family(M, C, "Quadrilaterals", "Mid-point theorem", "easy", n=230)
def m9_midpoint(r):
    a, b, c = r.int(6, 30, 2), r.int(6, 30, 2), r.int(6, 30, 2)
    need(a < b + c and b < a + c and c < a + b and max(a, b, c) < 0.85 * (a + b + c - max(a, b, c)))
    B, Cc, A = tri_sides(a, b, c)
    D, E = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), ((A[0] + Cc[0]) / 2, (A[1] + Cc[1]) / 2)
    g = fig.centroid([A, B, Cc])

    def extra(f, pts):
        f.seg(D, E, color=fig.BLUE)
        f.away(D, g, "D", bold=True)
        f.away(E, g, "E", bold=True)
    svg = fig.triangle(A, B, Cc, "ABC", extra=extra)
    alt = "Triangle ABC in which D is the mid-point of AB and E is the mid-point of AC, with D and E joined."
    if r.chance(0.6):
        return Q(f"In triangle ABC, D and E are the mid-points of AB and AC. If BC = {a} cm, find DE.", a // 2, "cm",
                 [a, a * 2, a // 2 + 2, a // 2 - 1 if a > 6 else 5],
                 f"By the mid-point theorem, DE is parallel to BC and DE = BC/2 = {a // 2} cm.", fig=svg, alt=alt)
    p = (a + b + c) // 2
    return Q(f"The sides of a triangle are {a} cm, {b} cm and {c} cm. Find the perimeter of the triangle formed by joining the mid-points of its sides.",
             p, "cm", [a + b + c, p // 2 if p % 2 == 0 else p + 3, p + 2, (a + b + c) * 2],
             f"Each side of the new triangle is half of a side of the given triangle, so its perimeter = ({a} + {b} + {c})/2 = {p} cm.")


@family(M, C, "Quadrilaterals", "Diagonal of a rectangle", "easy", n=70)
def m9_rect_diag(r):
    a, b, c = triple(r, 5, 75)
    need(a > b)
    A, B, Cc, D = (0, 0), (a, 0), (a, b), (0, b)
    f = Fig(330, 210).fit([A, B, Cc, D])
    f.path([A, B, Cc, D])
    f.seg(A, Cc, color=fig.BLUE)
    g = (a / 2, b / 2)
    for p, n in ((A, "A"), (B, "B"), (Cc, "C"), (D, "D")):
        f.away(p, g, n, bold=True)
    f.side(A, B, f"{a} cm", g)
    if r.chance():
        f.side(B, Cc, f"{b} cm", g)
        return Q(f"The length and breadth of a rectangle are {a} cm and {b} cm. Find the length of its diagonal.", c, "cm",
                 [a + b, c + 1, c - 1, 2 * (a + b)], f"Diagonal = √({a}² + {b}²) = √{c * c} = {c} cm.", fig=f.svg(),
                 alt=f"Rectangle ABCD with AB {a} cm, BC {b} cm and the diagonal AC drawn.")
    f.side(A, Cc, f"{c} cm", (a, 0), d=13)
    return Q(f"One side of a rectangle is {a} cm and its diagonal is {c} cm. Find the other side.", b, "cm",
             [c - a, b + 1, b + 2, c + a], f"Other side = √({c}² − {a}²) = √{b * b} = {b} cm.", fig=f.svg(),
             alt=f"Rectangle ABCD with AB {a} cm and the diagonal AC {c} cm.")


# ----------------------------------------------------------------------------- circles
@family(M, C, "Circles", "Perpendicular from the centre to a chord", "medium", n=150)
def m9_chord(r):
    a, b, c = triple(r, 5, 65)
    A, B, Mm, O = (-a, -b), (a, -b), (0, -b), (0, 0)
    f = Fig(300, 250).fit([(-c, -c), (c, c)])
    f.circle(O, c)
    f.seg(A, B)
    f.seg(O, Mm, dash=True, color=fig.GREY)
    f.seg(O, B, color=fig.BLUE)
    f.right(Mm, O, B, 8)
    f.dot(O)
    f.text(O, "O", dy=-12, bold=True)
    f.away(A, O, "A", bold=True)
    f.away(B, O, "B", bold=True)
    f.text(Mm, "M", dy=17, size=13, bold=True)
    alt = "A circle with centre O and a chord AB; OM is drawn perpendicular to AB and the radius OB is joined."
    ask = r.pick(["chord", "dist", "radius"])
    if ask == "chord":
        return Q(r.pick([f"In a circle of radius {c} cm, a chord is at a distance of {b} cm from the centre. Find the length of the chord.",
                         f"A chord of a circle of radius {c} cm is {b} cm away from the centre. How long is the chord?"]), 2 * a, "cm",
                 [a, 2 * (c - b), c + b, 2 * a + 2],
                 f"The perpendicular from the centre bisects the chord. Half the chord = √({c}² − {b}²) = √{a * a} = {a} cm, so the chord is {2 * a} cm long.",
                 fig=f.svg(), alt=alt)
    if ask == "dist":
        return Q(f"A chord of length {2 * a} cm is drawn in a circle of radius {c} cm. Find the distance of the chord from the centre.", b, "cm",
                 [c - a, b + 1, c - 2 * a if c > 2 * a else b + 3, 2 * b],
                 f"Half the chord = {a} cm. Distance from the centre = √({c}² − {a}²) = √{b * b} = {b} cm.", fig=f.svg(), alt=alt)
    return Q(f"A chord of length {2 * a} cm is at a distance of {b} cm from the centre of a circle. Find the radius of the circle.", c, "cm",
             [a + b, c + 1, 2 * a + b, c - 1],
             f"Half the chord = {a} cm. Radius = √({a}² + {b}²) = √{c * c} = {c} cm.", fig=f.svg(), alt=alt)


@family(M, C, "Circles", "Angle subtended by an arc at the centre", "easy", n=110)
def m9_angle_centre(r):
    th = r.int(22, 78, 1)
    O, R = (0, 0), 3.0
    A, B, P = fig.on_circle(O, R, 270 - th), fig.on_circle(O, R, 270 + th), fig.on_circle(O, R, r.pick([75, 90, 105]))
    ask_c = r.chance()
    f = Fig(300, 250).fit([(-R, -R), (R, R)])
    f.circle(O, R)
    for u, v in ((O, A), (O, B), (P, A), (P, B)):
        f.seg(u, v)
    f.dot(O)
    f.text(O, "O", dy=-12, bold=True)
    for p, n in ((A, "A"), (B, "B"), (P, "C")):
        f.away(p, O, n, bold=True)
    f.angle(O, A, B, "x" if ask_c else f"{2 * th}°", r=18)
    f.angle(P, A, B, f"{th}°" if ask_c else "x", r=24)
    alt = "A circle with centre O; points A, B and C lie on the circle, with OA, OB, CA and CB joined."
    if ask_c:
        return Q(f"In the figure, O is the centre of the circle and ∠ACB = {th}°. Find the value of x.", 2 * th, "°", [th, 180 - th, 180 - 2 * th if th != 60 else 90, th + 90],
                 f"The angle subtended by an arc at the centre is double the angle it subtends at the remaining part of the circle: x = 2 × {th}° = {2 * th}°.",
                 fig=f.svg(), alt=alt)
    return Q(f"In the figure, O is the centre of the circle and ∠AOB = {2 * th}°. Find the value of x.", th, "°", [2 * th, 180 - 2 * th if th != 60 else 100, 90 - th if th != 45 else 50, 4 * th],
             f"The angle at the circumference is half the angle at the centre on the same arc: x = {2 * th}°/2 = {th}°.", fig=f.svg(), alt=alt)


@family(M, C, "Circles", "Cyclic quadrilaterals", "easy", n=330)
def m9_cyclic(r):
    a = r.int(55, 125, 1)
    need(a != 90)
    O, R = (0, 0), 3.0
    pts = {"A": fig.on_circle(O, R, 270), "B": fig.on_circle(O, R, 90 - a), "C": fig.on_circle(O, R, 100), "D": fig.on_circle(O, R, 90 + a)}

    def draw(la, lc):
        f = Fig(300, 250).fit([(-R, -R), (R, R)])
        f.circle(O, R)
        f.path([pts[k] for k in "ABCD"], fill="none")
        for n, p in pts.items():
            f.away(p, O, n, bold=True)
        f.angle(pts["A"], pts["B"], pts["D"], la, r=20)
        f.angle(pts["C"], pts["B"], pts["D"], lc, r=20)
        return f.svg()
    alt = "A quadrilateral ABCD drawn inside a circle with all four corners on the circle."
    if r.chance(0.45):
        return Q(f"ABCD is a cyclic quadrilateral in which ∠A = {a}°. Find ∠C.", 180 - a, "°", [a, 360 - 2 * a if 0 < 360 - 2 * a < 180 and 360 - 2 * a != 180 - a else a + 20, abs(90 - a) + 5, 180 - a + 10],
                 f"Opposite angles of a cyclic quadrilateral are supplementary, so ∠C = 180° − {a}° = {180 - a}°.", fig=draw(f"{a}°", "x"), alt=alt)
    x, p, q = r.int(8, 30), r.int(2, 5), r.int(1, 4)
    b, d = a - p * x, 180 - a - q * x
    need(abs(b) <= 60 and abs(d) <= 60 and b and d)
    e1, e2 = f"({ex(p, b)})°", f"({ex(q, d)})°"
    return Q(f"In a cyclic quadrilateral ABCD, ∠A = {e1} and ∠C = {e2}. Find the value of x.", x, "", [x + 5, x - 3, x + 10, 2 * x],
             f"Opposite angles of a cyclic quadrilateral are supplementary: {e1[:-1]} + {e2[:-1]} = 180, so {tm(p + q, 'x')} = {180 - b - d} and x = {x}.",
             fig=draw(e1, e2), alt=alt)


@family(M, C, "Circles", "Angle in a semicircle", "easy", n=150)
def m9_semicircle(r):
    O, R = (0, 0), 3.0
    A, B = (-R, 0), (R, 0)
    if r.chance():
        a = r.int(20, 70, 1)
        need(a != 45)
        P = fig.on_circle(O, R, 2 * a)
        la, lb, v, sides = f"{a}°", "x", 90 - a, None
        q = f"AB is a diameter of a circle and C is a point on the circle. If ∠CAB = {a}°, find ∠CBA."
        sol = f"The angle in a semicircle is a right angle, so ∠ACB = 90°. Hence ∠CBA = 180° − 90° − {a}° = {v}°."
        wrong, unit = [a, 180 - a, 90, 2 * a if 2 * a != v else a + 10], "°"
    else:
        p, qq, c = triple(r, 4, 60)
        P = fig.on_circle(O, R, 2 * math.degrees(math.atan2(qq, p)))
        la = lb = None
        v, unit = c, "cm"
        q = f"AB is a diameter of a circle and C is a point on the circle such that AC = {p} cm and BC = {qq} cm. Find the diameter of the circle."
        sol = f"The angle in a semicircle is a right angle, so ∠ACB = 90° and AB = √({p}² + {qq}²) = √{c * c} = {c} cm."
        wrong = [p + qq, c / 2, c + 2, 2 * c]
    f = Fig(300, 250).fit([(-R, -R), (R, R)])
    f.circle(O, R)
    f.path([A, B, P], fill=fig.SOFT)
    f.right(P, A, B, 8)
    f.dot(O)
    f.text(O, "O", dy=13, size=12)
    f.text(A, "A", dx=-12, bold=True)
    f.text(B, "B", dx=12, bold=True)
    f.away(P, O, "C", bold=True)
    if la:
        f.angle(A, B, P, la, r=26)
        f.angle(B, A, P, lb, r=22)
    return Q(q, v, unit, wrong, sol, fig=f.svg(), alt="A circle with diameter AB and a point C on the circle joined to A and B.")


# ----------------------------------------------------------------------------- Heron's formula
@family(M, C, "Heron's Formula", "Area of a triangle", "medium", n=420)
def m9_heron(r):
    a, b, c, area = r.pick(HERON)
    k = r.pick([1, 1, 1, 2, 3])
    a, b, c, area = a * k, b * k, c * k, area * k * k
    s = (a + b + c) / 2
    B, Cc, A = tri_sides(c, b, a)
    unit = r.pick(["cm", "m"])
    svg = fig.triangle(A, B, Cc, "ABC", sides={"BC": f"{c} {unit}", "CA": f"{b} {unit}", "AB": f"{a} {unit}"})
    alt = f"Triangle ABC with sides {a} {unit}, {b} {unit} and {c} {unit}."
    work = f"s = ({a} + {b} + {c})/2 = {nf(s)} {unit}. Area = √[s(s − a)(s − b)(s − c)] = √({nf(s)} × {nf(s - a)} × {nf(s - b)} × {nf(s - c)}) = {area} {unit}²."
    t = r.int(1, 3)
    if t == 1:
        return Q(r.pick([f"Find the area of a triangle whose sides are {a} {unit}, {b} {unit} and {c} {unit}.",
                         f"The sides of a triangular plot are {a} {unit}, {b} {unit} and {c} {unit}. Find its area."]), area, f"{unit}²",
                 [area * 2, a * b // 2 if a * b // 2 != area else area + 6, int(s) * 2, area + k * 6], work, fig=svg, alt=alt)
    if t == 2:
        need((2 * area) % c == 0)
        hgt = 2 * area // c
        return Q(f"The sides of a triangle are {a} {unit}, {b} {unit} and {c} {unit}. Find the length of the altitude drawn to its longest side.", hgt, unit,
                 [hgt * 2, area // c if area // c != hgt else hgt + 3, hgt + 2, a if a != hgt else a + 1],
                 work + f" Altitude to the side of {c} {unit} = 2 × {area}/{c} = {hgt} {unit}.", fig=svg, alt=alt)
    rate = r.pick([5, 8, 10, 12, 15, 20, 25])
    need(unit == "m")
    return Q(f"A triangular park has sides {a} m, {b} m and {c} m. Find the cost of planting grass in it at ₹{rate} per m².", area * rate, "₹",
             [area * rate * 2, (a + b + c) * rate, area * rate + 100, area * (rate + 5)],
             work + f" Cost = {area} × ₹{rate} = ₹{area * rate}.", fig=svg, alt=alt)


@family(M, C, "Heron's Formula", "Area of an equilateral triangle", "easy", n=45)
def m9_heron_eq(r):
    a = r.int(2, 48, 2)
    k = a * a // 4
    unit = r.pick(["cm", "m"])
    return Q(f"Find the area of an equilateral triangle of side {a} {unit}.", f"{k}√3 {unit}²", "",
             [f"{k * 2}√3 {unit}²", f"{a * a}√3 {unit}²", f"{k} {unit}²", f"{k * 4 // 2 if k % 2 else k // 2}√3 {unit}²"],
             f"s = {3 * a // 2} {unit}, so area = √[s(s − a)³] = (√3/4) × {a}² = {k}√3 {unit}².")


# ----------------------------------------------------------------------------- surface areas and volumes
@family(M, C, "Surface Areas and Volumes", "Right circular cone", "medium", n=330)
def m9_cone(r):
    rr, h, l = triple(r, 4, 60)
    ask = r.pick(["slant", "csa", "vol", "tsa"])
    obj, u, ok = r.pick([("cone", "cm", True), ("cone", "cm", True), ("conical tent", "m", l <= 30 and rr >= 3), ("conical heap of wheat", "m", h <= rr and l <= 20),
                         ("conical heap of sand", "m", h <= rr and l <= 20), ("conical cap", "cm", rr <= 14 and l <= 30 and h > rr),
                         ("conical funnel", "cm", rr <= 15 and l <= 30), ("conical vessel", "cm", l <= 50)])
    need(ok)
    svg = fig.solid("cone", rr, h, {"r": f"{rr} {u}", "h": f"{h} {u}"} if ask in ("slant", "vol") else {"r": f"{rr} {u}", "l": f"{l} {u}"})
    alt = "A right circular cone with its base radius and one more measurement marked."
    if ask == "slant":
        return Q(f"The base radius of a {obj} is {rr} {u} and its height is {h} {u}. Find its slant height.", l, u,
                 [rr + h, l + 1, l - 1, abs(h - rr) + l],
                 f"l = √(r² + h²) = √({rr}² + {h}²) = √{l * l} = {l} {u}.", fig=svg, alt=alt)
    if ask == "csa":
        k = rr * l
        what = "area of canvas needed to make" if obj == "conical tent" and r.chance() else "curved surface area of"
        if k % 7 == 0:
            return Q(f"Find the {what} a {obj} of base radius {rr} {u} and slant height {l} {u}. (Use π = 22/7.)", 22 * k // 7, f"{u}²",
                     [22 * rr * h // 7 if (rr * h) % 7 == 0 else 22 * k // 7 + 44, 44 * k // 7, 22 * rr * (l + rr) // 7 if rr % 7 == 0 else 22 * k // 7 + 110],
                     f"Curved surface area = πrl = (22/7) × {rr} × {l} = {22 * k // 7} {u}².", fig=svg, alt=alt)
        return Q(f"Find the {what} a {obj} of base radius {rr} {u} and slant height {l} {u}.", f"{k}π {u}²", "",
                 [f"{2 * k}π {u}²", f"{rr * h}π {u}²", f"{rr * (l + rr)}π {u}²", f"{k * rr}π {u}²"],
                 f"Curved surface area = πrl = π × {rr} × {l} = {k}π {u}².", fig=svg, alt=alt)
    if ask == "tsa":
        k = rr * (l + rr)
        return Q(f"Find the total surface area of a cone of base radius {rr} cm and slant height {l} cm.", f"{k}π cm²", "",
                 [f"{rr * l}π cm²", f"{2 * k}π cm²", f"{rr * (l + h)}π cm²", f"{k + rr}π cm²"],
                 f"Total surface area = πr(l + r) = π × {rr} × ({l} + {rr}) = {k}π cm².",
                 fig=fig.solid("cone", rr, h, {"r": f"{rr} cm", "l": f"{l} cm"}), alt=alt)
    need((rr * rr * h) % 3 == 0)
    k = rr * rr * h // 3
    return Q(f"Find the volume of a {obj} of base radius {rr} {u} and height {h} {u}.", f"{k}π {u}³", "",
             [f"{3 * k}π {u}³", f"{rr * h * l // 3 if (rr * h * l) % 3 == 0 else k + 12}π {u}³", f"{2 * k}π {u}³", f"{rr * rr * h // 2 if (rr * rr * h) % 2 == 0 else k + 5}π {u}³"],
             f"Volume = (1/3)πr²h = (1/3) × π × {rr}² × {h} = {k}π {u}³.", fig=svg, alt=alt)


@family(M, C, "Surface Areas and Volumes", "Sphere and hemisphere", "medium", n=170)
def m9_sphere(r):
    t = r.int(1, 5)
    if t <= 2:
        rr = r.pick([7, 14, 21, 3.5, 10.5, 28, 35])
        if t == 1:
            v = 88 * rr * rr / 7
            return Q(f"Find the surface area of a sphere of radius {nf(rr)} cm. (Use π = 22/7.)", v, "cm²", [v / 2, v / 4, 3 * v / 4, v * 2],
                     f"Surface area = 4πr² = 4 × (22/7) × {nf(rr)}² = {nf(v)} cm².")
        v = 66 * rr * rr / 7
        return Q(f"Find the total surface area of a solid hemisphere of radius {nf(rr)} cm. (Use π = 22/7.)", v, "cm²",
                 [44 * rr * rr / 7, 88 * rr * rr / 7, 22 * rr * rr / 7, v * 2],
                 f"Total surface area of a hemisphere = 3πr² = 3 × (22/7) × {nf(rr)}² = {nf(v)} cm².")
    rr = r.int(3, 30, 3)
    if t == 3:
        k = 4 * rr ** 3 // 3
        return Q(f"Find the volume of a sphere of radius {rr} cm.", f"{k}π cm³", "",
                 [f"{k // 2}π cm³", f"{4 * rr * rr}π cm³", f"{3 * k // 4}π cm³", f"{2 * k}π cm³"],
                 f"Volume = (4/3)πr³ = (4/3) × π × {rr}³ = {k}π cm³.")
    if t == 4:
        k = 2 * rr ** 3 // 3
        return Q(f"Find the volume of a hemisphere of radius {rr} cm.", f"{k}π cm³", "",
                 [f"{2 * k}π cm³", f"{3 * rr * rr}π cm³", f"{k // 2}π cm³", f"{3 * k // 2}π cm³"],
                 f"Volume of a hemisphere = (2/3)πr³ = (2/3) × π × {rr}³ = {k}π cm³.")
    n = r.pick([2, 3, 4])
    return Q(f"The radius of a sphere is increased to {n} times its original value. How many times does its volume become?", n ** 3, "times",
             [n, n * n, 3 * n, n ** 3 + n], f"Volume is proportional to r³, so it becomes {n}³ = {n ** 3} times.", only={"mcq_single"})


@family(M, C, "Surface Areas and Volumes", "Right circular cylinder", "easy", n=520)
def m9_cylinder(r):
    obj, u, radii, lo, hi, step, hw = r.pick([
        ("cylinder", "cm", [3.5, 7, 10.5, 14, 21, 28], 4, 40, 1, "height"), ("cylinder", "cm", [3.5, 7, 10.5, 14, 21, 28], 4, 40, 1, "height"),
        ("cylindrical tin", "cm", [3.5, 7, 10.5, 14], 5, 30, 1, "height"), ("cylindrical jar", "cm", [3.5, 7, 10.5], 8, 30, 1, "height"),
        ("cylindrical water tank", "m", [0.7, 1.4, 2.1, 2.8, 3.5], 1, 8, 1, "height"), ("cylindrical pillar", "m", [0.35, 0.7], 3, 12, 1, "height"),
        ("cylindrical pipe", "cm", [3.5, 7, 10.5, 14], 20, 120, 10, "length"), ("cylindrical roller", "cm", [35, 42, 49], 80, 150, 10, "length")])
    rr, h = r.pick(radii), r.int(lo, hi, step)
    ask = r.pick(["csa", "tsa", "vol", "h"])
    need(not (ask == "tsa" and obj in ("cylindrical pipe", "cylindrical roller")))
    svg = fig.solid("cylinder", rr, h if hw == "height" else rr * 3, {"r": f"{nf(rr)} {u}", "h": f"{h} {u}"})
    alt = f"A right circular cylinder with its radius and {hw} marked."
    csa, vol = sig(44 * rr * h / 7, 9), sig(22 * rr * rr * h / 7, 9)
    dims = f"of radius {nf(rr)} {u} and {hw} {h} {u}"
    if ask == "csa":
        return Q(f"Find the curved surface area of a {obj} {dims}. (Use π = 22/7.)", csa, f"{u}²",
                 [csa / 2, vol if vol != csa else csa * 3, 44 * rr * (rr + h) / 7, csa * 2],
                 f"Curved surface area = 2πrh = 2 × (22/7) × {nf(rr)} × {h} = {nf(csa)} {u}².", fig=svg, alt=alt)
    if ask == "tsa":
        tsa = sig(44 * rr * (rr + h) / 7, 9)
        return Q(f"Find the total surface area of a closed {obj} {dims}. (Use π = 22/7.)", tsa, f"{u}²",
                 [csa, csa + 22 * rr * rr / 7, tsa * 2, tsa / 2],
                 f"Total surface area = 2πr(r + h) = 2 × (22/7) × {nf(rr)} × ({nf(rr)} + {h}) = {nf(tsa)} {u}².", fig=svg, alt=alt)
    if ask == "vol":
        return Q(f"Find the volume of a {obj} {dims}. (Use π = 22/7.)", vol, f"{u}³",
                 [csa if csa != vol else vol * 3, vol * 2, vol / 2, 22 * rr * h * h / 7 if h != rr else vol * 4],
                 f"Volume = πr²h = (22/7) × {nf(rr)}² × {h} = {nf(vol)} {u}³.", fig=svg, alt=alt)
    return Q(f"The volume of a {obj} of radius {nf(rr)} {u} is {nf(vol)} {u}³. Find its {hw}. (Use π = 22/7.)", h, u,
             [h * 2, h + 2, h - 1 if h > 5 else h + 5, h + 7],
             f"πr²h = {nf(vol)}, so h = {nf(vol)} ÷ [(22/7) × {nf(rr)}²] = {nf(vol)} ÷ {nf(sig(22 * rr * rr / 7, 9))} = {h} {u}.")


@family(M, C, "Surface Areas and Volumes", "Cuboid and cube", "easy", n=650)
def m9_cuboid(r):
    t = r.int(1, 6)
    l, b, h = r.int(6, 30), r.int(4, 20), r.int(2, 12)
    need(l > b > h)
    unit = r.pick(["cm", "m"])
    if t == 1:
        v = 2 * (l * b + b * h + h * l)
        return Q(f"Find the total surface area of a cuboid of length {l} {unit}, breadth {b} {unit} and height {h} {unit}.", v, f"{unit}²",
                 [v // 2, l * b * h if l * b * h != v else v + 20, 2 * h * (l + b), v + 2 * l * b],
                 f"Total surface area = 2(lb + bh + hl) = 2({l * b} + {b * h} + {h * l}) = {v} {unit}².")
    if t == 2:
        v = 2 * h * (l + b)
        place = "room" if l <= 12 else "hall"
        need(3 <= h <= (5 if place == "room" else 10) and b <= (9 if place == "room" else 20))
        return Q(f"A {place} is {l} m long, {b} m wide and {h} m high. Find the area of its four walls.", v, "m²",
                 [v // 2, 2 * (l * b + b * h + h * l), l * b * h if l * b * h != v else v + 10, v + l * b],
                 f"Area of the four walls = 2h(l + b) = 2 × {h} × ({l} + {b}) = {v} m².")
    if t == 3:
        v = l * b * h
        text = r.pick([f"Find the volume of a cuboid of dimensions {l} {unit} × {b} {unit} × {h} {unit}.",
                       f"A box is {l} cm long, {b} cm wide and {h} cm high. Find its volume." if unit == "cm" else
                       f"A water tank is {l} m long, {b} m wide and {h} m deep. Find the volume of water it can hold."])
        need(unit == "cm" or "tank" not in text or (l <= 12 and h <= 5))
        return Q(text, v, f"{unit}³",
                 [2 * (l * b + b * h + h * l) if 2 * (l * b + b * h + h * l) != v else v + 8, v // 2, l * b + h, v + l * b],
                 f"Volume = l × b × h = {l} × {b} × {h} = {v} {unit}³.")
    a = r.int(2, 25)
    if t == 4:
        return Q(f"Find the total surface area of a cube of edge {a} {unit}.", 6 * a * a, f"{unit}²",
                 [4 * a * a, a ** 3 if a != 6 else 200, 6 * a, 12 * a * a], f"Total surface area of a cube = 6a² = 6 × {a}² = {6 * a * a} {unit}².")
    if t == 5:
        return Q(f"The total surface area of a cube is {6 * a * a} {unit}². Find the length of its edge.", a, unit,
                 [a + 1, 2 * a, a - 1 if a > 2 else 5, a * a if a > 2 else 8], f"6a² = {6 * a * a}, so a² = {a * a} and a = {a} {unit}.")
    s = r.pick([2, 3, 4, 5])
    L, B, H = s * r.int(2, 8), s * r.int(2, 6), s * r.int(1, 5)
    n = (L // s) * (B // s) * (H // s)
    return Q(f"How many cubes of edge {s} cm can be cut from a cuboid measuring {L} cm × {B} cm × {H} cm?", n, "",
             [L * B * H // s, n * s, n + s, L * B * H // (s * s)],
             f"Number of cubes = volume of the cuboid ÷ volume of one cube = ({L} × {B} × {H}) ÷ {s}³ = {L * B * H} ÷ {s ** 3} = {n}.")
