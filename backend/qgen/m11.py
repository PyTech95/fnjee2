"""Mathematics, Class 11 — sets, functions, trigonometry, complex numbers, counting, binomial theorem, series, calculus, statistics, probability."""
import itertools
import math
from collections import Counter

from .core import Fraction as F
from .core import Q, family, fr, need, nf, ordinal, pi, poly, sgn, sup, tm
from .m9g import triple

M, C = "Mathematics", 11


def cx(a, b) -> str:
    """a + bi as printed: 3 + 4i, 3 − i, −2i, 5."""
    a, b = F(a), F(b)
    if b == 0:
        return fr(a)
    im = ("" if abs(b) == 1 else fr(abs(b))) + "i" if b.denominator == 1 else f"({fr(abs(b))})i"
    if a == 0:
        return ("−" if b < 0 else "") + im
    return f"{fr(a)} {'−' if b < 0 else '+'} {im}"


def setstr(s) -> str:
    return "{" + ", ".join(str(x) for x in sorted(s)) + "}"


# ----------------------------------------------------------------------------- sets, relations and functions
@family(M, C, "Sets", "Operations on sets", "easy", n=1100)
def m11_sets(r):
    t = r.int(1, 5)
    if t == 1:
        a, b, c = r.int(8, 60), r.int(8, 60), r.int(2, 30)
        need(c < min(a, b))
        u = a + b - c
        ask = r.int(1, 3)
        if ask == 1:
            return Q(f"If n(A) = {a}, n(B) = {b} and n(A ∩ B) = {c}, find n(A ∪ B).", u, "", [a + b, a + b + c, u - c], f"n(A ∪ B) = n(A) + n(B) − n(A ∩ B) = {a} + {b} − {c} = {u}.")
        if ask == 2:
            return Q(f"If n(A) = {a}, n(B) = {b} and n(A ∪ B) = {u}, find n(A ∩ B).", c, "", [u - a, a + b, c + 2], f"n(A ∩ B) = n(A) + n(B) − n(A ∪ B) = {a} + {b} − {u} = {c}.")
        return Q(f"If n(A) = {a}, n(B) = {b} and n(A ∩ B) = {c}, find n(A − B).", a - c, "", [a - b if a > b else b - c, a + b - c, a], f"n(A − B) = n(A) − n(A ∩ B) = {a} − {c} = {a - c}.")
    if t == 2:
        N, a, b, c = r.int(30, 200, 5), r.int(10, 120), r.int(10, 120), r.int(3, 60)
        need(c < min(a, b) and a + b - c < N)
        x, y, grp = r.pick([("tea", "coffee", "people"), ("cricket", "football", "students"), ("Hindi", "English", "people"), ("Mathematics", "Science", "students"),
                            ("apples", "oranges", "people"), ("music", "painting", "students"), ("tennis", "badminton", "members of a club")])
        verb = "read newspapers in" if x == "Hindi" else "play" if x in ("cricket", "tennis") else "have opted for" if x == "Mathematics" else "like"
        if r.chance():
            return Q(f"In a group of {N} {grp}, {a} {verb} {x}, {b} {verb} {y} and {c} {verb} both. How many {verb} neither?", N - (a + b - c), "", [N - a - b + 2 * c, a + b - c, N - a - b if N > a + b else c],
                     f"Number who {verb} at least one = {a} + {b} − {c} = {a + b - c}. Number who {verb} neither = {N} − {a + b - c} = {N - (a + b - c)}.")
        return Q(f"In a group of {N} {grp}, {a} {verb} {x}, {b} {verb} {y} and {c} {verb} both. How many {verb} {x} only?", a - c, "", [a, a + b - c, b - c if b != a else a - c + 3],
                 f"Those who {verb} {x} only = n({x}) − n(both) = {a} − {c} = {a - c}.")
    if t == 3:
        n = r.int(2, 11)
        kind, v, why = r.pick([("subsets", 2 ** n, f"2{sup(n)}"), ("proper subsets", 2 ** n - 1, f"2{sup(n)} − 1"), ("non-empty subsets", 2 ** n - 1, f"2{sup(n)} − 1"),
                               ("elements in its power set", 2 ** n, f"2{sup(n)}")])
        q = f"A set has {n} elements. How many {kind} does it have?" if "elements" not in kind else f"A set A has {n} elements. How many elements are there in the power set of A?"
        return Q(q, v, "", [2 * n, n * n if n * n != v else v + 2, 2 ** n if v != 2 ** n else 2 ** n - 1, 2 ** (n - 1)], f"A set with n elements has 2ⁿ subsets. The required number = {why} = {v}.")
    if t == 4:
        U = list(range(1, 13))
        A, B = set(r.some(U, r.int(3, 7))), set(r.some(U, r.int(3, 7)))
        op, S, sym = r.pick([("A ∪ B", A | B, "union"), ("A ∩ B", A & B, "intersection"), ("A − B", A - B, "difference"), ("(A − B) ∪ (B − A)", A ^ B, "symmetric difference")])
        need(len(A & B) >= 1 and A != B)
        return Q(f"If A = {setstr(A)} and B = {setstr(B)}, find the number of elements in {op}.", len(S), "", [len(A) + len(B), len(A | B) if S != A | B else len(A & B), len(A - B) if S != A - B else len(B - A) + 1, len(S) + 1],
                 f"{op} = {setstr(S) if S else 'φ'}, which has {len(S)} element{'s' if len(S) != 1 else ''}.")
    a, b, c = r.int(15, 60), r.int(15, 60), r.int(15, 60)
    ab, bc, ca, abc = r.int(3, 14), r.int(3, 14), r.int(3, 14), r.int(1, 2)
    need(abc < min(ab, bc, ca) and a >= ab + ca - abc and b >= ab + bc - abc and c >= bc + ca - abc)
    u = a + b + c - ab - bc - ca + abc
    return Q(f"For three sets A, B and C: n(A) = {a}, n(B) = {b}, n(C) = {c}, n(A ∩ B) = {ab}, n(B ∩ C) = {bc}, n(A ∩ C) = {ca} and n(A ∩ B ∩ C) = {abc}. Find n(A ∪ B ∪ C).",
             u, "", [a + b + c - ab - bc - ca, a + b + c, u - 2 * abc],
             f"n(A ∪ B ∪ C) = {a} + {b} + {c} − {ab} − {bc} − {ca} + {abc} = {u}.", level="medium")


@family(M, C, "Relations and Functions", "Cartesian products, relations and functions", "medium", n=900)
def m11_relations(r):
    t = r.int(1, 6)
    m, n = r.int(2, 5), r.int(2, 5)
    if t == 1:
        return Q(f"If n(A) = {m} and n(B) = {n}, how many relations are there from A to B?", f"2{sup(m * n)}", "", [f"2{sup(m + n)}", f"{m * n}", f"{m * n}²", f"2{sup(m * n - 1)}", f"{n}{sup(m)}"],
                 f"A × B has {m} × {n} = {m * n} elements, and every subset of A × B is a relation. Number of relations = 2{sup(m * n)}.")
    if t == 2:
        return Q(f"Set A has {m} elements and set B has {n} elements. How many functions can be defined from A to B?", n ** m, "", [m ** n if m ** n != n ** m else m * n, m * n, 2 ** (m * n) if m * n < 14 else m + n],
                 f"Each of the {m} elements of A can be mapped to any of the {n} elements of B: {n}{sup(m)} = {n ** m} functions.")
    if t == 3:
        need(n >= m)
        v = math.perm(n, m)
        return Q(f"Set A has {m} elements and set B has {n} elements. How many one-one functions can be defined from A to B?", v, "", [n ** m, math.comb(n, m) if math.comb(n, m) != v else v + n, math.factorial(m) if math.factorial(m) != v else v * 2],
                 f"The images of the {m} elements of A must all be different: {' × '.join(str(n - i) for i in range(m))} = {v}.")
    a, b, c, k = r.int(1, 5), r.int(-9, 9), r.int(-9, 9), r.int(-5, 6)
    if t == 4:
        f = poly([a, b, c])
        v = a * k * k + b * k + c
        need(b != 0)
        return Q(f"If f(x) = {f}, find f({nf(k)}).", v, "", [a * k * k - b * k + c, v + 2 * abs(b * k) + 1, a * k + b * k + c if a * k + b * k + c != v else v - 3],
                 f"f({nf(k)}) = {a if a != 1 else ''}({nf(k)})² {sgn(b)}({nf(k)}) {sgn(c) if c else ''} = {nf(v)}." .replace(" .", "."))
    p, q = r.int(1, 6), r.int(-9, 9)
    c2, d2 = r.int(1, 6), r.int(-9, 9)
    need(q != 0 and d2 != 0)
    if t == 5:
        v = c2 * (p * k + q) + d2
        return Q(f"If f(x) = {poly([p, q])} and g(x) = {poly([c2, d2])}, find g(f({nf(k)})).", v, "", [p * (c2 * k + d2) + q if p * (c2 * k + d2) + q != v else v + 1, (p * k + q) * (c2 * k + d2), v + c2],
                 f"f({nf(k)}) = {nf(p * k + q)}, so g(f({nf(k)})) = g({nf(p * k + q)}) = {nf(v)}.")
    x0 = r.int(-8, 8)
    y0 = p * x0 + q
    return Q(f"A function f is defined by f(x) = {poly([p, q])}. For what value of x is f(x) = {nf(y0)}?", x0, "", [x0 + 1, -x0 if x0 else 2, p * y0 + q],
             f"{poly([p, q])} = {nf(y0)} gives {tm(p, 'x')} = {nf(y0 - q)}, so x = {nf(x0)}.")


# ----------------------------------------------------------------------------- trigonometry
@family(M, C, "Trigonometric Functions", "Radian measure and arc length", "easy", n=450)
def m11_radian(r):
    t = r.int(1, 4)
    d = r.int(1, 71) * 5
    rad = F(d, 180)
    if t == 1:
        return Q(f"Express {d}° in radian measure.", pi(rad), "", [pi(rad * 2), pi(F(d, 360) / 2), pi(F(d, 90) * 2), pi(rad + F(1, 12))], f"{d}° = {d} × π/180 radians = {pi(rad)}.")
    if t == 2:
        need(rad.denominator in (2, 3, 4, 5, 6, 9, 10, 12, 18, 36, 1))
        return Q(f"Express {pi(rad)} radians in degrees.", d, "°", [d * 2, F(d, 2), 180 - d if d != 90 else 45], f"{pi(rad)} radians = {fr(rad)} × 180° = {d}°.")
    if t == 3:
        rr, th = r.pick([3, 6, 9, 12, 15, 18, 24, 30, 36, 45, 60, 90]), r.pick([20, 30, 40, 45, 60, 72, 80, 90, 120, 135, 150])
        l = F(rr * th, 180)
        return Q(f"Find the length of an arc of a circle of radius {rr} cm that subtends an angle of {th}° at the centre.", f"{pi(l)} cm", "",
                 [f"{pi(l * 2)} cm", f"{pi(l / 2)} cm", f"{nf(rr * th)} cm" if False else f"{pi(F(rr * rr * th, 360))} cm", f"{pi(l * 3)} cm"],
                 f"θ = {th}° = {pi(F(th, 180))} radians. Length of arc l = rθ = {rr} × {pi(F(th, 180))} = {pi(l)} cm.")
    l, rr = r.int(2, 60), r.int(2, 40)
    th = F(l, rr)
    need(th.denominator in (1, 2, 4, 5) and th < 6)
    return Q(f"An arc of length {l} cm lies on a circle of radius {rr} cm. Find, in radians, the angle it subtends at the centre.", th, "radians", [F(rr, l), th * 2, l * rr],
             f"θ = l/r = {l}/{rr} = {nf(th)} radians.")


TRIG = {30: {"sin": "1/2", "cos": "√3/2", "tan": "1/√3"}, 45: {"sin": "1/√2", "cos": "1/√2", "tan": "1"}, 60: {"sin": "√3/2", "cos": "1/2", "tan": "√3"}}


def trig_value(fn, deg):
    ref = deg % 180
    ref = ref if ref <= 90 else 180 - ref
    quad = (deg % 360) // 90 + 1
    sign = {"sin": quad in (1, 2), "cos": quad in (1, 4), "tan": quad in (1, 3)}[fn]
    return ("" if sign else "−") + TRIG[ref][fn], ref, quad


@family(M, C, "Trigonometric Functions", "Values of trigonometric functions", "medium", n=800)
def m11_trig(r):
    t = r.int(1, 5)
    if t == 1:
        fn = r.pick(["sin", "cos", "tan"])
        deg = r.pick([120, 135, 150, 210, 225, 240, 300, 315, 330, 390, 405, 420, 480, 495, 510, 570, 585, 600, 660, 675, 690, 750, 765, 780])
        val, ref, quad = trig_value(fn, deg)
        radform = r.chance(0.4)
        arg = f"({pi(F(deg, 180))})" if radform else f" {deg}°"
        allv = ["1/2", "−1/2", "√3/2", "−√3/2", "1/√2", "−1/√2", "1", "−1", "√3", "−√3", "1/√3", "−1/√3"]
        neg = val[1:] if val.startswith("−") else "−" + val
        return Q(f"Find the value of {fn}{arg}.", val, "", [neg] + r.mix([v for v in allv if v not in (val, neg)])[:4],
                 f"{fn}{arg} has the same size as {fn} {ref}° and lies in quadrant {'I II III IV'.split()[quad - 1]}, where {fn} is {'negative' if val.startswith('−') else 'positive'}. Its value is {val}.")
    a, b, c = triple(r, 2, 61)
    quad = r.int(1, 4)
    s, co = (a if quad in (1, 2) else -a), (b if quad in (1, 4) else -b)
    qname = ["first", "second", "third", "fourth"][quad - 1]
    if t == 2:
        given, gv, ask, av = r.pick([("sin x", F(s, c), "cos x", F(co, c)), ("cos x", F(co, c), "sin x", F(s, c)), ("sin x", F(s, c), "tan x", F(s, co)), ("cos x", F(co, c), "tan x", F(s, co)),
                                     ("tan x", F(s, co), "sin x", F(s, c)), ("tan x", F(s, co), "cos x", F(co, c))])
        return Q(f"If {given} = {fr(gv)} and x lies in the {qname} quadrant, find {ask}.", av, "", [-av, F(c, a) if ask != "tan x" else F(co, s), F(a, c) if av != F(a, c) else F(b, c), -F(b, a)], 
                 f"From sin²x + cos²x = 1, the sides of the reference triangle are {a}, {b} and {c}. In the {qname} quadrant sin x = {fr(F(s, c))} and cos x = {fr(F(co, c))}, so {ask} = {fr(av)}.", frac=True)
    if t == 3:
        k = r.int(-9, 9)
        if r.chance():
            return Q(f"Find the maximum value of {a} sin x + {b} cos x{(' ' + sgn(k)) if k else ''}.", c + k, "", [a + b + k, c - k if k else c * 2, a * b + k], 
                     f"The greatest value of a sin x + b cos x is √(a² + b²) = √({a}² + {b}²) = {c}. So the maximum is {c}{(' ' + sgn(k)) if k else ''} = {nf(c + k)}." if k else
                     f"The greatest value of a sin x + b cos x is √(a² + b²) = √({a}² + {b}²) = {c}.")
        return Q(f"Find the minimum value of {a} sin x + {b} cos x{(' ' + sgn(k)) if k else ''}.", -c + k, "", [-(a + b) + k, c + k, -c - k if k else 0],
                 f"The least value of a sin x + b cos x is −√(a² + b²) = −{c}. So the minimum is −{c}{(' ' + sgn(k)) if k else ''} = {nf(-c + k)}." if k else
                 f"The least value of a sin x + b cos x is −√(a² + b²) = −√({a}² + {b}²) = {nf(-c)}.")
    if t == 4:
        sn, cs = F(a, c), F(b, c)
        ask, v, work = r.pick([("sin 2x", 2 * sn * cs, f"sin 2x = 2 sin x cos x = 2 × {fr(sn)} × {fr(cs)}"), ("cos 2x", 1 - 2 * sn * sn, f"cos 2x = 1 − 2 sin²x = 1 − 2 × ({fr(sn)})²"),
                               ("tan 2x", 2 * F(a, b) / (1 - F(a, b) ** 2) if a != b else None, f"tan x = {fr(F(a, b))} and tan 2x = 2 tan x/(1 − tan²x)")])
        need(v is not None)
        return Q(f"If sin x = {fr(sn)} and x is an acute angle, find {ask}.", v, "", [2 * sn if ask == "sin 2x" else -v, sn * cs if sn * cs != v else v / 2, 1 - sn * sn if 1 - sn * sn != v else F(1, 2)], f"cos x = {fr(cs)}. {work} = {fr(v)}.", frac=True)
    p, q = F(1, r.int(2, 7)), F(1, r.int(2, 7))
    plus = r.chance()
    v = (p + q) / (1 - p * q) if plus else (p - q) / (1 + p * q)
    need(p != q)
    return Q(f"If tan A = {fr(p)} and tan B = {fr(q)}, find tan(A {'+' if plus else '−'} B).", v, "", [(p - q) / (1 + p * q) if plus else (p + q) / (1 - p * q), p + q if plus else abs(p - q) + 1, p * q],
             f"tan(A {'+' if plus else '−'} B) = (tan A {'+' if plus else '−'} tan B)/(1 {'−' if plus else '+'} tan A tan B) = ({fr(p)} {'+' if plus else '−'} {fr(q)})/(1 {'−' if plus else '+'} {fr(p * q)}) = {fr(v)}.", frac=True)


# ----------------------------------------------------------------------------- complex numbers and quadratic equations
@family(M, C, "Complex Numbers and Quadratic Equations", "Algebra of complex numbers", "medium", n=1000)
def m11_complex(r):
    t = r.int(1, 6)
    a, b, c, d = r.int(-7, 7), r.int(-7, 7), r.int(-7, 7), r.int(-7, 7)
    if t == 1:
        n = r.int(5, 250)
        v = ["1", "i", "−1", "−i"][n % 4]
        return Q(f"Find the value of i{sup(n)}, where i = √(−1).", v, "", [x for x in ["1", "i", "−1", "−i"] if x != v], f"{n} = 4 × {n // 4} + {n % 4}, and i⁴ = 1, so i{sup(n)} = i{sup(n % 4)} = {v}.")
    need(b != 0 and d != 0 and a != 0 and c != 0)
    if t == 2:
        re, im = a * c - b * d, a * d + b * c
        return Q(f"Express ({cx(a, b)})({cx(c, d)}) in the form a + ib.", cx(re, im), "", [cx(a * c + b * d, im), cx(re, a * d - b * c) if a * d - b * c != im else cx(re, im + 1), cx(a * c, b * d), cx(im, re) if im != re else cx(re + 1, im)],
                 f"({cx(a, b)})({cx(c, d)}) = {nf(a * c)} {sgn(a * d)}i {sgn(b * c)}i {sgn(b * d)}i² = {cx(re, im)}, since i² = −1.")
    if t == 3:
        p, q, h = triple(r, 4, 100)
        p, q = p * r.pick([1, -1]), q * r.pick([1, -1])
        return Q(f"Find the modulus of the complex number {cx(p, q)}.", h, "", [abs(p) + abs(q), abs(abs(p) - abs(q)) or h + 1, h * h], f"|z| = √({nf(abs(p))}² + {nf(abs(q))}²) = √{h * h} = {h}.")
    if t == 4:
        den = c * c + d * d
        need(den in (2, 5, 10, 13, 25, 17, 26, 29, 4, 8, 20, 50))
        re, im = F(a * c + b * d, den), F(b * c - a * d, den)
        return Q(f"Express ({cx(a, b)})/({cx(c, d)}) in the form a + ib.", cx(re, im), "", [cx(re, -im) if im else cx(re, 1), cx(F(a * c - b * d, den), F(b * c + a * d, den)), cx(im, re) if im != re else cx(re + 1, im), cx(re * den, im * den) if den != 1 else cx(re, im + 1)],
                 f"Multiply the numerator and the denominator by {cx(c, -d)}: ({cx(a, b)})({cx(c, -d)})/({nf(c * c)} + {nf(d * d)}) = ({cx(a * c + b * d, b * c - a * d)})/{den} = {cx(re, im)}.")
    if t == 5:
        return Q(f"If z = {cx(a, b)}, find the value of z z̄, where z̄ is the conjugate of z.", a * a + b * b, "", [a * a - b * b, (a + b) ** 2 if (a + b) ** 2 != a * a + b * b else 2 * a * a, abs(2 * a * b)],
                 f"z z̄ = ({cx(a, b)})({cx(a, -b)}) = {nf(a * a)} + {nf(b * b)} = {a * a + b * b}.")
    n, z = r.int(2, 12), complex(1, r.pick([1, -1]))
    w = z ** n
    return Q(f"Simplify ({cx(1, z.imag)}){sup(n)}.", cx(round(w.real), round(w.imag)), "", [cx(round(w.imag), round(w.real)) if round(w.real) != round(w.imag) else cx(round(w.real) * 2, 0), cx(-round(w.real), -round(w.imag)),
                                                                                           cx(2 ** n, 0), cx(round(w.real) * 2, round(w.imag) * 2), cx(0, 2 ** (n // 2)) if round(w.real) else cx(2 ** (n // 2), 0)],
             f"({cx(1, z.imag)})² = {cx(0, 2 * z.imag)}. Raising this to the required power gives ({cx(1, z.imag)}){sup(n)} = {cx(round(w.real), round(w.imag))}.")


@family(M, C, "Complex Numbers and Quadratic Equations", "Quadratic equations", "medium", n=800)
def m11_quadratic(r):
    t = r.int(1, 4)
    if t == 1:
        m, n = r.int(-6, 6), r.int(1, 7)
        eq = poly([1, -2 * m, m * m + n * n])
        ans = f"{nf(m)} ± {'' if n == 1 else n}i" if m else f"± {'' if n == 1 else n}i"
        return Q(f"Solve the equation {eq} = 0.", ans, "", [f"{nf(-m)} ± {'' if n == 1 else n}i" if m else f"± {n + 1}i", f"{nf(m)} ± {n * n}i" if n > 1 else f"{nf(m)} ± 2i", f"{nf(m)} ± {n}", f"{nf(n)} ± {abs(m) or 2}i"],
                 f"D = {nf(4 * m * m)} − 4 × {m * m + n * n} = {nf(-4 * n * n)}. So x = ({nf(2 * m)} ± √({nf(-4 * n * n)}))/2 = ({nf(2 * m)} ± {2 * n}i)/2, i.e. x = {ans}.")
    r1, r2, a = r.int(-7, 8), r.int(-7, 8), r.pick([1, 1, 2, 3])
    need(r1 != r2 and r1 != 0 and r2 != 0 and r1 + r2 != 0)
    eq = poly([a, -a * (r1 + r2), a * r1 * r2])
    S, Pp = r1 + r2, r1 * r2
    if t == 2:
        v = S * S - 2 * Pp
        return Q(f"If α and β are the roots of the equation {eq} = 0, find the value of α² + β².", v, "", [S * S, S * S + 2 * Pp, v + 2 * abs(Pp)],
                 f"α + β = {nf(S)} and αβ = {nf(Pp)}. α² + β² = (α + β)² − 2αβ = {nf(S * S)} − 2({nf(Pp)}) = {nf(v)}.")
    if t == 3:
        v = F(S, Pp)
        return Q(f"If α and β are the roots of the equation {eq} = 0, find the value of 1/α + 1/β.", v, "", [F(Pp, S), -v, F(1, Pp) if F(1, Pp) != v else F(2, Pp)],
                 f"α + β = {nf(S)} and αβ = {nf(Pp)}. 1/α + 1/β = (α + β)/αβ = {fr(v)}.", frac=True)
    v = S ** 3 - 3 * Pp * S
    return Q(f"If α and β are the roots of the equation {eq} = 0, find the value of α³ + β³.", v, "", [S ** 3, S ** 3 + 3 * Pp * S, S ** 3 - 3 * Pp],
             f"α + β = {nf(S)} and αβ = {nf(Pp)}. α³ + β³ = (α + β)³ − 3αβ(α + β) = {nf(S ** 3)} − 3({nf(Pp)})({nf(S)}) = {nf(v)}.")


# ----------------------------------------------------------------------------- permutations and combinations
WORDS = ["APPLE", "BANANA", "LETTER", "SUCCESS", "COMMITTEE", "ALLAHABAD", "INDIA", "DELHI", "MUMBAI", "CHENNAI", "KOLKATA", "ASSAM", "PATNA", "BHOPAL", "KANPUR", "JAIPUR",
         "NAGPUR", "RANCHI", "AGRA", "PUNE", "LUCKNOW", "BALLOON", "COFFEE", "SCHOOL", "COLLEGE", "PENCIL", "BOTTLE", "MIRROR", "MONDAY", "FRIDAY", "TRIANGLE", "DAUGHTER",
         "EQUATION", "ORANGE", "MANGO", "FLOWER", "GARDEN", "BUTTER", "RABBIT", "SUMMER", "WINTER", "PEPPER", "TOMATO", "POTATO", "CARROT", "MADRAS", "KERALA", "ODISHA",
         "PUNJAB", "GUJARAT", "MYSORE", "SURAT", "INDORE", "NASIK", "SHIMLA", "KOCHI", "MATHS", "ALGEBRA", "PHYSICS", "BIOLOGY", "NUMBER", "MIDDLE", "LITTLE", "PUZZLE"]
VOWELS = set("AEIOU")


def arrangements(w):
    n = math.factorial(len(w))
    for c in Counter(w).values():
        n //= math.factorial(c)
    return n


def vowels_together(w):
    v = "".join(c for c in w if c in VOWELS)
    k = "".join(c for c in w if c not in VOWELS)
    outer = math.factorial(len(k) + 1)
    for c in Counter(k).values():
        outer //= math.factorial(c)
    return outer * arrangements(v)


for _w in ("INDIA", "APPLE", "ORANGE", "MUMBAI"):
    _perms = set(itertools.permutations(_w))
    _nv = sum(1 for c in _w if c in VOWELS)
    assert len(_perms) == arrangements(_w)
    assert sum(1 for p in _perms if any(all(ch in VOWELS for ch in p[i:i + _nv]) for i in range(len(p) - _nv + 1))) == vowels_together(_w), _w


@family(M, C, "Permutations and Combinations", "Permutations", "medium", n=1000)
def m11_permutation(r):
    t = r.int(1, 6)
    if t == 1:
        n, k = r.int(4, 12), r.int(2, 5)
        need(k <= n)
        v = math.perm(n, k)
        return Q(f"Find the value of {sup(n)}P{str(k).translate(str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉'))}.", v, "", [math.comb(n, k), n ** k, v // k if v // k != math.comb(n, k) else v * 2],
                 f"The number of permutations of n things taken r at a time is n!/(n − r)! = {' × '.join(str(n - i) for i in range(k))} = {v}.")
    if t == 2:
        w = r.pick(WORDS)
        v = arrangements(w)
        rep = ", ".join(f"{c} occurs {k} times" for c, k in Counter(w).items() if k > 1)
        return Q(f"In how many different ways can the letters of the word {w} be arranged?", v, "", [math.factorial(len(w)) if rep else math.factorial(len(w) - 1), v // 2 if v % 2 == 0 else v * 2, v * 2, math.factorial(len(w) - 1) * 2],
                 (f"The word has {len(w)} letters, of which {rep}. Number of arrangements = {len(w)}!/({' × '.join(str(k) + '!' for k in Counter(w).values() if k > 1)}) = {v}." if rep else
                  f"The word has {len(w)} different letters, so the number of arrangements = {len(w)}! = {v}."))
    if t == 3:
        w = r.pick([x for x in WORDS if 2 <= sum(c in VOWELS for c in x) <= 4 and len(x) <= 9])
        v = vowels_together(w)
        nv = sum(c in VOWELS for c in w)
        return Q(f"In how many ways can the letters of the word {w} be arranged so that the vowels always come together?", v, "", [arrangements(w), arrangements(w) - v, v // 2 if v % 2 == 0 else v * 3, v * 2],
                 f"Treat the {nv} vowels as one block. The block and the {len(w) - nv} consonants can be arranged among themselves, and the vowels can be arranged inside the block. "
                 f"Allowing for repeated letters, the number of ways = {v}.")
    if t == 4:
        digits, k = sorted(r.some(range(0, 10), r.int(4, 6))), r.int(3, 4)
        rep, cond = r.chance(0.3), r.pick(["", "even", "odd", "divisible by 5"])
        need(any(d % 2 == 0 for d in digits) and any(d % 2 for d in digits) and (cond != "divisible by 5" or 5 in digits or 0 in digits))
        tuples = itertools.product(digits, repeat=k) if rep else itertools.permutations(digits, k)
        ok = {"": lambda x: True, "even": lambda x: x[-1] % 2 == 0, "odd": lambda x: x[-1] % 2 == 1, "divisible by 5": lambda x: x[-1] in (0, 5)}[cond]
        v = sum(1 for x in tuples if x[0] != 0 and ok(x))
        need(v >= 6)
        dl = ", ".join(str(d) for d in digits[:-1]) + f" and {digits[-1]}"
        total, how = digit_count(digits, k, rep, cond)
        assert total == v, (digits, k, rep, cond, total, v)
        kind = f"{k}-digit numbers divisible by 5" if cond == "divisible by 5" else f"{k}-digit {cond + ' ' if cond else ''}numbers"
        return Q(f"How many {kind} can be formed from the digits {dl}, if {'repetition of digits is allowed' if rep else 'no digit is repeated'}?",
                 v, "", [len(digits) ** k if not rep else math.perm(len(digits), k), v + len(digits), v * 2, v // 2], how)
    n = r.int(4, 9)
    if t == 5:
        tog = r.chance()
        v = 2 * math.factorial(n - 1) if tog else math.factorial(n) - 2 * math.factorial(n - 1)
        who = r.pick(["students", "children", "people", "friends"])
        return Q(f"In how many ways can {n} {who} be seated in a row if two particular {who} must {'always' if tog else 'never'} sit next to each other?", v, "",
                 [math.factorial(n), math.factorial(n - 1), math.factorial(n) - 2 * math.factorial(n - 1) if tog else 2 * math.factorial(n - 1)],
                 (f"Treat the two as one unit: {n - 1}! arrangements, and the two can change places in 2 ways. Total = 2 × {n - 1}! = {v}." if tog else
                  f"Total arrangements = {n}! = {math.factorial(n)}. Arrangements with the two together = 2 × {n - 1}! = {2 * math.factorial(n - 1)}. Required number = {math.factorial(n)} − {2 * math.factorial(n - 1)} = {v}."))
    v = math.factorial(n - 1)
    return Q(f"In how many ways can {n} people be seated round a circular table?", v, "", [math.factorial(n), v // 2, math.factorial(n - 2) if n > 4 else 12],
             f"In a circular arrangement one person's position is fixed and the other {n - 1} are arranged: ({n} − 1)! = {v}.")


@family(M, C, "Permutations and Combinations", "Combinations", "medium", n=1100)
def m11_combination(r):
    t = r.int(1, 7)
    if t == 1:
        n, k = r.int(5, 16), r.int(2, 6)
        need(k < n)
        v = math.comb(n, k)
        sub = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
        return Q(f"Find the value of {sup(n)}C{str(k).translate(sub)}.", v, "", [math.perm(n, k), math.comb(n, k - 1) if math.comb(n, k - 1) != v else v + n, n * k],
                 f"The number of combinations of n things taken r at a time is n!/[r!(n − r)!] = ({' × '.join(str(n - i) for i in range(k))})/{k}! = {v}.")
    if t == 2:
        a, b = r.int(2, 12), r.int(2, 12)
        sub = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
        need(a != b)
        return Q(f"If ⁿC{str(a).translate(sub)} = ⁿC{str(b).translate(sub)}, find n.", a + b, "", [abs(a - b), a * b, a + b + 1], f"If two combinations of the same n things are equal and their lower numbers differ, the lower numbers add up to n. So n = {a} + {b} = {a + b}.")
    if t == 3:
        Mn, W, m, w = r.int(4, 9), r.int(3, 8), r.int(1, 4), r.int(1, 3)
        need(m <= Mn and w <= W)
        v = math.comb(Mn, m) * math.comb(W, w)
        a, b = r.pick([("men", "women"), ("boys", "girls"), ("teachers", "students"), ("batsmen", "bowlers")])
        one = {"men": "man", "women": "woman", "boys": "boy", "girls": "girl", "teachers": "teacher", "students": "student", "batsmen": "batsman", "bowlers": "bowler"}
        grp = "team" if a == "batsmen" else "committee"
        return Q(f"In how many ways can a {grp} of {m} {one[a] if m == 1 else a} and {w} {one[b] if w == 1 else b} be chosen from {Mn} {a} and {W} {b}?", v, "", [math.comb(Mn + W, m + w), math.comb(Mn, m) + math.comb(W, w), math.perm(Mn, m) * math.perm(W, w) if m + w > 2 else v * 2],
                 f"The {a} can be chosen in C({Mn}, {m}) = {math.comb(Mn, m)} ways and the {b} in C({W}, {w}) = {math.comb(W, w)} ways. Total = {math.comb(Mn, m)} × {math.comb(W, w)} = {v}.")
    if t == 4:
        Mn, W, k = r.int(4, 8), r.int(3, 7), r.int(3, 5)
        v = math.comb(Mn + W, k) - math.comb(Mn, k)
        need(k <= Mn)
        return Q(f"A committee of {k} is to be formed from {Mn} men and {W} women. In how many ways can this be done so that the committee has at least one woman?", v, "",
                 [math.comb(Mn + W, k), math.comb(Mn, k), W * math.comb(Mn + W - 1, k - 1)],
                 f"All committees: C({Mn + W}, {k}) = {math.comb(Mn + W, k)}. Committees with no woman: C({Mn}, {k}) = {math.comb(Mn, k)}. Required number = {math.comb(Mn + W, k)} − {math.comb(Mn, k)} = {v}.", level="hard")
    n = r.int(5, 30)
    if t == 5:
        return Q(f"How many diagonals does a polygon of {n} sides have?", n * (n - 3) // 2, "", [n * (n - 1) // 2, n * (n - 3), n * (n - 2) // 2 if n % 2 == 0 else n - 3],
                 f"Number of diagonals = n(n − 3)/2 = ({n} × {n - 3})/2 = {n * (n - 3) // 2}.")
    if t == 6:
        k = r.int(3, min(n - 2, 9))
        if r.chance():
            v = math.comb(n, 3) - math.comb(k, 3)
            return Q(f"There are {n} points in a plane, of which {k} lie on one straight line and no other three are collinear. How many triangles can be formed by joining these points?",
                     v, "", [math.comb(n, 3), math.comb(n - k, 3) + 1, v + 1], f"Triangles from {n} points = C({n}, 3) = {math.comb(n, 3)}. The {k} collinear points give no triangle, so subtract C({k}, 3) = {math.comb(k, 3)}. Answer = {v}.")
        v = math.comb(n, 2) - math.comb(k, 2) + 1
        return Q(f"There are {n} points in a plane, of which {k} lie on one straight line and no other three are collinear. How many straight lines can be drawn through pairs of these points?",
                 v, "", [math.comb(n, 2), v - 1, math.comb(n, 2) - math.comb(k, 2)], f"C({n}, 2) = {math.comb(n, 2)} pairs. The {k} collinear points give only 1 line instead of C({k}, 2) = {math.comb(k, 2)}. Answer = {math.comb(n, 2)} − {math.comb(k, 2)} + 1 = {v}.")
    h = n * (n - 1) // 2
    if r.chance():
        return Q(f"At a party each of the {n} guests shakes hands once with every other guest. How many handshakes take place?", h, "", [n * (n - 1), n * n, h + n], f"Every pair of guests shakes hands once: C({n}, 2) = {h}.")
    return Q(f"At a meeting every person shook hands once with every other person, and there were {h} handshakes in all. How many people were at the meeting?", n, "", [n + 1, n - 1, 2 * n],
             f"n(n − 1)/2 = {h} gives n(n − 1) = {2 * h} = {n} × {n - 1}, so n = {n}.")


# ----------------------------------------------------------------------------- binomial theorem, sequences
@family(M, C, "Binomial Theorem", "Binomial expansion", "medium", n=900)
def m11_binomial(r):
    t = r.int(1, 5)
    n, a, b = r.int(3, 9), r.int(1, 3), r.pick([-3, -2, -1, 1, 2, 3])
    expr = f"({poly([a, b])}){sup(n)}"
    if t == 1:
        k = r.int(1, n - 1)
        v = math.comb(n, k) * a ** k * b ** (n - k)
        need(abs(v) < 10 ** 6)
        return Q(f"Find the coefficient of x{sup(k) if k > 1 else ''} in the expansion of {expr}.", v, "", [math.comb(n, k), -v if b < 0 else math.comb(n, k) * a ** (n - k) * b ** k if a ** (n - k) * b ** k != a ** k * b ** (n - k) else v * 2, v * 2],
                 f"The term containing x{sup(k) if k > 1 else ''} is C({n}, {k}) ({tm(a, 'x')}){sup(k) if k > 1 else ''} ({nf(b)}){sup(n - k) if n - k > 1 else ''}. Its coefficient is {math.comb(n, k)} × {a ** k} × ({nf(b ** (n - k))}) = {nf(v)}.")
    if t == 2:
        v = (a + b) ** n
        return Q(f"Find the sum of the coefficients in the expansion of {expr}.", v, "", [2 ** n if 2 ** n != v else 3 ** n, (a - b) ** n if (a - b) ** n != v else v + 1, n + 1],
                 f"Putting x = 1 gives the sum of the coefficients: ({a} {sgn(b)}){sup(n)} = {nf(v)}.")
    if t == 3:
        m = r.int(3, 30)
        if r.chance():
            return Q(f"How many terms are there in the expansion of (x + y){sup(m)}?", m + 1, "", [m, m + 2, 2 * m], f"The expansion of (x + y)ⁿ has n + 1 terms: {m} + 1 = {m + 1}.")
        m = r.int(2, 14)
        return Q(f"How many terms are there in the expansion of (x + y + z){sup(m)}?", math.comb(m + 2, 2), "", [m + 1, 3 * m, math.comb(m + 2, 2) + m + 2],
                 f"The number of terms in (x + y + z)ⁿ is C(n + 2, 2) = ({m + 2} × {m + 1})/2 = {math.comb(m + 2, 2)}.")
    if t == 4:
        p, q, c = r.pick([(1, 1), (2, 1), (1, 2), (3, 1), (1, 3), (3, 2), (2, 3)]) + (r.pick([-2, -1, 1, 2, 3]),)
        n2 = (p + q) * r.int(1, 3)
        rr = p * n2 // (p + q)
        v = math.comb(n2, rr) * c ** rr
        base = f"(x{sup(p) if p > 1 else ''} {'+' if c > 0 else '−'} {'' if abs(c) == 1 else abs(c)}{'1' if abs(c) == 1 else ''}/x{sup(q) if q > 1 else ''}){sup(n2)}"
        return Q(f"Find the term independent of x in the expansion of {base}.", v, "", [math.comb(n2, rr) if abs(c) != 1 else -v, v * 2, math.comb(n2, rr - 1) * c ** (rr - 1) if rr > 1 else v + n2, -v if abs(c) != 1 else v + 1],
                 f"The general term is C({n2}, r) x{sup(p * n2)}⁻{sup(p + q) if p + q > 1 else ''}ʳ ({nf(c)})ʳ. It is free of x when {p * n2} − {p + q}r = 0, i.e. r = {rr}. The term = C({n2}, {rr}) × ({nf(c)}){sup(rr)} = {nf(v)}.", level="hard")
    n3 = r.int(2, 6) * 2
    v = math.comb(n3, n3 // 2) * a ** (n3 // 2) * b ** (n3 // 2)
    need(abs(v) < 10 ** 6)
    return Q(f"Find the coefficient of the middle term in the expansion of ({poly([a, b])}){sup(n3)}.", v, "", [math.comb(n3, n3 // 2) if math.comb(n3, n3 // 2) != v else -v, v * 2, math.comb(n3, n3 // 2 - 1) * a ** (n3 // 2) * abs(b) ** (n3 // 2)],
             f"There are {n3 + 1} terms, so the middle term is the {n3 // 2 + 1}th: C({n3}, {n3 // 2}) ({tm(a, 'x')}){sup(n3 // 2)} ({nf(b)}){sup(n3 // 2)}. Its coefficient is {nf(v)}.")


@family(M, C, "Sequences and Series", "Geometric progressions and special series", "medium", n=1100)
def m11_sequence(r):
    t = r.int(1, 7)
    a, q, n = r.int(1, 9), r.pick([2, 3, -2, F(1, 2), F(1, 3), 4, -3, F(3, 2), F(2, 3)]), r.int(3, 9)
    q = F(q)
    terms = ", ".join(fr(a * q ** i) for i in range(3)) + ", …,"
    if t == 1:
        v = a * q ** (n - 1)
        need(v.denominator <= 600 and abs(v.numerator) < 10 ** 6)
        return Q(f"In the geometric progression {terms} find the {ordinal(n)} term.", v, "", [a * q ** n, a * q * (n - 1), a * q ** (n - 2)], f"a = {a} and r = {fr(q)}. nth term = arⁿ⁻¹ = {a} × ({fr(q)}){sup(n - 1)} = {fr(v)}.", frac=True)
    if t == 2:
        need(q.denominator == 1 and n <= 8)
        v = a * (q ** n - 1) / (q - 1)
        return Q(f"For the geometric progression {terms} find the sum of the first {n} terms.", v, "", [a * q ** n, a * (q ** n - 1), a * (q ** (n - 1) - 1) / (q - 1)],
                 f"Sum of n terms = a(rⁿ − 1)/(r − 1) = {a} × (({fr(q)}){sup(n)} − 1)/({fr(q)} − 1) = {fr(v)}.")
    if t == 3:
        need(abs(q) < 1)
        v = a / (1 - q)
        return Q(f"For the geometric progression {terms} find the sum to infinity.", v, "", [a / (1 + q), a * q / (1 - q), F(a) / q], f"|r| < 1, so S = a/(1 − r) = {a}/(1 − {fr(q)}) = {fr(v)}.", frac=True)
    if t == 4:
        x, k, d = r.int(-10, 20), r.int(2, 8), r.int(1, 9)
        y = x + (k + 1) * d
        j = r.int(1, k)
        return Q(f"{k} arithmetic means are inserted between {nf(x)} and {nf(y)}. Find the {['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth'][j - 1]} of these means.",
                 x + j * d, "", [x + (j + 1) * d, x + j * (d + 1), F(x + y, 2) if F(x + y, 2) != x + j * d else x + j * d + 2],
                 f"With the two given numbers there are {k + 2} terms in AP, so d = ({nf(y)} − ({nf(x)}))/{k + 1} = {d}. The required mean = {nf(x)} + {j} × {d} = {nf(x + j * d)}.")
    if t == 5:
        u, v = r.int(1, 12), r.int(1, 12)
        need(u != v)
        g = u * v
        x, y = u * u, v * v
        if r.chance():
            return Q(f"Find the geometric mean of {x} and {y}.", g, "", [F(x + y, 2), g + 1, abs(x - y)], f"G = √({x} × {y}) = √{x * y} = {g}.")
        need((x + y) % 2 == 0)
        return Q(f"The arithmetic mean of two positive numbers is {(x + y) // 2} and their geometric mean is {g}. Find the larger of the two numbers.", max(x, y), "", [min(x, y), (x + y) // 2 + g, x + y],
                 f"a + b = {x + y} and ab = {g * g}. The numbers are the roots of t² − {x + y}t + {g * g} = 0, i.e. {min(x, y)} and {max(x, y)}. The larger is {max(x, y)}.", level="hard")
    m = r.int(4, 40)
    if t == 6:
        kind, v, formula = r.pick([("the first {} natural numbers", m * (m + 1) // 2, f"n(n + 1)/2 = ({m} × {m + 1})/2"), ("the squares of the first {} natural numbers", m * (m + 1) * (2 * m + 1) // 6, f"n(n + 1)(2n + 1)/6 = ({m} × {m + 1} × {2 * m + 1})/6"),
                                    ("the cubes of the first {} natural numbers", (m * (m + 1) // 2) ** 2, f"[n(n + 1)/2]² = ({m * (m + 1) // 2})²")])
        need(v < 10 ** 6)
        return Q(f"Find the sum of {kind.format(m)}.", v, "", [m * (m + 1), v + m, m * m if m * m != v else v * 2], f"Sum = {formula} = {v}.")
    need(q.denominator == 1 and abs(q) >= 2)
    v = a * q ** (n - 1)
    return Q(f"Which term of the geometric progression {terms} is equal to {fr(v)}?", n, "", [n + 1, n - 1, n + 2], f"arⁿ⁻¹ = {fr(v)} gives ({fr(q)})ⁿ⁻¹ = {fr(v / a)} = ({fr(q)}){sup(n - 1)}, so n = {n}.")


# ----------------------------------------------------------------------------- limits and derivatives
@family(M, C, "Limits and Derivatives", "Limits", "medium", n=1000)
def m11_limits(r):
    t = r.int(1, 6)
    a, n = r.int(-5, 6), r.int(2, 6)
    if t == 1:
        cs = [r.int(1, 4), r.int(-6, 6), r.int(-9, 9)]
        v = cs[0] * a * a + cs[1] * a + cs[2]
        need(cs[1] != 0)
        return Q(f"Evaluate: lim (x → {nf(a)}) ({poly(cs)}).", v, "", [cs[0] * a * a - cs[1] * a + cs[2], v + cs[0], 2 * cs[0] * a + cs[1]], f"The function is a polynomial, so the limit is its value at x = {nf(a)}: {nf(v)}.")
    if t == 2:
        need(a != 0)
        v = n * a ** (n - 1)
        return Q(f"Evaluate: lim (x → {nf(a)}) (x{sup(n)} − {('(' + nf(a) + ')') if a < 0 else nf(a)}{sup(n)})/(x − {('(' + nf(a) + ')') if a < 0 else nf(a)}).", v, "", [a ** (n - 1), n * a ** n, (n - 1) * a ** (n - 1) if (n - 1) * a ** (n - 1) != v else v + 1],
                 f"lim (xⁿ − aⁿ)/(x − a) = naⁿ⁻¹ = {n} × ({nf(a)}){sup(n - 1)} = {nf(v)}.")
    if t == 3:
        r1, r2, r3 = r.int(-6, 6), r.int(-6, 6), r.int(-6, 6)
        need(len({r1, r2, r3}) == 3)
        num, den = poly([1, -(r1 + r2), r1 * r2]), poly([1, -(r1 + r3), r1 * r3])
        v = F(r1 - r2, r1 - r3)
        return Q(f"Evaluate: lim (x → {nf(r1)}) ({num})/({den}).", v, "", [F(r2, r3) if r3 and F(r2, r3) != v else v + 1, -v, F(r1 - r3, r1 - r2)],
                 f"Both the numerator and the denominator vanish at x = {nf(r1)}. Cancelling the common factor (x {sgn(-r1)}) leaves (x {sgn(-r2)})/(x {sgn(-r3)}), whose value at x = {nf(r1)} is {fr(v)}.".replace("(x + 0)", "x").replace("(x − 0)", "x"), frac=True)
    if t == 4:
        p, q = r.int(1, 9), r.int(1, 9)
        fn, gn = r.pick([("sin", "x"), ("tan", "x"), ("sin", "sin"), ("tan", "sin"), ("sin", "tan")])
        need(p != q)
        den = (f"({tm(q, 'x')})" if q > 1 else "x") if gn == "x" else f"({gn} {tm(q, 'x')})"
        return Q(f"Evaluate: lim (x → 0) ({fn} {tm(p, 'x')})/{den}.", F(p, q), "", [F(q, p), F(1), F(p * q) if p * q != p else F(2)], f"Since lim (sin θ)/θ = lim (tan θ)/θ = 1 as θ → 0, the limit is {p}/{q} = {fr(F(p, q))}.", frac=True)
    if t == 5:
        p, q = r.int(1, 9), r.int(1, 9)
        b, c, d, e = r.int(-9, 9), r.int(-9, 9), r.int(-9, 9), r.int(-9, 9)
        need(p != q and b and d)
        return Q(f"Evaluate: lim (x → ∞) ({poly([p, b, c])})/({poly([q, d, e])}).", F(p, q), "", [F(q, p), F(c, e) if e and F(c, e) != F(p, q) else F(0), F(b, d) if F(b, d) != F(p, q) else F(1)],
                 f"Divide the numerator and the denominator by x². As x → ∞ the terms in 1/x and 1/x² tend to zero, so the limit is {p}/{q} = {fr(F(p, q))}.", frac=True)
    k = r.int(1, 9) ** 2
    rt = math.isqrt(k)
    return Q(f"Evaluate: lim (x → {k}) (√x − {rt})/(x − {k}).", F(1, 2 * rt), "", [F(1, rt), F(2 * rt), F(1, k)], f"x − {k} = (√x − {rt})(√x + {rt}), so the expression equals 1/(√x + {rt}), which tends to 1/{2 * rt}.", frac=True)


@family(M, C, "Limits and Derivatives", "Derivatives", "medium", n=1000)
def m11_derivative(r):
    t = r.int(1, 5)
    k = r.int(-4, 5)
    if t == 1:
        cs = [r.int(1, 5), r.int(-6, 6), r.int(-9, 9), r.int(-9, 9)]
        v = 3 * cs[0] * k * k + 2 * cs[1] * k + cs[2]
        need(cs[1] and cs[2])
        return Q(f"If f(x) = {poly(cs)}, find f′({nf(k)}).", v, "", [cs[0] * k ** 3 + cs[1] * k * k + cs[2] * k + cs[3], 3 * cs[0] * k * k + cs[1] * k + cs[2] if cs[1] * k else v + 3, v + cs[3] if cs[3] else v - 2],
                 f"f′(x) = {poly([3 * cs[0], 2 * cs[1], cs[2]])}, so f′({nf(k)}) = {nf(v)}.")
    a, b, c, d = r.int(1, 6), r.int(-8, 8), r.int(1, 6), r.int(-8, 8)
    need(b and d)
    if t == 2:
        v = a * (c * k + d) + c * (a * k + b)
        return Q(f"If f(x) = ({poly([a, b])})({poly([c, d])}), find f′({nf(k)}).", v, "", [a * c, (a * k + b) * (c * k + d), v - a * c if a * c else v + 1],
                 f"By the product rule f′(x) = {a}({poly([c, d])}) + {c}({poly([a, b])}) = {poly([2 * a * c, a * d + b * c])}, so f′({nf(k)}) = {nf(v)}.")
    if t == 3:
        need(c * k + d != 0 and a * d - b * c != 0)
        v = F(a * d - b * c, (c * k + d) ** 2)
        return Q(f"If f(x) = ({poly([a, b])})/({poly([c, d])}), find f′({nf(k)}).", v, "", [-v, F(a, c), F(a * d - b * c, c * k + d) if F(a * d - b * c, c * k + d) != v else v * 2],
                 f"By the quotient rule f′(x) = [{a}({poly([c, d])}) − {c}({poly([a, b])})]/({poly([c, d])})² = {nf(a * d - b * c)}/({poly([c, d])})². At x = {nf(k)} this is {fr(v)}.", frac=True)
    if t == 4:
        p, q = r.int(1, 9), r.int(1, 9)
        x, sx, cx_ = r.pick([("0", 0, 1), ("π/2", 1, 0), ("π", 0, -1)])
        v = p * cx_ - q * sx
        return Q(f"If f(x) = {p} sin x + {q} cos x, find f′({x}).", v, "", [p * sx + q * cx_ if p * sx + q * cx_ != v else v + 1, -v if v else p, p + q if p + q != v else p - q],
                 f"f′(x) = {p} cos x − {q} sin x. At x = {x}, f′ = {p} × ({cx_}) − {q} × ({sx}) = {nf(v)}.")
    n = r.int(2, 9)
    v = n * a * k ** (n - 1)
    need(abs(v) <= 2000 and k != 0)
    return Q(f"Find the slope of the tangent to the curve y = {tm(a, 'x' + sup(n))} at the point where x = {nf(k)}.", v, "", [a * k ** n, n * a * k ** n, (n - 1) * a * k ** (n - 1) if (n - 1) * a * k ** (n - 1) != v else v + 1],
             f"dy/dx = {tm(n * a, 'x' + (sup(n - 1) if n > 2 else ''))}. At x = {nf(k)} the slope is {nf(v)}.")


def digit_count(digits, k, rep, cond):
    """How many k-digit numbers the digits make (optionally even, odd or divisible by 5), with the working in words."""
    n, zero = len(digits), 0 in digits
    last = [d for d in digits if {"": True, "even": d % 2 == 0, "odd": d % 2 == 1, "divisible by 5": d in (0, 5)}[cond]]
    lst = lambda ds: ", ".join(map(str, ds[:-1])) + (" or " if len(ds) > 1 else "") + str(ds[-1])              # noqa: E731
    prod = lambda xs: " × ".join(map(str, xs))                                                                   # noqa: E731
    places = "place" if k == 3 else "two places"
    if rep:
        first, fs = n - zero, [n - zero] + [n] * (k - 2) + [len(last) if cond else n]
        total = math.prod(fs)
        return total, (f"The first place can be filled in {first} ways" + (" (0 cannot come first)" if zero else "") + f", the middle {places} in {n} ways{' each' if k == 4 else ''} "
                       f"and the units place in {fs[-1]} way{'s' if fs[-1] != 1 else ''}" + (f" ({lst(last)})" if cond else "") + f". Number of such numbers = {prod(fs)} = {total}.")
    rest = lambda m, j: [m - i for i in range(j)]                    # choices for j more places from m digits                # noqa: E731
    if not cond:
        fs = [n - zero] + rest(n - 1, k - 1)
        total = math.prod(fs)
        return total, (f"The first place can be filled in {n - zero} ways" + (" (0 cannot come first)" if zero else "") + f". The other {k - 1} places are then filled "
                       f"from the remaining {n - 1} digits in {prod(rest(n - 1, k - 1))} ways. Number of such numbers = {prod(fs)} = {total}.")
    if not zero:
        fs = [len(last)] + rest(n - 1, k - 1)
        total = math.prod(fs)
        return total, (f"The units place can be filled in {len(last)} way{'s' if len(last) != 1 else ''} ({lst(last)}). The other {k - 1} places are then filled from the "
                       f"remaining {n - 1} digits in {prod(rest(n - 1, k - 1))} ways. Number of such numbers = {prod(fs)} = {total}.")
    nz = [d for d in last if d]
    parts, total = [{"even": "An even number ends in an even digit.", "odd": "An odd number ends in an odd digit.", "divisible by 5": "A number divisible by 5 ends in 0 or 5."}[cond]], 0
    if 0 in last:
        a = math.prod(rest(n - 1, k - 1))
        total += a
        parts.append(f"Numbers ending in 0: the other {k - 1} places can be filled in {prod(rest(n - 1, k - 1))} = {a} ways.")
    if nz:
        fs = [len(nz), n - 2] + rest(n - 2, k - 2)
        b = math.prod(fs)
        total += b
        parts.append(f"Numbers ending in {lst(nz)}: the units place can be filled in {len(nz)} way{'s' if len(nz) != 1 else ''}, the first place in {n - 2} ways "
                     f"(it cannot be 0 or the digit already used) and the middle {places} in {prod(rest(n - 2, k - 2))} way{'s' if math.prod(rest(n - 2, k - 2)) != 1 else ''}, "
                     f"giving {prod(fs)} = {b}.")
    return total, " ".join(parts) + (f" Total = {total}." if len(parts) > 2 else f" So there are {total} such numbers.")


# ----------------------------------------------------------------------------- statistics and probability
@family(M, C, "Statistics", "Mean deviation, variance and standard deviation", "medium", n=800)
def m11_statistics(r):
    t = r.int(1, 4)
    if t <= 2:
        n = r.int(5, 8)
        xs = [r.int(1, 30) for _ in range(n)]
        mean = F(sum(xs), n)
        need(mean.denominator == 1 and len(set(xs)) >= n - 1)
        data = ", ".join(str(x) for x in xs)
        if t == 1:
            var = F(sum((x - mean) ** 2 for x in xs), n)
            need(var.denominator in (1, 2, 4, 5))
            return Q(f"Find the variance of the data {data}.", var, "", [F(sum((x - mean) ** 2 for x in xs), n - 1) if F(sum((x - mean) ** 2 for x in xs), n - 1) != var else var + 1, mean, var * 2],
                     f"Mean = {sum(xs)}/{n} = {nf(mean)}. Sum of the squares of the deviations from the mean = {nf(sum((x - mean) ** 2 for x in xs))}. Variance = {nf(sum((x - mean) ** 2 for x in xs))}/{n} = {nf(var)}.")
        md = F(sum(abs(x - mean) for x in xs), n)
        need(md.denominator in (1, 2, 4, 5))
        return Q(f"Find the mean deviation about the mean for the data {data}.", md, "", [mean, md * 2, md + 1],
                 f"Mean = {sum(xs)}/{n} = {nf(mean)}. Sum of the absolute deviations from the mean = {nf(sum(abs(x - mean) for x in xs))}. Mean deviation = {nf(sum(abs(x - mean) for x in xs))}/{n} = {nf(md)}.")
    if t == 3:
        var, k, cnt = r.pick([4, 9, 16, 25, 36, 2, 5, 8, 10]), r.int(2, 6), r.pick([10, 15, 20, 25, 30, 50])
        kind = r.int(1, 3)
        if kind == 1:
            return Q(f"The variance of {cnt} observations is {var}. If each observation is multiplied by {k}, find the variance of the new observations.", var * k * k, "", [var * k, var, var + k],
                     f"Multiplying each observation by k multiplies the variance by k²: {var} × {k}² = {var * k * k}.")
        if kind == 2:
            return Q(f"The variance of {cnt} observations is {var}. If {k} is added to each observation, find the variance of the new observations.", var, "", [var + k, var * k, var + k * k],
                     f"Adding the same number to every observation does not change the spread, so the variance stays {var}.")
        need(math.isqrt(var) ** 2 == var)
        sd = math.isqrt(var)
        return Q(f"The standard deviation of {cnt} observations is {sd}. If each observation is multiplied by {k}, find the standard deviation of the new observations.", sd * k, "", [sd * k * k, sd, sd + k],
                 f"Multiplying each observation by k multiplies the standard deviation by |k|: {sd} × {k} = {sd * k}.")
    n = r.int(3, 40)
    v = F(n * n - 1, 12)
    return Q(f"Find the variance of the first {n} natural numbers.", v, "", [F(n + 1, 2), F(n * n - 1, 6), F(n * n, 12)], f"For the first n natural numbers the variance is (n² − 1)/12 = ({n * n} − 1)/12 = {fr(v)}.", frac=True)


DICE = [(a, b) for a in range(1, 7) for b in range(1, 7)]
DECK = [(rank, suit) for rank in range(1, 14) for suit in "SHDC"]


@family(M, C, "Probability", "Probability of events", "medium", n=1300)
def m11_probability(r):
    t = r.int(1, 6)
    if t == 1:
        s = r.int(3, 11)
        name, ok = r.pick([(f"the sum of the numbers is {s}", lambda d: d[0] + d[1] == s), (f"the sum of the numbers is at least {s}", lambda d: d[0] + d[1] >= s),
                           (f"the sum of the numbers is less than {s}", lambda d: d[0] + d[1] < s), ("the same number appears on both dice", lambda d: d[0] == d[1]),
                           ("the product of the numbers is even", lambda d: d[0] * d[1] % 2 == 0), ("the sum of the numbers is a prime number", lambda d: d[0] + d[1] in (2, 3, 5, 7, 11)),
                           (f"at least one die shows {min(s, 6)}", lambda d: min(s, 6) in d), ("the two numbers differ by 2", lambda d: abs(d[0] - d[1]) == 2),
                           ("the sum of the numbers is a multiple of 3", lambda d: (d[0] + d[1]) % 3 == 0), ("the product of the numbers is a perfect square", lambda d: math.isqrt(d[0] * d[1]) ** 2 == d[0] * d[1])])
        k = sum(1 for d in DICE if ok(d))
        need(0 < k < 36)
        return Q(f"Two dice are thrown together. Find the probability that {name}.", F(k, 36), "", [F(k, 12) if k < 12 else F(36 - k, 36), F(k + 1, 36), F(k, 6) if k < 6 else F(k - 1, 36)],
                 f"There are 36 equally likely outcomes, of which {k} are favourable. Probability = {k}/36 = {fr(F(k, 36))}.", frac=True)
    if t == 2:
        name, ok = r.pick([("a king or a heart", lambda c: c[0] == 13 or c[1] == "H"), ("a face card", lambda c: c[0] >= 11), ("a red ace", lambda c: c[0] == 1 and c[1] in "HD"),
                           ("a spade or an ace", lambda c: c[1] == "S" or c[0] == 1), ("neither a king nor a queen", lambda c: c[0] not in (12, 13)), ("a black face card", lambda c: c[0] >= 11 and c[1] in "SC"),
                           ("a queen or a red card", lambda c: c[0] == 12 or c[1] in "HD"), ("a card bearing a number from 2 to 10", lambda c: 2 <= c[0] <= 10), ("a diamond that is not a face card", lambda c: c[1] == "D" and c[0] < 11),
                           ("an ace or a king", lambda c: c[0] in (1, 13)), ("a club or a face card", lambda c: c[1] == "C" or c[0] >= 11), ("a red card that is not a face card", lambda c: c[1] in "HD" and c[0] < 11)])
        k = sum(1 for c in DECK if ok(c))
        return Q(f"A card is drawn at random from a well-shuffled pack of 52 cards. Find the probability that it is {name}.", F(k, 52), "", [F(k + 1, 52), F(k - 1, 52), F(52 - k, 52), F(k + 4, 52)],
                 f"The number of favourable cards is {k}. Probability = {k}/52 = {fr(F(k, 52))}.", frac=True)
    if t == 3:
        pa, pb = r.int(2, 8), r.int(2, 8)
        pab = r.int(1, min(pa, pb) - 1)
        need(pa + pb - pab < 10)
        A, B, AB = F(pa, 10), F(pb, 10), F(pab, 10)
        ask, v, work = r.pick([("P(A ∪ B)", A + B - AB, f"P(A) + P(B) − P(A ∩ B) = {nf(A)} + {nf(B)} − {nf(AB)}"), ("P(A′ ∩ B′)", 1 - (A + B - AB), f"1 − P(A ∪ B) = 1 − ({nf(A)} + {nf(B)} − {nf(AB)})"),
                               ("P(A ∩ B′)", A - AB, f"P(A) − P(A ∩ B) = {nf(A)} − {nf(AB)}")])
        return Q(f"If P(A) = {nf(A)}, P(B) = {nf(B)} and P(A ∩ B) = {nf(AB)}, find {ask}.", v, "", [A + B, 1 - v if 1 - v != v else v / 2, A * B], f"{ask} = {work} = {nf(v)}.")
    if t == 4:
        n, k = r.int(2, 8), r.int(0, 4)
        need(k <= n)
        if r.chance():
            return Q(f"A fair coin is tossed {n} times. Find the probability of getting at least one head.", 1 - F(1, 2 ** n), "", [F(1, 2 ** n), F(n, 2 ** n) if F(n, 2 ** n) != 1 - F(1, 2 ** n) else F(1, 2), F(1, 2) if n > 1 else F(1, 4)],
                     f"P(no head) = (1/2){sup(n)} = {fr(F(1, 2 ** n))}. P(at least one head) = 1 − {fr(F(1, 2 ** n))} = {fr(1 - F(1, 2 ** n))}.", frac=True)
        v = F(math.comb(n, k), 2 ** n)
        return Q(f"A fair coin is tossed {n} times. Find the probability of getting exactly {k} head{'s' if k != 1 else ''}.", v, "", [F(k, n) if 0 < F(k, n) < 1 and F(k, n) != v else F(1, 2 ** n) if v != F(1, 2 ** n) else F(1, n + 1), F(math.comb(n, k), 2 ** (n + 1)), 1 - v],
                 f"There are 2{sup(n)} = {2 ** n} equally likely outcomes and C({n}, {k}) = {math.comb(n, k)} of them have exactly {k} head{'s' if k != 1 else ''}. Probability = {fr(v)}.", frac=True)
    red, blue = r.int(2, 9), r.int(2, 9)
    if t == 5:
        both = r.pick(["red", "blue", "diff"])
        tot = math.comb(red + blue, 2)
        k = math.comb(red, 2) if both == "red" else math.comb(blue, 2) if both == "blue" else red * blue
        what = "both are red" if both == "red" else "both are blue" if both == "blue" else "one is red and the other is blue"
        return Q(f"A bag contains {red} red and {blue} blue balls. Two balls are drawn at random. Find the probability that {what}.", F(k, tot), "", [F(red, red + blue) ** 2 if both == "red" else F(blue, red + blue) ** 2 if both == "blue" else F(red * blue, (red + blue) ** 2), F(k, tot * 2), 1 - F(k, tot)],
                 f"Two balls can be drawn in C({red + blue}, 2) = {tot} ways, of which {k} are favourable. Probability = {k}/{tot} = {fr(F(k, tot))}.", frac=True)
    men, women, size, w = r.int(3, 7), r.int(2, 6), r.int(2, 4), r.int(1, 2)
    need(w <= women and size - w <= men and size - w >= 0)
    tot, k = math.comb(men + women, size), math.comb(women, w) * math.comb(men, size - w)
    return Q(f"A committee of {size} is chosen at random from {men} men and {women} women. Find the probability that it has exactly {w} wom{'an' if w == 1 else 'en'}.", F(k, tot), "",
             [F(w, size) if F(w, size) != F(k, tot) else F(1, tot), F(math.comb(women, w), tot), 1 - F(k, tot)],
             f"Total committees = C({men + women}, {size}) = {tot}. Favourable = C({women}, {w}) × C({men}, {size - w}) = {k}. Probability = {k}/{tot} = {fr(F(k, tot))}.", frac=True, level="hard")
