"""Mathematics, Class 12 — functions, inverse trigonometry, matrices, calculus, vectors, 3-D geometry, linear programming, probability."""
import math

from . import fig
from .core import Fraction as F
from .core import Q, family, fr, need, nf, pi, poly, sgn, sup, tm
from .m11 import DICE
from .m11g import QUADS, P
from .m9g import triple

M, C = "Mathematics", 12


def vec(v) -> str:
    """(2, −3, 1) → 2î − 3ĵ + k̂."""
    out = []
    for c, u in zip(v, ("î", "ĵ", "k̂")):
        if c:
            out.append(tm(c, u, first=not out))
    return " ".join(out) or "0"


def rows(m) -> str:
    return " and ".join("(" + ", ".join(nf(x) for x in row) + ")" for row in m) if len(m) == 2 else ", ".join("(" + ", ".join(nf(x) for x in row) + ")" for row in m[:-1]) + " and (" + ", ".join(nf(x) for x in m[-1]) + ")"


def det(m):
    if len(m) == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(3))


def onto(m, n):
    return sum((-1) ** k * math.comb(n, k) * (n - k) ** m for k in range(n + 1))


# ----------------------------------------------------------------------------- relations, functions, inverse trigonometry
@family(M, C, "Relations and Functions", "Counting relations and functions; inverse and composite functions", "medium", n=700)
def m12_relations(r):
    t = r.int(1, 6)
    n = r.int(2, 6)
    if t == 1:
        kind, e, why = r.pick([("reflexive relations", n * n - n, "The n diagonal pairs must be present and each of the other n² − n pairs may or may not be"),
                               ("symmetric relations", n * (n + 1) // 2, "Each of the n diagonal pairs and each of the n(n − 1)/2 pairs of mirror-image pairs may or may not be chosen"),
                               ("relations", n * n, "Every subset of A × A, which has n² elements, is a relation")])
        return Q(f"A set A has {n} elements. How many {kind} can be defined on A?", f"2{sup(e)}", "", [f"2{sup(e + n)}", f"2{sup(n)}", f"{n}{sup(n)}", f"2{sup(max(e - n, 1))}", f"{n * n}"],
                 f"{why}. The number is 2{sup(e)}.")
    if t == 2:
        m_, n_ = r.pick([(3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (3, 3), (5, 4), (4, 4), (6, 2), (6, 3), (5, 5), (6, 4)])
        v = onto(m_, n_)
        return Q(f"Set A has {m_} elements and set B has {n_} elements. How many onto functions are there from A to B?", v, "", [n_ ** m_, math.perm(m_, n_) if math.perm(m_, n_) != v else v + n_, n_ ** m_ - n_],
                 f"From all {n_}{sup(m_)} = {n_ ** m_} functions remove those that miss at least one element of B (principle of inclusion and exclusion). This leaves {v} onto functions.", level="hard")
    if t == 3:
        return Q(f"How many bijective functions are there from a set of {n} elements to itself?", math.factorial(n), "", [n ** n, 2 ** n, n * n], f"A bijection of a set of {n} elements is a permutation of its elements: {n}! = {math.factorial(n)}.")
    a, b, k = r.int(2, 9), r.int(-9, 9), r.int(-6, 7)
    need(b)
    if t == 4:
        y = a * k + b
        return Q(f"The function f : R → R is defined by f(x) = {poly([a, b])}. Find f⁻¹({nf(y)}).", k, "", [a * y + b, k + 1, -k if k else 3],
                 f"Let f(x) = {nf(y)}: {poly([a, b])} = {nf(y)} gives x = ({nf(y)} {sgn(-b)})/{a} = {nf(k)}. So f⁻¹({nf(y)}) = {nf(k)}.")
    c, d = r.int(1, 4), r.int(-6, 6)
    if t == 5:
        inner = c * k * k + d
        v = a * inner + b
        return Q(f"If f(x) = {poly([a, b])} and g(x) = {poly([c, 0, d])}, find (f ∘ g)({nf(k)}).", v, "", [c * (a * k + b) ** 2 + d, v + a, a * k + b + inner],
                 f"g({nf(k)}) = {nf(inner)}, so (f ∘ g)({nf(k)}) = f({nf(inner)}) = {nf(v)}.")
    inner = a * k + b
    v = c * inner * inner + d
    return Q(f"If f(x) = {poly([a, b])} and g(x) = {poly([c, 0, d])}, find (g ∘ f)({nf(k)}).", v, "", [a * (c * k * k + d) + b, v + c, inner + c * k * k + d],
             f"f({nf(k)}) = {nf(inner)}, so (g ∘ f)({nf(k)}) = g({nf(inner)}) = {nf(v)}.")


INV = {"sin⁻¹": {"1/2": F(1, 6), "−1/2": F(-1, 6), "1/√2": F(1, 4), "−1/√2": F(-1, 4), "√3/2": F(1, 3), "−√3/2": F(-1, 3), "1": F(1, 2), "−1": F(-1, 2), "0": F(0)},
       "cos⁻¹": {"1/2": F(1, 3), "−1/2": F(2, 3), "1/√2": F(1, 4), "−1/√2": F(3, 4), "√3/2": F(1, 6), "−√3/2": F(5, 6), "1": F(0), "−1": F(1), "0": F(1, 2)},
       "tan⁻¹": {"1": F(1, 4), "−1": F(-1, 4), "√3": F(1, 3), "−√3": F(-1, 3), "1/√3": F(1, 6), "−1/√3": F(-1, 6), "0": F(0)}}
TANPAIRS = [(F(1, 2), F(1, 3)), (F(1, 4), F(3, 5)), (F(1, 7), F(3, 4)), (F(1, 5), F(2, 3)), (F(2, 5), F(3, 7)), (F(1, 6), F(5, 7)), (F(1, 8), F(7, 9)), (F(2, 7), F(5, 9)), (F(1, 3), F(1, 2))]


@family(M, C, "Inverse Trigonometric Functions", "Principal values", "medium", n=600)
def m12_inverse_trig(r):
    t = r.int(1, 4)
    if t <= 2:
        k = 1 if t == 1 else r.int(2, 3)
        parts = [(fn, x) for fn in r.some(list(INV), k) for x in [r.pick(list(INV[fn]))]]
        need(any(x != "0" for _, x in parts))
        total = sum(INV[fn][x] for fn, x in parts)
        expr = " + ".join(f"{fn}({x})" for fn, x in parts)
        return Q(f"Find the principal value of {expr}." if k == 1 else f"Find the value of {expr}, using principal values.", pi(total), "",
                 [pi(-total) if total else "π", pi(total + F(1, 2)), pi(total + F(1, 6)), pi(total - F(1, 3)), pi(total + 1)],
                 "Principal values lie in [−π/2, π/2] for sin⁻¹, in [0, π] for cos⁻¹ and in (−π/2, π/2) for tan⁻¹. So " +
                 "; ".join(f"{fn}({x}) = {pi(INV[fn][x])}" for fn, x in parts) + (f". Their sum is {pi(total)}." if k > 1 else "."))
    if t == 3:
        a, b, c = triple(r, 2, 61)
        outer, inner, v = r.pick([("sin", f"cos⁻¹({a}/{c})", F(b, c)), ("cos", f"sin⁻¹({a}/{c})", F(b, c)), ("tan", f"sin⁻¹({a}/{c})", F(a, b)), ("tan", f"cos⁻¹({a}/{c})", F(b, a)),
                                  ("sin", f"tan⁻¹({a}/{b})", F(a, c)), ("cos", f"tan⁻¹({a}/{b})", F(b, c))])
        return Q(f"Find the value of {outer}({inner}).", v, "", [1 - v if 0 < 1 - v != v else v / 2, 1 / v if v != 1 else F(1, 2), F(a, c) if v != F(a, c) else F(b, c)],
                 f"Let θ = {inner}. Then θ is an angle of a right-angled triangle with sides {a}, {b} and {c}, and {outer} θ = {fr(v)}.", frac=True)
    p, q = r.pick(TANPAIRS)
    return Q(f"Find the value of tan⁻¹({fr(p)}) + tan⁻¹({fr(q)}).", "π/4", "", ["π/2", "π/3", "π/6", "3π/4"],
             f"tan⁻¹x + tan⁻¹y = tan⁻¹[(x + y)/(1 − xy)] = tan⁻¹[({fr(p + q)})/({fr(1 - p * q)})] = tan⁻¹(1) = π/4.")


# ----------------------------------------------------------------------------- matrices and determinants
@family(M, C, "Matrices", "Operations on matrices", "medium", n=1300)
def m12_matrix(r):
    t = r.int(1, 5)
    A = [[r.int(-5, 6) for _ in range(2)] for _ in range(2)]
    B = [[r.int(-5, 6) for _ in range(2)] for _ in range(2)]
    i, j = r.int(0, 1), r.int(0, 1)
    pos = f"the element in row {i + 1} and column {j + 1}"
    if t == 1:
        v = sum(A[i][k] * B[k][j] for k in range(2))
        return Q(f"A and B are 2 × 2 matrices. The rows of A are {rows(A)} and the rows of B are {rows(B)}. Find {pos} of AB.", v, "",
                 [A[i][j] * B[i][j], sum(B[i][k] * A[k][j] for k in range(2)), v + A[i][j]],
                 f"The element is (row {i + 1} of A) · (column {j + 1} of B) = ({nf(A[i][0])})({nf(B[0][j])}) + ({nf(A[i][1])})({nf(B[1][j])}) = {nf(v)}.")
    if t == 2:
        p, q = r.int(2, 5), r.int(2, 5)
        v = p * A[i][j] - q * B[i][j]
        return Q(f"A and B are 2 × 2 matrices. The rows of A are {rows(A)} and the rows of B are {rows(B)}. Find {pos} of {p}A − {q}B.", v, "",
                 [p * A[i][j] + q * B[i][j], A[i][j] - B[i][j], q * A[i][j] - p * B[i][j]], f"The element is {p}({nf(A[i][j])}) − {q}({nf(B[i][j])}) = {nf(v)}.")
    if t == 3:
        n = r.pick([4, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 28, 30, 36, 13, 17, 7, 25, 27, 32])
        v = sum(1 for d in range(1, n + 1) if n % d == 0)
        return Q(f"A matrix has {n} elements. How many different orders can it have?", v, "", [v // 2 if v > 2 else 3, v + 1, n], f"The order m × n must satisfy mn = {n}. The number of such ordered pairs equals the number of divisors of {n}, which is {v}.")
    if t == 4:
        m_, n_, p_, q_ = r.int(2, 5), r.int(2, 5), r.int(2, 5), r.int(2, 5)
        need(m_ != q_ and n_ != m_)
        return Q(f"A is a {m_} × {n_} matrix and B is a {n_} × {q_} matrix. What is the order of the product AB?", f"{m_} × {q_}", "", [f"{q_} × {m_}", f"{n_} × {n_}", f"{m_} × {n_}", f"{n_} × {q_}"],
                 f"The product of an m × n matrix and an n × p matrix is an m × p matrix, so AB is of order {m_} × {q_}.")
    x, y = r.int(-6, 6), r.int(-6, 6)
    a, b = r.int(1, 4), r.int(1, 4)
    s1, s2 = a * x + y, x - b * y
    need(x != y)
    ask = r.pick(["x", "y", "x + y"])
    v = {"x": x, "y": y, "x + y": x + y}[ask]
    return Q(f"Two 2 × 2 matrices are equal. The first has rows ({tm(a, 'x')} + y, 3) and (5, x − {tm(b, 'y')}); the second has rows ({nf(s1)}, 3) and (5, {nf(s2)}). Find the value of {ask}.",
             v, "", [v + 1, -v if v else 2, x - y if ask != "x" else y],
             f"Equating corresponding elements: {tm(a, 'x')} + y = {nf(s1)} and x − {tm(b, 'y')} = {nf(s2)}. Solving, x = {nf(x)} and y = {nf(y)}, so {ask} = {nf(v)}.")


@family(M, C, "Determinants", "Evaluation and properties of determinants", "medium", n=1300)
def m12_determinant(r):
    t = r.int(1, 6)
    if t == 1:
        m = [[r.int(-7, 8) for _ in range(2)] for _ in range(2)]
        return Q(f"Evaluate the determinant of the 2 × 2 matrix whose rows are {rows(m)}.", det(m), "", [m[0][0] * m[1][1] + m[0][1] * m[1][0], -det(m) if det(m) else 4, det(m) + m[0][1]],
                 f"Determinant = ({nf(m[0][0])})({nf(m[1][1])}) − ({nf(m[0][1])})({nf(m[1][0])}) = {nf(det(m))}.")
    if t == 2:
        m = [[r.int(-4, 5) for _ in range(3)] for _ in range(3)]
        need(sum(1 for row in m for x in row if x == 0) <= 2)
        d = det(m)
        return Q(f"Evaluate the determinant of the 3 × 3 matrix whose rows are {rows(m)}.", d, "", [-d if d else 6, d + m[0][0] * 2 + 1, d - 3],
                 f"Expanding along the first row: {nf(m[0][0])}({nf(det([m[1][1:], m[2][1:]]))}) − ({nf(m[0][1])})({nf(det([[m[1][0], m[1][2]], [m[2][0], m[2][2]]]))}) + ({nf(m[0][2])})({nf(det([m[1][:2], m[2][:2]]))}) = {nf(d)}.")
    if t == 3:
        a, b, c, x = r.int(1, 9), r.int(1, 9), r.int(1, 9), r.int(-9, 9)
        k = x * c - a * b
        return Q(f"The determinant of the 2 × 2 matrix with rows (x, {a}) and ({b}, {c}) is equal to {nf(k)}. Find x.", x, "", [F(k - a * b, c) if F(k - a * b, c) != x else x + 1, x + 1, -x if x else 3],
                 f"{tm(c, 'x')} − {a * b} = {nf(k)}, so {tm(c, 'x')} = {nf(k + a * b)} and x = {nf(x)}.")
    n, d, k = r.pick([2, 3]), r.int(-6, 7), r.int(2, 5)
    need(d)
    if t == 4:
        ask, v, why = r.pick([(f"|{k}A|", k ** n * d, f"|kA| = kⁿ|A| = {k}{sup(n)} × ({nf(d)})"), ("|adj A|", d ** (n - 1), f"|adj A| = |A|ⁿ⁻¹ = ({nf(d)}){sup(n - 1)}"),
                              ("|A²|", d * d, f"|A²| = |A|² = ({nf(d)})²"), ("|Aᵀ|", d, "A matrix and its transpose have the same determinant, so |Aᵀ| = |A|"), (f"|A adj A|", d ** n, f"A adj A = |A|I, so |A adj A| = |A|ⁿ = ({nf(d)}){sup(n)}")])
        return Q(f"A is a square matrix of order {n} with |A| = {nf(d)}. Find {ask}.", v, "", [k * d if "A|" in ask and ask.startswith(f"|{k}") else v * d, d ** n if v != d ** n else d ** (n + 1), -v if v else 1, v + d],
                 f"{why} = {nf(v)}.")
    if t == 5:
        return Q(f"A is a square matrix with |A| = {nf(d)}. Find |A⁻¹|.", F(1, d), "", [F(d), F(-1, d), F(1, d * d)], f"Since AA⁻¹ = I, |A||A⁻¹| = 1. So |A⁻¹| = 1/|A| = {fr(F(1, d))}.", frac=True)
    pts = [(r.int(-8, 8), r.int(-8, 8)) for _ in range(3)]
    d2 = det([[pts[0][0], pts[0][1], 1], [pts[1][0], pts[1][1], 1], [pts[2][0], pts[2][1], 1]])
    need(d2 != 0)
    area = F(abs(d2), 2)
    return Q(f"Using determinants, find the area of the triangle whose vertices are {P(pts[0])}, {P(pts[1])} and {P(pts[2])}.", area, "square units", [abs(d2), area / 2, area + 1],
             f"Area = ½ |determinant with rows (x₁, y₁, 1), (x₂, y₂, 1), (x₃, y₃, 1)| = ½ × |{nf(d2)}| = {nf(area)} square units.")


# ----------------------------------------------------------------------------- calculus
@family(M, C, "Continuity and Differentiability", "Continuity", "medium", n=800)
def m12_continuity(r):
    t = r.int(1, 4)
    c = r.int(1, 6)
    if t == 1:
        k, a, b = r.int(-6, 7), r.int(-9, 9), r.int(-6, 7)
        d = k * c + a - b * c
        need(k != b and b)
        return Q(f"The function f is defined by f(x) = kx {sgn(a)} for x ≤ {c} and f(x) = {poly([b, d])} for x > {c}. Find the value of k for which f is continuous at x = {c}.".replace(" + 0 ", " ").replace("kx − 0", "kx"),
                 k, "", [k + 1, F(b * c + d + a, c) if F(b * c + d + a, c).denominator == 1 and F(b * c + d + a, c) != k else k - 2, b],
                 f"For continuity the two expressions must agree at x = {c}: {c}k {sgn(a)} = {nf(b * c + d)}, so k = {nf(k)}.")
    if t == 2:
        return Q(f"The function f is defined by f(x) = (x² − {c * c})/(x − {c}) for x ≠ {c} and f({c}) = k. Find the value of k for which f is continuous at x = {c}.", 2 * c, "", [c, c * c, 0],
                 f"For x ≠ {c}, f(x) = x + {c}, which tends to {2 * c} as x → {c}. So k = {2 * c}.")
    if t == 3:
        a, b = r.int(1, 12), r.int(1, 12)
        fn = r.pick(["sin", "tan"])
        need(a != b)
        den = "x" if b == 1 else f"({tm(b, 'x')})"
        return Q(f"The function f is defined by f(x) = ({fn} {tm(a, 'x')})/{den} for x ≠ 0 and f(0) = k. Find the value of k for which f is continuous at x = 0.", F(a, b), "", [F(b, a), F(1), F(a * b) if a * b != a else F(2)],
                 f"lim (x → 0) ({fn} {tm(a, 'x')})/{den} = {a}/{b} = {fr(F(a, b))}, so k = {fr(F(a, b))}.", frac=True)
    k, m = r.int(1, 6), None
    m = k * c * c
    return Q(f"The function f is defined by f(x) = kx² for x ≤ {c} and f(x) = {m} for x > {c}. Find the value of k for which f is continuous at x = {c}.", k, "", [m, k + 1, F(m, c) if F(m, c) != k else k + 2],
             f"For continuity at x = {c}: k × {c}² = {m}, so k = {k}.")


@family(M, C, "Continuity and Differentiability", "Differentiation", "medium", n=1300)
def m12_differentiation(r):
    t = r.int(1, 6)
    a, b, k = r.int(1, 5), r.int(-6, 6), r.int(-3, 4)
    if t == 1:
        n = r.int(2, 5)
        v = n * a * (a * k + b) ** (n - 1)
        need(b and abs(v) < 10 ** 6 and a * k + b != 0)
        return Q(f"If y = ({poly([a, b])}){sup(n)}, find dy/dx at x = {nf(k)}.", v, "", [n * (a * k + b) ** (n - 1), (a * k + b) ** n, v * 2 if v else 5],
                 f"By the chain rule dy/dx = {n * a}({poly([a, b])}){sup(n - 1) if n > 2 else ''}. At x = {nf(k)} this is {n * a} × ({nf(a * k + b)}){sup(n - 1) if n > 2 else ''} = {nf(v)}.")
    if t == 2:
        tt = r.pick([F(1, 2), 1, 2, 3, 4, 5, F(1, 3), F(3, 2), F(2, 3), F(1, 4)])
        aa, bb = r.int(1, 6), r.int(1, 6)
        kind = r.int(1, 2)
        if kind == 1:
            return Q(f"If x = {tm(aa, 't²')} and y = {tm(2 * aa, 't')}, find dy/dx at t = {fr(tt)}.", 1 / F(tt), "", [F(tt), 2 * F(tt), 1 / (2 * F(tt))],
                     f"dx/dt = {tm(2 * aa, 't')} and dy/dt = {2 * aa}, so dy/dx = 1/t. At t = {fr(tt)} this is {fr(1 / F(tt))}.", frac=True)
        v = F(3 * bb) * F(tt) / (2 * aa)
        return Q(f"If x = {tm(aa, 't²')} and y = {tm(bb, 't³')}, find dy/dx at t = {fr(tt)}.", v, "", [F(2 * aa) / (3 * bb * F(tt)), F(3 * bb) * F(tt) ** 2 / (2 * aa) if F(tt) != 1 else v * 2, v / 2],
                 f"dx/dt = {tm(2 * aa, 't')} and dy/dt = {tm(3 * bb, 't²')}, so dy/dx = {fr(F(3 * bb, 2 * aa))}t. At t = {fr(tt)} this is {fr(v)}.", frac=True)
    if t == 3:
        cs = [r.int(1, 4), r.int(-5, 5), r.int(-6, 6), r.int(-9, 9), r.int(-9, 9)]
        v = 12 * cs[0] * k * k + 6 * cs[1] * k + 2 * cs[2]
        need(cs[1] and cs[2])
        return Q(f"If y = {poly(cs)}, find d²y/dx² at x = {nf(k)}.", v, "", [4 * cs[0] * k ** 3 + 3 * cs[1] * k * k + 2 * cs[2] * k + cs[3], v + 2 * cs[2] if cs[2] else v + 2, 12 * cs[0] * k * k + 6 * cs[1] * k],
                 f"dy/dx = {poly([4 * cs[0], 3 * cs[1], 2 * cs[2], cs[3]])} and d²y/dx² = {poly([12 * cs[0], 6 * cs[1], 2 * cs[2]])}. At x = {nf(k)} this is {nf(v)}.")
    if t == 4:
        p, q, h = triple(r, 3, 50)
        p, q = p * r.pick([1, -1]), q * r.pick([1, -1])
        return Q(f"Find dy/dx at the point {P((p, q))} on the curve x² + y² = {h * h}.", F(-p, q), "", [F(p, q), F(-q, p), F(q, p)],
                 f"Differentiating, 2x + 2y(dy/dx) = 0, so dy/dx = −x/y. At {P((p, q))} this is {fr(F(-p, q))}.", frac=True)
    if t == 5:
        kk = r.int(2, 12)
        fn, v, d = r.pick([(f"e{sup(kk)}ˣ" if False else f"e^({kk}x)", kk, f"{kk}e^({kk}x)"), (f"sin {kk}x", kk, f"{kk} cos {kk}x"), (f"tan {kk}x", kk, f"{kk} sec² {kk}x"), (f"log (1 + {kk}x)", kk, f"{kk}/(1 + {kk}x)")])
        return Q(f"If y = {fn}, find dy/dx at x = 0.", v, "", [1, 0, v * v], f"dy/dx = {d}. At x = 0 this is {v}.")
    x0 = r.int(1, 6)
    need(a * x0 + b > 0 and b != 0)
    v = F(a, a * x0 + b)
    return Q(f"If y = log ({poly([a, b])}), find dy/dx at x = {x0}.", v, "", [F(1, a * x0 + b) if a != 1 else v / 2, F(a * x0 + b, a) if F(a * x0 + b, a) != v else v + 1, F(a)],
             f"dy/dx = {a}/({poly([a, b])}). At x = {x0} this is {a}/{a * x0 + b} = {fr(v)}.", frac=True)


@family(M, C, "Application of Derivatives", "Rate of change of quantities", "medium", n=1000)
def m12_rate(r):
    t = r.int(1, 6)
    x, v = r.int(2, 20), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5])
    vf = F(int(v * 2), 2)
    if t == 1:
        ans = 2 * x * vf
        return Q(f"The radius of a circle is increasing at {nf(v)} cm/s. Find the rate at which its area is increasing when the radius is {x} cm.", f"{fr(ans)}π cm²/s", "",
                 [f"{fr(ans / 2)}π cm²/s", f"{fr(ans * 2)}π cm²/s", f"{fr(x * x * vf)}π cm²/s" if x * x * vf != ans else f"{fr(ans * 3)}π cm²/s", f"{fr(ans)} cm²/s"],
                 f"A = πr², so dA/dt = 2πr(dr/dt) = 2π × {x} × {nf(v)} = {fr(ans)}π cm²/s.")
    if t == 2:
        ans = 4 * x * x * vf
        return Q(f"The radius of a spherical balloon is increasing at {nf(v)} cm/s. Find the rate at which its volume is increasing when the radius is {x} cm.", f"{fr(ans)}π cm³/s", "",
                 [f"{fr(ans / 4)}π cm³/s", f"{fr(ans * 2)}π cm³/s", f"{fr(F(4, 3) * x ** 3 * vf)}π cm³/s", f"{fr(ans / 2)}π cm³/s"],
                 f"V = (4/3)πr³, so dV/dt = 4πr²(dr/dt) = 4π × {x}² × {nf(v)} = {fr(ans)}π cm³/s.")
    if t == 3:
        if r.chance():
            return Q(f"Each edge of a cube is increasing at {nf(v)} cm/s. How fast is the volume of the cube increasing when the edge is {x} cm long?", 3 * x * x * vf, "cm³/s",
                     [x * x * vf, 3 * x * vf, 6 * x * x * vf], f"V = x³, so dV/dt = 3x²(dx/dt) = 3 × {x}² × {nf(v)} = {nf(3 * x * x * vf)} cm³/s.")
        return Q(f"Each edge of a cube is increasing at {nf(v)} cm/s. How fast is the surface area of the cube increasing when the edge is {x} cm long?", 12 * x * vf, "cm²/s",
                 [6 * x * vf, 6 * x * x * vf, 12 * x * x * vf], f"S = 6x², so dS/dt = 12x(dx/dt) = 12 × {x} × {nf(v)} = {nf(12 * x * vf)} cm²/s.")
    if t == 4:
        a, b, c = triple(r, 2, 17)
        sp = r.pick([1, 2, 3, 4, 5, 6, 8, 10])
        ans = F(sp * a, b)
        return Q(f"A ladder {c} m long leans against a vertical wall. Its foot is pulled away from the wall along the ground at {sp} cm/s. How fast is the top of the ladder "
                 f"sliding down the wall when the foot is {a} m from the wall?", ans, "cm/s", [F(sp * b, a), F(sp * a, c), sp],
                 f"x² + y² = {c}², so x(dx/dt) + y(dy/dt) = 0. When x = {a}, y = {b}, so dy/dt = −({a} × {sp})/{b}: the top slides down at {fr(ans) if ans.denominator not in (1, 2, 4, 5) else nf(ans)} cm/s.", frac=ans.denominator not in (1, 2, 4, 5))
    if t == 5:
        cs = [r.pick([0.01, 0.02, 0.005, 0.1, 0.05]), r.pick([-0.5, -0.2, 0.2, 0.5, 1, 2]), r.int(5, 60), r.int(100, 5000, 100)]
        n = r.int(5, 60, 5)
        mc = 3 * cs[0] * n * n + 2 * cs[1] * n + cs[2]
        return Q(f"The total cost, in rupees, of producing x units of an article is C(x) = {nf(cs[0])}x³ {sgn(cs[1])}x² + {cs[2]}x + {cs[3]}. Find the marginal cost when {n} units are produced.",
                 mc, "₹", [cs[0] * n ** 3 + cs[1] * n * n + cs[2] * n + cs[3], mc + cs[2], 3 * cs[0] * n * n + cs[1] * n + cs[2]],
                 f"Marginal cost = dC/dx = {nf(3 * cs[0])}x² {sgn(2 * cs[1])}x + {cs[2]}. At x = {n} this is ₹{nf(mc)}.")
    a, b, c2 = r.int(1, 9), r.int(1, 60), r.int(1, 50)
    n = r.int(2, 20)
    mr = 2 * a * n + b
    return Q(f"The total revenue, in rupees, from the sale of x units of a product is R(x) = {poly([a, b, c2])}. Find the marginal revenue when x = {n}.", mr, "₹",
             [a * n * n + b * n + c2, 2 * a * n, mr + c2], f"Marginal revenue = dR/dx = {poly([2 * a, b])}. At x = {n} this is ₹{mr}.")


@family(M, C, "Application of Derivatives", "Maxima and minima", "medium", n=900)
def m12_maxmin(r):
    t = r.int(1, 5)
    if t == 1:
        a, h, k = r.pick([1, 2, 3, -1, -2, -3]), r.int(-6, 6), r.int(-20, 20)
        f = poly([a, -2 * a * h, a * h * h + k])
        return Q(f"Find the {'minimum' if a > 0 else 'maximum'} value of the function f(x) = {f}.", k, "", [a * h * h + k if a * h * h + k != k else k + 3, h, -k if k else 5],
                 f"f′(x) = {poly([2 * a, -2 * a * h])} = 0 at x = {nf(h)}, and f″(x) = {nf(2 * a)} is {'positive' if a > 0 else 'negative'}. So the {'minimum' if a > 0 else 'maximum'} value is f({nf(h)}) = {nf(k)}.")
    if t == 2:
        S = r.int(4, 80, 2)
        if r.chance():
            return Q(f"The sum of two positive numbers is {S}. Find the greatest possible value of their product.", S * S // 4, "", [S * S // 2, S * S, S // 2],
                     f"If the numbers are x and {S} − x, the product x({S} − x) is greatest when x = {S // 2}. The greatest product is {S // 2} × {S // 2} = {S * S // 4}.")
        return Q(f"A rectangle has a perimeter of {2 * S} cm. Find the greatest area it can have.", S * S // 4, "cm²", [S * S // 2, S * S, S * S // 8 if S % 4 == 0 else S],
                 f"If the sides are x and {S} − x, the area x({S} − x) is greatest when x = {S // 2} (a square). Greatest area = {S // 2}² = {S * S // 4} cm².")
    p, q, c = r.int(-4, 4), r.int(-4, 5), r.int(-10, 10)
    need(p < q)
    f = lambda x: 2 * x ** 3 - 3 * (p + q) * x * x + 6 * p * q * x + c                    # noqa: E731
    ft = poly([2, -3 * (p + q), 6 * p * q, c])
    if t == 3:
        mx = r.chance()
        v = f(p) if mx else f(q)
        return Q(f"Find the local {'maximum' if mx else 'minimum'} value of the function f(x) = {ft}.", v, "", [f(q) if mx else f(p), p if mx else q, v + c if c else v + 1],
                 f"f′(x) = 6(x {sgn(-p)})(x {sgn(-q)}), which is zero at x = {nf(p)} and x = {nf(q)}. f has a local maximum at x = {nf(p)} and a local minimum at x = {nf(q)}. "
                 f"The local {'maximum' if mx else 'minimum'} value is f({nf(p if mx else q)}) = {nf(v)}.".replace("(x + 0)", "x").replace("(x − 0)", "x"))
    if t == 4:
        lo, hi = p - r.int(1, 3), q + r.int(1, 3)
        vals = {x: f(x) for x in (lo, p, q, hi)}
        mx = r.chance()
        v = max(vals.values()) if mx else min(vals.values())
        return Q(f"Find the absolute {'maximum' if mx else 'minimum'} value of the function f(x) = {ft} on the interval [{nf(lo)}, {nf(hi)}].", v, "",
                 [x for x in sorted(set(vals.values())) if x != v] + [v + 6],
                 f"f′(x) = 0 at x = {nf(p)} and x = {nf(q)}. Comparing f({nf(lo)}) = {nf(vals[lo])}, f({nf(p)}) = {nf(vals[p])}, f({nf(q)}) = {nf(vals[q])} and f({nf(hi)}) = {nf(vals[hi])}, "
                 f"the absolute {'maximum' if mx else 'minimum'} value is {nf(v)}.", level="hard")
    inc = r.chance()
    ans = f"(−∞, {nf(p)}) ∪ ({nf(q)}, ∞)" if inc else f"({nf(p)}, {nf(q)})"
    return Q(f"Find the interval or intervals in which the function f(x) = {ft} is strictly {'increasing' if inc else 'decreasing'}.", ans, "",
             [f"({nf(p)}, {nf(q)})" if inc else f"(−∞, {nf(p)}) ∪ ({nf(q)}, ∞)", f"(−∞, {nf(q)})", f"({nf(p)}, ∞)", f"(−∞, {nf(-q)}) ∪ ({nf(-p)}, ∞)" if (-q, -p) != (p, q) else f"({nf(p - 1)}, {nf(q + 1)})"],
             f"f′(x) = 6(x {sgn(-p)})(x {sgn(-q)}). It is positive for x < {nf(p)} and for x > {nf(q)}, and negative in between. So f is strictly {'increasing' if inc else 'decreasing'} on {ans}.".replace("(x + 0)", "x").replace("(x − 0)", "x"))


def integrate(cs, a, b):
    """∫ of the polynomial with coefficients cs (highest power first) from a to b."""
    n = len(cs) - 1
    Fx = lambda x: sum(F(c, n - i + 1) * F(x) ** (n - i + 1) for i, c in enumerate(cs))   # noqa: E731
    return Fx(b) - Fx(a)


TRIGINT = [("sin x", "0", "π/2", "1"), ("cos x", "0", "π/2", "1"), ("sin x", "0", "π", "2"), ("cos x", "0", "π", "0"), ("sin 2x", "0", "π/2", "1"), ("cos 2x", "0", "π/4", "1/2"),
           ("sec² x", "0", "π/4", "1"), ("sin² x", "0", "π/2", "π/4"), ("cos² x", "0", "π/2", "π/4"), ("sin x", "0", "2π", "0"), ("eˣ", "0", "1", "e − 1"), ("1/x", "1", "e", "1"),
           ("1/(1 + x²)", "0", "1", "π/4"), ("1/√(1 − x²)", "0", "1", "π/2"), ("sin x cos x", "0", "π/2", "1/2"), ("sin 3x", "0", "π/3", "2/3"), ("cos x", "−π/2", "π/2", "2"),
           ("1/x", "1", "e²", "2"), ("eˣ", "0", "log 2", "1"), ("sec x tan x", "0", "π/3", "1"), ("x eˣ", "0", "1", "1"), ("log x", "1", "e", "1"), ("sin³ x", "−π/2", "π/2", "0"),
           ("x cos x", "−π", "π", "0"), ("tan x", "0", "π/4", "(1/2) log 2"), ("1/(1 + x²)", "−1", "1", "π/2"), ("cos² x − sin² x", "0", "π/4", "1/2")]


@family(M, C, "Integrals", "Definite integrals", "medium", n=1200)
def m12_integral(r):
    t = r.int(1, 4)
    a, b = r.int(-3, 3), r.int(0, 6)
    need(a < b)
    if t == 1:
        cs = [r.int(1, 6), r.int(-6, 6), r.int(-9, 9)] if r.chance() else [r.int(1, 4), r.int(-6, 6), r.int(-6, 6), r.int(-9, 9)]
        v = integrate(cs, a, b)
        need(v.denominator in (1, 2, 3, 4, 6, 12))
        fq = v.denominator not in (1, 2, 4)
        return Q(f"Evaluate the definite integral of {poly(cs)} with respect to x from x = {nf(a)} to x = {nf(b)}.", v, "", [-v if v else F(1), integrate(cs, 0, b) if a else v + 1, v + (b - a)],
                 f"An antiderivative is {' '.join(('' if i == 0 else ('+ ' if c > 0 else '− ')) + (fr(abs(F(c, len(cs) - i))) if i else fr(F(c, len(cs) - i))) + 'x' + (sup(len(cs) - i) if len(cs) - i > 1 else '') for i, c in enumerate(cs) if c)}. "
                 f"Its value at {nf(b)} minus its value at {nf(a)} is {fr(v) if fq else nf(v)}.", frac=fq)
    if t == 2:
        fn, lo, hi, v = r.pick(TRIGINT)
        vals = ["0", "1", "2", "1/2", "π/4", "π/2", "e − 1", "2/3", "−1", "π", "(1/2) log 2", "e"]
        return Q(f"Evaluate the definite integral of {fn} with respect to x from x = {lo} to x = {hi}.", v, "", r.mix([x for x in vals if x != v])[:5],
                 f"Using the standard antiderivative of {fn} and putting in the limits {lo} and {hi}, the value of the integral is {v}.")
    if t == 3:
        c = r.int(1, 8)
        a2, b2 = c - r.int(1, 6), c + r.int(1, 6)
        v = F((c - a2) ** 2 + (b2 - c) ** 2, 2)
        return Q(f"Evaluate the definite integral of |x − {c}| with respect to x from x = {nf(a2)} to x = {nf(b2)}.", v, "", [F((b2 - c) ** 2 - (c - a2) ** 2, 2) if (b2 - c) != (c - a2) else v * 2, v * 2, F((b2 - a2) ** 2, 2)],
                 f"Split the interval at x = {c}. The two parts are the areas of right-angled triangles: ½({c - a2})² + ½({b2 - c})² = {nf(v)}.")
    n, a3 = r.pick([1, 3, 5]), r.int(1, 6)
    fn = r.pick([f"x{sup(n) if n > 1 else ''}", f"x{sup(n) if n > 1 else ''} cos x", "sin x", f"x³ {sgn(r.int(1, 9))}x", "tan x" if a3 == 1 else "sin³ x"])
    return Q(f"Evaluate the definite integral of {fn} with respect to x from x = −{a3} to x = {a3}.", 0, "", [2 * a3, F(a3 ** (n + 1), n + 1) * 2, 1, a3],
             f"The integrand is an odd function, f(−x) = −f(x), and the limits are symmetric about zero. So the value of the integral is 0.")


@family(M, C, "Application of Integrals", "Area under curves", "medium", n=800)
def m12_area(r):
    t = r.int(1, 5)
    if t == 1:
        k, n, a, b = r.int(1, 6), r.int(1, 3), r.int(0, 3), r.int(1, 6)
        need(a < b)
        v = F(k, n + 1) * (b ** (n + 1) - a ** (n + 1))
        curve = f"y = {tm(k, 'x' + (sup(n) if n > 1 else ''))}"
        fq = v.denominator not in (1, 2, 4)
        return Q(f"Find the area bounded by the curve {curve}, the x-axis and the lines x = {a} and x = {b}.", v, "square units", [v * 2, k * (b ** n - a ** n), v + k],
                 f"Area = ∫ {tm(k, 'x' + (sup(n) if n > 1 else ''))} dx from {a} to {b} = {fr(F(k, n + 1))}({b}{sup(n + 1)} − {a}{sup(n + 1)}) = {fr(v) if fq else nf(v)} square units.", frac=fq)
    if t == 2:
        k = r.int(1, 9)
        v = F(k ** 3, 6)
        fq = v.denominator not in (1, 2, 4)
        return Q(f"Find the area of the region enclosed between the parabola y = x² and the line y = {tm(k, 'x')}.", v, "square units", [F(k ** 3, 3), F(k ** 2, 2), F(k ** 3, 2)],
                 f"The curves meet at x = 0 and x = {k}. Area = ∫ ({tm(k, 'x')} − x²) dx from 0 to {k} = {k}³/2 − {k}³/3 = {fr(v) if fq else nf(v)} square units.", frac=fq)
    if t == 3:
        a, h = r.pick([1, 4, 9]), r.pick([1, 4, 9, 16])
        v = F(8, 3) * math.isqrt(a) * math.isqrt(h) ** 3
        return Q(f"Find the area of the region bounded by the parabola y² = {tm(4 * a, 'x')} and the line x = {h}.", v, "square units", [v / 2, v * 2, F(4, 3) * math.isqrt(a) * h],
                 f"By symmetry, area = 2 ∫ {2 * math.isqrt(a)}√x dx from 0 to {h} = {fr(F(8 * math.isqrt(a), 3))} × {h}^(3/2) = {fr(v)} square units.", frac=True)
    if t == 4:
        a, b = r.int(1, 12), r.int(1, 12)
        kind = r.pick(["circle", "ellipse", "quarter"])
        if kind == "circle":
            return Q(f"Find the area enclosed by the circle x² + y² = {a * a}.", f"{a * a}π square units", "", [f"{2 * a}π square units", f"{a}π square units", f"{a * a * 2}π square units", f"{a * a} square units"],
                     f"The radius is {a}, so the area = πr² = {a * a}π square units.")
        if kind == "quarter":
            return Q(f"Find the area of the region in the first quadrant enclosed by the circle x² + y² = {4 * a * a} and the coordinate axes.", f"{a * a}π square units", "",
                     [f"{4 * a * a}π square units", f"{2 * a * a}π square units", f"{a}π square units", f"{a * a} square units"], f"The radius is {2 * a}. The region is a quarter of the circle: ¼ × π × {2 * a}² = {a * a}π square units.")
        need(a != b)
        return Q(f"Find the area enclosed by the ellipse x²/{a * a} + y²/{b * b} = 1.", f"{a * b}π square units", "", [f"{a * a * b * b}π square units", f"{a + b}π square units", f"{2 * a * b}π square units", f"{a * b} square units"],
                 f"For the ellipse x²/a² + y²/b² = 1 the area is πab = π × {a} × {b} = {a * b}π square units.")
    a, b = r.int(1, 15), r.int(1, 15)
    v = F(a * b, 2)
    c = a * b
    return Q(f"Find the area of the region bounded by the line {tm(b, 'x')} + {tm(a, 'y')} = {c} and the coordinate axes.", v, "square units", [a * b, F(a + b, 2), F(a * b, 4)],
             f"The line meets the axes at ({a}, 0) and (0, {b}). Area = ½ × {a} × {b} = {nf(v)} square units.")


DERIV = {1: "dy/dx", 2: "d²y/dx²", 3: "d³y/dx³", 4: "d⁴y/dx⁴"}
IFACT = [("{}/x".format(n) if n > 1 else "1/x", f"x{sup(n) if n > 1 else ''}", f"∫ ({n}/x) dx = {n} log x") for n in range(1, 6)] + \
        [(str(k) if k > 1 else "1", f"e^({k}x)" if k > 1 else "eˣ", f"∫ {k} dx = {k}x") for k in range(1, 7)] + \
        [("tan x", "sec x", "∫ tan x dx = log sec x"), ("cot x", "sin x", "∫ cot x dx = log sin x"), ("2x", "e^(x²)", "∫ 2x dx = x²"), ("−1/x", "1/x", "∫ (−1/x) dx = −log x"),
         ("sec² x", "e^(tan x)", "∫ sec² x dx = tan x"), ("−tan x", "cos x", "∫ (−tan x) dx = log cos x"), ("cos x", "e^(sin x)", "∫ cos x dx = sin x"), ("−2/x", "1/x²", "∫ (−2/x) dx = −2 log x")]


@family(M, C, "Differential Equations", "Order, degree and integrating factor", "medium", n=600)
def m12_diffeq(r):
    t = r.int(1, 4)
    if t <= 2:
        o, p = r.int(2, 4), r.int(1, 4)
        lo, q = r.int(1, o - 1), r.int(1, 6)
        tail = r.pick(["y", "xy", "x²", "sin x", "5y", "x"])
        hi_t = f"({DERIV[o]}){sup(p)}" if p > 1 else DERIV[o]
        lo_t = f"({DERIV[lo]}){sup(q)}" if q > 1 else DERIV[lo]
        k = r.int(2, 7)
        eq = f"{hi_t} + {k}{lo_t} + {tail} = 0"
        if t == 1:
            return Q(f"Find the order of the differential equation {eq}.", o, "", [p if p != o else o + 1, lo if lo != o else o + 2, o + p, q if q not in (o, p, lo) else 5], f"The highest derivative present is {DERIV[o]}, so the order is {o}.")
        return Q(f"Find the degree of the differential equation {eq}.", p, "", [o if o != p else p + 1, q if q != p else p + 2, o + p, lo if lo not in (o, p, q) else 6],
                 f"The highest derivative is {DERIV[o]} and its power is {p}, so the degree is {p}.")
    if t == 3:
        Pp, ifac, why = r.pick(IFACT)
        Qq = r.pick(["x", "x²", "sin x", "eˣ", "cos x", "x³", "1"])
        allf = sorted({f for _, f, _ in IFACT})
        coef = "" if Pp == "1" else (f"({Pp})" if "/" in Pp or " " in Pp or Pp.startswith("−") else Pp)
        return Q(f"Find the integrating factor of the differential equation dy/dx + {coef}y = {Qq}.", ifac, "", r.mix([f for f in allf if f != ifac])[:5],
                 f"The equation is of the form dy/dx + Py = Q with P = {Pp}. Since {why}, the integrating factor e^(∫P dx) is {ifac}.")
    n = r.int(1, 6)
    return Q(f"How many arbitrary constants are there in the general solution of a differential equation of order {n}?", n, "", [n + 1, n - 1 if n > 1 else 3, 0, 2 * n],
             f"The general solution of a differential equation of order n contains n arbitrary constants; here that is {n}.")


# ----------------------------------------------------------------------------- vectors and three-dimensional geometry
@family(M, C, "Vector Algebra", "Vectors, scalar and vector products", "medium", n=1500)
def m12_vectors(r):
    t = r.int(1, 7)
    a = [r.int(-6, 6) for _ in range(3)]
    b = [r.int(-6, 6) for _ in range(3)]
    need(sum(1 for x in a if x) >= 2 and sum(1 for x in b if x) >= 2 and a != b)
    dot = sum(x * y for x, y in zip(a, b))
    if t == 1:
        q = list(r.pick(QUADS))
        v = r.mix([q[0] * r.pick([1, -1]), q[1] * r.pick([1, -1]), q[2] * r.pick([1, -1])])
        return Q(f"Find the magnitude of the vector {vec(v)}.", q[3], "", [q[0] + q[1] + q[2], q[3] + 1, q[3] * q[3]], f"|a| = √({q[0]}² + {q[1]}² + {q[2]}²) = √{q[3] ** 2} = {q[3]}.")
    if t == 2:
        return Q(f"Find the scalar (dot) product of the vectors {vec(a)} and {vec(b)}.", dot, "", [sum(abs(x * y) for x, y in zip(a, b)) if sum(abs(x * y) for x, y in zip(a, b)) != dot else dot + 2, -dot if dot else 3, sum(a) * sum(b) if sum(a) * sum(b) != dot else dot - 1],
                 f"a · b = ({nf(a[0])})({nf(b[0])}) + ({nf(a[1])})({nf(b[1])}) + ({nf(a[2])})({nf(b[2])}) = {nf(dot)}.")
    if t == 3:
        cr = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        need(any(cr))
        return Q(f"Find the vector product a × b, where a = {vec(a)} and b = {vec(b)}.", vec(cr), "", [vec([-x for x in cr]), vec([cr[0], -cr[1], cr[2]]) if cr[1] else vec([cr[0] + 1, cr[1], cr[2]]), vec([x * y for x, y in zip(a, b)]) if any(x * y for x, y in zip(a, b)) else vec([1, 1, 1]), vec([cr[1], cr[2], cr[0]]) if len(set(cr)) > 1 else vec([cr[0], cr[1], cr[2] + 2])],
                 f"a × b = ({nf(a[1])} × {nf(b[2])} − ({nf(a[2])}) × {nf(b[1])})î − ({nf(a[0])} × {nf(b[2])} − ({nf(a[2])}) × {nf(b[0])})ĵ + ({nf(a[0])} × {nf(b[1])} − ({nf(a[1])}) × {nf(b[0])})k̂ = {vec(cr)}.")
    if t == 4:
        lam = r.int(-9, 9)
        i = r.int(0, 2)
        need(a[i] != 0)
        b2 = list(b)
        rest = sum(a[j] * b2[j] for j in range(3) if j != i)
        need(rest % a[i] == 0)
        lam = -rest // a[i]
        shown = [("λ" if j == i else b2[j]) for j in range(3)]
        bt = " ".join(([f"λ{u}" if j == 0 else f"+ λ{u}"] if c == "λ" else ([tm(c, u, first=(j == 0))] if c else [])) [0] for j, (c, u) in enumerate(zip(shown, ("î", "ĵ", "k̂"))) if c == "λ" or c)
        need(not bt.startswith("+"))
        return Q(f"For what value of λ are the vectors {vec(a)} and {bt} perpendicular to each other?", lam, "", [-lam if lam else 2, lam + 1, lam - 2],
                 f"The vectors are perpendicular when their scalar product is zero: {tm(a[i], 'λ')} {sgn(rest)} = 0, so λ = {nf(lam)}.")
    if t == 5:
        q = list(r.pick(QUADS))
        bv = r.mix([q[0] * r.pick([1, -1]), q[1] * r.pick([1, -1]), q[2] * r.pick([1, -1])])
        d = sum(x * y for x, y in zip(a, bv))
        v = F(d, q[3])
        fq = v.denominator not in (1, 2, 4, 5)
        return Q(f"Find the projection of the vector {vec(a)} on the vector {vec(bv)}.", v, "", [F(d, 1) if q[3] != 1 else v + 1, -v if v else F(1), F(d, q[3] ** 2)],
                 f"a · b = " + " + ".join(f"({nf(x)})({nf(y)})" for x, y in zip(a, bv)) + f" = {nf(d)} and |b| = √({' + '.join(str(y * y) for y in bv)}) = {q[3]}. "
                 f"Projection = (a · b)/|b| = {nf(d)}/{q[3]}" + ("" if (fr(v) if fq else nf(v)) == f"{nf(d)}/{q[3]}" else f" = {fr(v) if fq else nf(v)}") + ".", frac=fq)
    if t == 6:
        q1, q2 = list(r.pick(QUADS)), list(r.pick(QUADS))
        av = r.mix([q1[0] * r.pick([1, -1]), q1[1] * r.pick([1, -1]), q1[2] * r.pick([1, -1])])
        bv = r.mix([q2[0] * r.pick([1, -1]), q2[1] * r.pick([1, -1]), q2[2] * r.pick([1, -1])])
        d = sum(x * y for x, y in zip(av, bv))
        v = F(d, q1[3] * q2[3])
        need(abs(v) < 1 and v != 0)
        return Q(f"If θ is the angle between the vectors {vec(av)} and {vec(bv)}, find cos θ.", v, "", [-v, F(d, q1[3] + q2[3]) if abs(F(d, q1[3] + q2[3])) < 1 else v / 2, 1 - abs(v)],
                 f"cos θ = (a · b)/(|a||b|) = {nf(d)}/({q1[3]} × {q2[3]}) = {fr(v)}.", frac=True)
    q = list(r.pick(QUADS))
    v = r.mix([q[0] * r.pick([1, -1]), q[1] * r.pick([1, -1]), q[2] * r.pick([1, -1])])
    ans = f"(1/{q[3]})({vec(v)})"
    return Q(f"Find the unit vector in the direction of the vector {vec(v)}.", ans, "", [f"(1/{q[3] ** 2})({vec(v)})", f"(1/{q[0] + q[1] + q[2]})({vec(v)})", f"{q[3]}({vec(v)})", f"(1/{q[3]})({vec([-x for x in v])})"],
             f"|a| = √({q[0]}² + {q[1]}² + {q[2]}²) = {q[3]}. The unit vector is a/|a| = {ans}.")


@family(M, C, "Three Dimensional Geometry", "Direction cosines and angles between lines", "medium", n=1000)
def m12_3d(r):
    t = r.int(1, 4)
    q = list(r.pick(QUADS))
    v = r.mix([q[0] * r.pick([1, -1]), q[1] * r.pick([1, -1]), q[2] * r.pick([1, -1])])
    dc = lambda w, d: "(" + ", ".join(fr(F(x, d)) for x in w) + ")"            # noqa: E731
    if t == 1:
        return Q(f"Find the direction cosines of a line whose direction ratios are {nf(v[0])}, {nf(v[1])}, {nf(v[2])}.", dc(v, q[3]), "",
                 [dc(v, q[3] ** 2), dc(v, q[0] + q[1] + q[2]), dc([abs(x) for x in v], q[3]) if any(x < 0 for x in v) else dc([-x for x in v], q[3] + 1), dc([v[1], v[0], v[2]], q[3]) if v[0] != v[1] else dc(v, q[3] + 2)],
                 f"√({q[0]}² + {q[1]}² + {q[2]}²) = {q[3]}. Dividing each direction ratio by {q[3]} gives the direction cosines {dc(v, q[3])}.")
    if t == 2:
        A = [r.int(-6, 6) for _ in range(3)]
        B = [A[i] + v[i] for i in range(3)]
        return Q(f"Find the direction cosines of the line joining the points ({nf(A[0])}, {nf(A[1])}, {nf(A[2])}) and ({nf(B[0])}, {nf(B[1])}, {nf(B[2])}).", dc(v, q[3]), "",
                 [dc(v, q[3] ** 2), dc([-x for x in v], q[3] + 1), dc(v, q[0] + q[1] + q[2]), dc([v[2], v[1], v[0]], q[3]) if v[0] != v[2] else dc(v, q[3] + 2)],
                 f"The direction ratios are {nf(v[0])}, {nf(v[1])}, {nf(v[2])}, and the length of the segment is {q[3]}. The direction cosines are {dc(v, q[3])}.")
    if t == 3:
        q2 = list(r.pick(QUADS))
        w = r.mix([q2[0] * r.pick([1, -1]), q2[1] * r.pick([1, -1]), q2[2] * r.pick([1, -1])])
        d = sum(x * y for x, y in zip(v, w))
        c = F(abs(d), q[3] * q2[3])
        need(0 < c < 1)
        return Q(f"Two lines have direction ratios {nf(v[0])}, {nf(v[1])}, {nf(v[2])} and {nf(w[0])}, {nf(w[1])}, {nf(w[2])}. If θ is the acute angle between them, find cos θ.", c, "",
                 [1 - c, F(abs(d), q[3] + q2[3]) if F(abs(d), q[3] + q2[3]) < 1 else c / 2, c / 2 if c / 2 != 1 - c else c / 3],
                 f"cos θ = |a₁a₂ + b₁b₂ + c₁c₂|/(√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²)) = {abs(d)}/({q[3]} × {q2[3]}) = {fr(c)}.", frac=True)
    a = [r.int(-6, 6) for _ in range(3)]
    i = r.int(0, 2)
    b = [r.int(-6, 6) for _ in range(3)]
    need(a[i] != 0 and all(a) and all(b[j] for j in range(3) if j != i))
    rest = sum(a[j] * b[j] for j in range(3) if j != i)
    need(rest % a[i] == 0)
    lam = -rest // a[i]
    shown = ", ".join("λ" if j == i else nf(b[j]) for j in range(3))
    return Q(f"Two lines have direction ratios {nf(a[0])}, {nf(a[1])}, {nf(a[2])} and {shown}. For what value of λ are the lines perpendicular?", lam, "", [-lam if lam else 2, lam + 1, lam - 2],
             f"The lines are perpendicular when a₁a₂ + b₁b₂ + c₁c₂ = 0: " + " + ".join(f"({nf(a[j])})(λ)" if j == i else f"({nf(a[j])})({nf(b[j])})" for j in range(3))
             + f" = 0, i.e. {tm(a[i], 'λ')} {sgn(rest)} = 0, so λ = {nf(lam)}.")


@family(M, C, "Linear Programming", "Graphical method", "medium", n=700)
def m12_lpp(r):
    p, q, s = r.int(6, 16), r.int(3, 10), r.int(3, 10)
    a, b = r.int(1, 9), r.int(1, 9)
    need(q < p and s < p and q + s > p and a != b)
    V = [(0, 0), (q, 0), (q, p - q), (p - s, s), (0, s)]
    Z = [a * x + b * y for x, y in V]
    need(sorted(Z)[-1] != sorted(Z)[-2])
    best = V[Z.index(max(Z))]
    f = fig.Fig(300, 270, pad=34).fit([(-0.6, -0.6), (p * 1.05, p * 1.05)])
    f.path(V)
    f.arrow((-0.4, 0), (p * 1.05, 0))
    f.arrow((0, -0.4), (0, p * 1.05))
    f.seg((p, 0), (0, p), dash=True, color=fig.GREY, w=1.2)
    f.seg((q, 0), (q, p * 0.95), dash=True, color=fig.GREY, w=1.2)
    f.seg((0, s), (p * 0.95, s), dash=True, color=fig.GREY, w=1.2)
    g = fig.centroid(V)
    for name, pt in zip("OABCD", V):
        f.dot(pt, 2.8, color=fig.BLUE)
        f.away(pt, g, name, d=13, size=12, bold=True)
    f.text((p * 1.05, 0), "x", dy=13, size=12)
    f.text((0, p * 1.05), "y", dx=-10, size=12)
    cons = f"x + y ≤ {p}, x ≤ {q}, y ≤ {s}, x ≥ 0, y ≥ 0"
    corner = "; ".join(f"{n}{P(pt)}" for n, pt in zip("OABCD", V))
    alt = f"The feasible region OABCD in the first quadrant, bounded by the axes and the lines x = {q}, y = {s} and x + y = {p}."
    work = "The corner points of the feasible region are " + corner + ". The values of Z there are " + ", ".join(str(z) for z in Z) + "."
    if r.chance():
        return Q(f"Maximise Z = {tm(a, 'x')} + {tm(b, 'y')} subject to the constraints {cons}. The feasible region is shown in the figure. Find the maximum value of Z.", max(Z), "",
                 [z for z in sorted(set(Z), reverse=True) if z != max(Z)][:2] + [a * p if a > b else b * p, max(Z) + a],
                 f"{work} The greatest of these is {max(Z)}.", fig=f.svg(), alt=alt)
    return Q(f"Maximise Z = {tm(a, 'x')} + {tm(b, 'y')} subject to the constraints {cons}. The feasible region is shown in the figure. At which point is Z maximum?", P(best), "",
             [P(pt) for pt in V if pt != best and pt != (0, 0)] + [P((p, 0))], f"{work} The greatest value, {max(Z)}, occurs at {P(best)}.", fig=f.svg(), alt=alt)


# ----------------------------------------------------------------------------- probability
@family(M, C, "Probability", "Conditional probability and independent events", "medium", n=1200)
def m12_conditional(r):
    t = r.int(1, 5)
    if t == 1:
        pb, pab = r.int(2, 9), None
        pab = r.int(1, pb - 1)
        A_given = F(pab, pb)
        return Q(f"If P(B) = {nf(F(pb, 10))} and P(A ∩ B) = {nf(F(pab, 10))}, find P(A | B).", A_given, "", [F(pab * pb, 100), F(pb, 10) - F(pab, 10), F(pb, pab) / 10 if F(pb, pab) / 10 < 1 else F(1, 2)],
                 f"P(A | B) = P(A ∩ B)/P(B) = {nf(F(pab, 10))}/{nf(F(pb, 10))} = {fr(A_given)}.", frac=True)
    if t == 2:
        pa, pb = F(r.int(1, 9), 10), F(r.int(1, 9), 10)
        ask, v, work = r.pick([("P(A ∩ B)", pa * pb, f"P(A) × P(B) = {nf(pa)} × {nf(pb)}"), ("P(A ∪ B)", pa + pb - pa * pb, f"P(A) + P(B) − P(A)P(B) = {nf(pa)} + {nf(pb)} − {nf(pa * pb)}"),
                               ("P(neither A nor B)", (1 - pa) * (1 - pb), f"(1 − {nf(pa)})(1 − {nf(pb)})")])
        return Q(f"A and B are independent events with P(A) = {nf(pa)} and P(B) = {nf(pb)}. Find {ask}.", v, "", [pa + pb if pa + pb < 1 and pa + pb != v else 1 - v, abs(pa - pb) or v / 2, 1 - pa * pb if 1 - pa * pb != v else pa * pb],
                 f"For independent events {ask} = {work} = {nf(v)}.")
    if t == 3:
        s = r.int(4, 10)
        ev, ok = r.pick([(f"the sum of the numbers is {s}", lambda d: d[0] + d[1] == s), ("the two numbers are equal", lambda d: d[0] == d[1]), (f"the sum of the numbers is more than {s}", lambda d: d[0] + d[1] > s)])
        gv, g = r.pick([("the first die shows an even number", lambda d: d[0] % 2 == 0), ("the first die shows a number greater than 3", lambda d: d[0] > 3), ("at least one die shows 6", lambda d: 6 in d),
                        ("the two numbers are different", lambda d: d[0] != d[1]), ("the sum of the numbers is even", lambda d: (d[0] + d[1]) % 2 == 0)])
        nb, nab = sum(1 for d in DICE if g(d)), sum(1 for d in DICE if g(d) and ok(d))
        need(0 < nab < nb)
        return Q(f"Two dice are thrown. Find the probability that {ev}, given that {gv}.", F(nab, nb), "", [F(nab, 36), F(sum(1 for d in DICE if ok(d)), 36), F(nab + 1, nb)],
                 f"The condition is satisfied by {nb} of the 36 outcomes, and {nab} of these also satisfy the required event. Probability = {nab}/{nb} = {fr(F(nab, nb))}.", frac=True)
    if t == 4:
        name, k1, k2 = r.pick([("both are aces", 4, 3), ("both are kings", 4, 3), ("both are hearts", 13, 12), ("both are red", 26, 25), ("both are face cards", 12, 11), ("both are spades", 13, 12)])
        v = F(k1 * k2, 52 * 51)
        return Q(f"Two cards are drawn one after the other, without replacement, from a well-shuffled pack of 52 cards. Find the probability that {name}.", v, "", [F(k1 * k1, 52 * 52), F(k1, 52), F(k1 * k2, 52 * 52)],
                 f"P(first) = {k1}/52 and, given that, P(second) = {k2}/51. Probability = ({k1}/52) × ({k2}/51) = {fr(v)}.", frac=True)
    red, blue = r.int(2, 9), r.int(2, 9)
    first, second = r.pick([("red", "red"), ("red", "blue"), ("blue", "red"), ("blue", "blue")])
    n1 = red if first == "red" else blue
    n2 = (red if second == "red" else blue) - (1 if first == second else 0)
    v = F(n1 * n2, (red + blue) * (red + blue - 1))
    what = f"both are {first}" if first == second else f"the first is {first} and the second is {second}"
    return Q(f"A bag contains {red} red and {blue} blue balls. Two balls are drawn one after the other without replacement. Find the probability that {what}.",
             v, "", [F(n1 * (red if second == "red" else blue), (red + blue) ** 2), F(n1, red + blue), v * 2 if v * 2 < 1 else v / 2],
             f"P(first is {first}) = {n1}/{red + blue}; then P(second is {second}) = {n2}/{red + blue - 1}. Probability = {fr(v)}.", frac=True)


@family(M, C, "Probability", "Total probability and Bayes' theorem", "hard", n=800)
def m12_bayes(r):
    if r.chance():
        r1, b1, r2, b2 = r.int(1, 8), r.int(1, 8), r.int(1, 8), r.int(1, 8)
        need((r1, b1) != (r2, b2))
        p1, p2 = F(r1, r1 + b1), F(r2, r2 + b2)
        tot = (p1 + p2) / 2
        base = f"Bag I contains {r1} red and {b1} black balls and Bag II contains {r2} red and {b2} black balls. One of the bags is chosen at random and a ball is drawn from it. "
        if r.chance():
            return Q(base + "Find the probability that the ball is red.", tot, "", [F(r1 + r2, r1 + b1 + r2 + b2) if F(r1 + r2, r1 + b1 + r2 + b2) != tot else tot / 2, p1 * p2, p1 + p2 if p1 + p2 < 1 else 1 - tot],
                     f"P(red) = ½ × {fr(p1)} + ½ × {fr(p2)} = {fr(tot)}.", frac=True)
        v = (p1 / 2) / tot
        return Q(base + "The ball is found to be red. Find the probability that it was drawn from Bag I.", v, "", [1 - v, p1, F(r1, r1 + r2) if F(r1, r1 + r2) != v else F(1, 2)],
                 f"P(red) = ½ × {fr(p1)} + ½ × {fr(p2)} = {fr(tot)}. By Bayes' theorem, P(Bag I | red) = (½ × {fr(p1)}) ÷ {fr(tot)} = {fr(v)}.", frac=True)
    a, d1, d2 = r.pick([20, 25, 30, 40, 50, 60, 70, 75, 80]), r.int(1, 9), r.int(1, 9)
    need(d1 != d2)
    pa, pb = F(a, 100), F(100 - a, 100)
    tot = pa * d1 / 100 + pb * d2 / 100
    what = r.pick(["bolts", "bulbs", "items", "bicycles", "toys"])
    base = f"In a factory, machine A makes {a}% of the {what} and machine B makes the rest. {d1}% of the output of A and {d2}% of the output of B is defective. One of the {what} is picked at random. "
    if r.chance():
        return Q(base + "Find the probability that it is defective.", tot, "", [F(d1 + d2, 200), F(d1 + d2, 100), tot * 2],
                 f"P(defective) = {nf(pa)} × {nf(F(d1, 100))} + {nf(pb)} × {nf(F(d2, 100))} = {nf(tot)}.")
    v = (pa * d1 / 100) / tot
    return Q(base + "It is found to be defective. Find the probability that it was made by machine A.", v, "", [1 - v, pa, F(d1, d1 + d2) if F(d1, d1 + d2) != v else F(1, 2)],
             f"P(defective) = {nf(pa)} × {nf(F(d1, 100))} + {nf(pb)} × {nf(F(d2, 100))} = {nf(tot)}. By Bayes' theorem, P(A | defective) = ({nf(pa)} × {nf(F(d1, 100))})/{nf(tot)} = {fr(v)}.", frac=True)


@family(M, C, "Probability", "Random variables and the binomial distribution", "medium", n=900)
def m12_distribution(r):
    t = r.int(1, 4)
    if t == 1:
        ws = [r.int(1, 5) for _ in range(r.int(3, 5))]
        xs = list(range(len(ws))) if r.chance() else list(range(1, len(ws) + 1))
        tot = sum(ws)
        table = ", ".join(f"P(X = {x}) = {'k' if w == 1 else str(w) + 'k'}" for x, w in zip(xs, ws))
        if r.chance():
            return Q(f"A random variable X has the probability distribution {table}. Find the value of k.", F(1, tot), "", [F(1, tot + 1), F(1, len(ws)) if len(ws) != tot else F(1, tot + 2), F(2, tot) if tot > 2 else F(1, 6)],
                     f"The probabilities must add up to 1: {tot}k = 1, so k = 1/{tot}.", frac=True)
        mean = F(sum(x * w for x, w in zip(xs, ws)), tot)
        return Q(f"A random variable X has the probability distribution {table}. Find the mean of X.", mean, "", [F(sum(xs), len(xs)) if F(sum(xs), len(xs)) != mean else mean + 1, mean * 2, F(sum(x * w for x, w in zip(xs, ws)), tot + 1)],
                 f"{tot}k = 1 gives k = 1/{tot}. Mean = Σ x P(x) = {sum(x * w for x, w in zip(xs, ws))}k = {fr(mean)}.", frac=True)
    n, (pn, pd), k = r.int(3, 6), r.pick([(1, 2), (1, 3), (1, 4), (2, 3), (1, 6), (1, 5), (3, 4)]), r.int(1, 3)
    p = F(pn, pd)
    story = {F(1, 2): f"A fair coin is tossed {n} times. Find the probability of getting exactly {k} head{'s' if k != 1 else ''}",
             F(1, 6): f"A die is thrown {n} times. Find the probability of getting a six exactly {k} time{'s' if k != 1 else ''}"}.get(
        p, f"The probability that a shooter hits a target is {fr(p)}. If he fires {n} times, find the probability that he hits the target exactly {k} time{'s' if k != 1 else ''}")
    if t == 2:
        v = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
        return Q(story + ".", v, "", [p ** k * (1 - p) ** (n - k) if math.comb(n, k) > 1 else v / 2, math.comb(n, k) * p ** (n - k) * (1 - p) ** k if p != F(1, 2) and n != 2 * k else 1 - v, F(k, n) if 0 < F(k, n) < 1 and F(k, n) != v else v / 3],
                 f"P(X = {k}) = C({n}, {k}) ({fr(p)}){sup(k)} ({fr(1 - p)}){sup(n - k)} = {fr(v)}.", frac=True)
    n2 = r.int(2, 40) * pd
    mean, var = n2 * p, n2 * p * (1 - p)
    if t == 3:
        if r.chance():
            return Q(f"A binomial distribution has n = {n2} and p = {fr(p)}. Find its mean.", mean, "", [var if var != mean else mean + 1, n2 * (1 - p) if n2 * (1 - p) != mean else mean * 2, mean + 1], f"Mean = np = {n2} × {fr(p)} = {nf(mean)}.")
        fq = var.denominator not in (1, 2, 4, 5)
        return Q(f"A binomial distribution has n = {n2} and p = {fr(p)}. Find its variance.", var, "", [mean, n2 * p * p, var * 2], f"Variance = npq = {n2} × {fr(p)} × {fr(1 - p)} = {fr(var) if fq else nf(var)}.", frac=fq)
    return Q(f"The mean of a binomial distribution is {nf(mean)} and its variance is {fr(var)}. Find the number of trials n.", n2, "", [n2 + pd, n2 - pd if n2 > pd else n2 * 2, int(mean) if mean.denominator == 1 and mean != n2 else n2 + 1],
             f"q = variance/mean = {fr(var / mean)}, so p = {fr(p)}. Then n = mean/p = {nf(mean)}/({fr(p)}) = {n2}.", level="hard")
