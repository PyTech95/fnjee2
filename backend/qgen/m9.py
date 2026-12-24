"""Mathematics, Class 9 — numbers, polynomials, coordinates, linear equations, statistics."""
import math

from .core import Fraction as F
from .core import Q, family, fr, lin, need, nf, poly, sgn, sup, tm

M, C = "Mathematics", 9


def is_sq(n):
    return math.isqrt(n) ** 2 == n


@family(M, C, "Number Systems", "Laws of exponents for real numbers", "easy", n=100)
def m9_exponent(r):
    b, q = r.pick([2, 3, 4, 5, 6, 7, 10]), r.pick([2, 3, 4, 5])
    p = r.int(1, q + 2)
    need(p % q != 0 and b ** q <= 100000 and b ** p <= 100000 and not (b == 4 and q % 2 == 0))
    N, v = b ** q, b ** p
    if r.chance(0.3):
        return Q(f"Find the value of ({N})^(−{p}/{q}).", F(1, v), "", [F(v), F(1, N), F(-v), F(1, b * p)],
                 f"{N} = {b}{sup(q)}, so ({N})^(−{p}/{q}) = {b}^(−{p}) = 1/{b}{sup(p)} = {fr(F(1, v))}.", frac=True)
    return Q(r.pick([f"Find the value of ({N})^({p}/{q}).", f"Simplify: ({N})^({p}/{q})."]), v, "",
             [N * p // q, b * p, b ** (p + 1), b ** q if b ** q != v else b],
             f"{N} = {b}{sup(q)}, so ({N})^({p}/{q}) = {b}^({q} × {p}/{q}) = {b}{sup(p)} = {v}.")


@family(M, C, "Number Systems", "Rationalising the denominator", "medium", n=150)
def m9_rationalise(r):
    a, d = r.int(3, 30), r.pick([1, 1, 2, 3])
    b = a - d
    need(b >= 2 and not is_sq(a) and not is_sq(b))
    s1, s2 = r.pick([("+", "−"), ("−", "+")])
    top = f"√{a} {s2} √{b}"
    ans = top if d == 1 else f"({top})/{d}"
    flip = f"√{a} {s1} √{b}"
    wrong = [flip if d == 1 else f"({flip})/{d}", f"({top})/{a + b}", f"({flip})/{a + b}", top if d != 1 else f"({top})/2"]
    return Q(f"Rationalise the denominator of 1/(√{a} {s1} √{b}).", ans, "", wrong,
             f"Multiply the numerator and the denominator by (√{a} {s2} √{b}). The denominator becomes "
             f"(√{a})² − (√{b})² = {a} − {b} = {d}, so the result is {ans}.")


@family(M, C, "Number Systems", "Recurring decimals as p/q", "medium", n=95)
def m9_recurring(r):
    if r.chance(0.3):
        n, den, show, k = r.int(1, 8), 9, None, 10
        show = f"0.{n}{n}{n}…"
    else:
        n, den, k = r.int(12, 98), 99, 100
        need(n % 11 != 0 and n % 10 != 0)
        show = f"0.{n}{n}{n}…"
    x = F(n, den)
    red = f" = {fr(x)}" if x.denominator != den else ""
    return Q(f"Express {show} in the form p/q, where p and q are integers and q ≠ 0.", x, "",
             [F(n, k), F(n, den + 1), F(n, den - k // 10), F(n + 1, den)],
             f"Let x = {show} Then {k}x = {n}.{str(n) * 2}…, so {k - 1}x = {n} and x = {n}/{den}{red}.", frac=True)


@family(M, C, "Number Systems", "Operations on real numbers", "easy", n=300)
def m9_conjugate(r):
    if r.chance():
        a, b = r.int(2, 12), r.int(2, 30)
        need(not is_sq(b) and a * a != b)
        v = a * a - b
        return Q(r.pick([f"Simplify: ({a} + √{b})({a} − √{b}).", f"Find the value of ({a} + √{b})({a} − √{b})."]), v, "",
                 [a * a + b, a - b, 2 * a, a * a - b * b],
                 f"(a + b)(a − b) = a² − b², so the product is {a}² − (√{b})² = {a * a} − {b} = {nf(v)}.")
    a, b = r.int(3, 40), r.int(2, 39)
    need(a != b and not is_sq(a) and not is_sq(b))
    return Q(f"Simplify: (√{a} + √{b})(√{a} − √{b}).", a - b, "", [a + b, a * a - b * b, b - a, a * b],
             f"(√{a})² − (√{b})² = {a} − {b} = {nf(a - b)}.")


@family(M, C, "Polynomials", "Value of a polynomial", "easy", n=700)
def m9_poly_value(r):
    k = r.pick([-3, -2, -1, 1, 2, 3])
    a, b, c = r.pick([1, 1, 2, 3, -1, -2, 4]), r.int(-7, 7), r.int(-9, 9)
    need(b != 0 and c != 0)
    if r.chance(0.35):
        d = r.pick([1, 1, 2, -1])
        cs, parts = [d, a, b, c], [d * k ** 3, a * k * k, b * k, c]
    else:
        cs, parts = [a, b, c], [a * k * k, b * k, c]
    v = sum(parts)
    work = " ".join(sgn(p, i == 0) for i, p in enumerate(parts))
    q = r.pick([f"If p(x) = {poly(cs)}, find the value of p({nf(k)}).", f"Find the value of the polynomial {poly(cs)} at x = {nf(k)}.",
                f"For p(x) = {poly(cs)}, what is p({nf(k)})?"])
    return Q(q, v, "", [v - 2 * parts[-2], v - 2 * parts[0], v - 2 * c, -v if v else 5],
             f"Put x = {nf(k)}: p({nf(k)}) = {work} = {nf(v)}.")


@family(M, C, "Polynomials", "Factor theorem", "medium", n=500)
def m9_factor_k(r):
    a, k = r.pick([1, 2, 3, -1, -2, -3]), r.int(-6, 6)
    need(k != 0)
    fac = f"(x {sgn(-a)})"
    if r.chance():
        b = r.int(-6, 6)
        need(b != 0)
        kk = -(a * a + a * b)
        need(kk != 0)
        return Q(f"If {fac} is a factor of x² {sgn(b)}x + k, find the value of k.", kk, "", [-kk, a * a + b, a * a - a * b, kk + a],
                 f"Since {fac} is a factor, p({nf(a)}) = 0: {a * a} {sgn(a * b)} + k = 0, so k = {nf(kk)}.")
    c = -a * a - k * a
    need(c != 0)
    return Q(f"For what value of k is {fac} a factor of x² + kx {sgn(c)}?", k, "", [-k, k + a, k - a, c],
             f"p({nf(a)}) = 0 gives {a * a} {tm(a, 'k', False)} {sgn(c)} = 0, so {tm(a, 'k')} = {nf(-a * a - c)} and k = {nf(k)}.")


@family(M, C, "Polynomials", "Algebraic identities", "medium", n=260)
def m9_identity(r):
    t = r.int(1, 6)
    if t == 1:
        k = r.int(3, 15)
        return Q(f"If x + 1/x = {k}, find the value of x² + 1/x².", k * k - 2, "", [k * k + 2, k * k, k * k - 1, 2 * k],
                 f"(x + 1/x)² = x² + 1/x² + 2, so x² + 1/x² = {k}² − 2 = {k * k - 2}.")
    if t == 2:
        k = r.int(2, 15)
        return Q(f"If x − 1/x = {k}, find the value of x² + 1/x².", k * k + 2, "", [k * k - 2, k * k, k * k + 1, 2 * k],
                 f"(x − 1/x)² = x² + 1/x² − 2, so x² + 1/x² = {k}² + 2 = {k * k + 2}.")
    if t == 3:
        k = r.int(3, 9)
        v = k ** 3 - 3 * k
        return Q(f"If x + 1/x = {k}, find the value of x³ + 1/x³.", v, "", [k ** 3, k ** 3 + 3 * k, k ** 3 - 3, k ** 3 - k],
                 f"(x + 1/x)³ = x³ + 1/x³ + 3(x + 1/x), so x³ + 1/x³ = {k}³ − 3 × {k} = {v}.")
    a, b = r.int(2, 12), r.int(1, 11)
    need(a > b)
    s, d, p, t2 = a + b, a - b, a * b, a * a + b * b
    if t == 4:
        return Q(f"If a + b = {s} and ab = {p}, find the value of a² + b².", t2, "", [s * s, s * s + 2 * p, s * s - p, t2 + 2],
                 f"a² + b² = (a + b)² − 2ab = {s * s} − {2 * p} = {t2}.")
    if t == 5:
        return Q(f"If a − b = {d} and ab = {p}, find the value of a² + b².", t2, "", [d * d, d * d - 2 * p, d * d + p, t2 - 2],
                 f"a² + b² = (a − b)² + 2ab = {d * d} + {2 * p} = {t2}.")
    return Q(f"If a + b = {s} and a² + b² = {t2}, find the value of ab.", p, "", [2 * p, s * s - t2, p + s, t2 - s],
             f"(a + b)² = a² + b² + 2ab, so 2ab = {s * s} − {t2} = {2 * p} and ab = {p}.")


@family(M, C, "Polynomials", "Using identities to multiply", "easy", n=320)
def m9_identity_product(r):
    base, t = r.pick([100, 100, 50, 200, 1000]), r.int(1, 3)
    a, b = r.int(1, 9), r.int(1, 9)
    if t == 1:
        v = base * base - a * a
        return Q(f"Using a suitable identity, evaluate {base + a} × {base - a}.", v, "", [base * base + a * a, v + 2 * a, base * base - a, v - 10],
                 f"{base + a} × {base - a} = ({base} + {a})({base} − {a}) = {base}² − {a}² = {base * base} − {a * a} = {v}.")
    if t == 2:
        s = r.pick([1, -1])
        n = base + s * a
        v = n * n
        return Q(f"Using a suitable identity, find the value of ({n})².", v, "", [base * base + a * a, v - 2 * a * base * s, v + a, v - a * a],
                 f"({base} {sgn(s * a)})² = {base}² {sgn(2 * s * a * base)} + {a}² = {base * base} {sgn(2 * s * a * base)} + {a * a} = {v}.")
    need(a != b)
    v = (base + a) * (base + b)
    return Q(f"Using the identity (x + a)(x + b) = x² + (a + b)x + ab, evaluate {base + a} × {base + b}.", v, "",
             [base * base + a * b, v - a * b, v + base, base * base + (a + b) * base],
             f"{base + a} × {base + b} = {base}² + ({a} + {b}) × {base} + {a} × {b} = {base * base} + {(a + b) * base} + {a * b} = {v}.")


@family(M, C, "Coordinate Geometry", "Distance of a point from the axes", "easy", n=260)
def m9_axis_distance(r):
    a, b = r.int(-9, 9), r.int(-9, 9)
    need(a != 0 and b != 0 and abs(a) != abs(b))
    ax = r.pick(["x", "y"])
    v, w = (abs(b), abs(a)) if ax == "x" else (abs(a), abs(b))
    q = r.pick([f"What is the perpendicular distance of the point P({nf(a)}, {nf(b)}) from the {ax}-axis?",
                f"How far is the point ({nf(a)}, {nf(b)}) from the {ax}-axis?",
                f"Find the distance of the point A({nf(a)}, {nf(b)}) from the {ax}-axis."])
    co = "y" if ax == "x" else "x"
    return Q(q, v, "units", [w, v + w, abs(v - w), v * w],
             f"The distance of a point from the {ax}-axis is the numerical value of its {co}-coordinate, that is {v} units.")


@family(M, C, "Coordinate Geometry", "Quadrants and axes", "easy", n=150)
def m9_quadrant(r):
    a, b = r.int(-9, 9), r.int(-9, 9)
    need(a != 0 or b != 0)
    names = ["first quadrant", "second quadrant", "third quadrant", "fourth quadrant"]
    if a and b:
        i = 0 if a > 0 and b > 0 else 1 if a < 0 < b else 2 if a < 0 and b < 0 else 3
        why = f"x is {'positive' if a > 0 else 'negative'} and y is {'positive' if b > 0 else 'negative'}"
        return Q(f"In which quadrant does the point ({nf(a)}, {nf(b)}) lie?", names[i], "", [n for n in names if n != names[i]],
                 f"Here {why}, so the point lies in the {names[i]}.")
    need(r.chance(0.5))
    ax = ["positive x-axis", "negative x-axis", "positive y-axis", "negative y-axis"]
    i = (0 if a > 0 else 1) if b == 0 else (2 if b > 0 else 3)
    return Q(f"Where does the point ({nf(a)}, {nf(b)}) lie?", "on the " + ax[i], "", ["on the " + n for n in ax if n != ax[i]],
             f"Its {'y' if b == 0 else 'x'}-coordinate is 0 and the other coordinate is {'positive' if (a or b) > 0 else 'negative'}, "
             f"so it lies on the {ax[i]}.")


@family(M, C, "Linear Equations in Two Variables", "Solution of a linear equation", "easy", n=600)
def m9_lin_solution(r):
    p, q = r.pick([1, 2, 3, 4, 5, -1, -2, -3]), r.pick([1, 2, 3, 4, 5, -1, -2, -3])
    a, b = r.int(-5, 6), r.int(-5, 6)
    need(a != 0 and b != 0)
    k = p * a + q * b
    if r.chance():
        return Q(r.pick([f"If x = {nf(a)}, y = {nf(b)} is a solution of the equation {lin(p, q)} = k, find the value of k.",
                         f"The point ({nf(a)}, {nf(b)}) lies on the graph of {lin(p, q)} = k. Find k."]), k, "",
                 [p * a - q * b, p * b + q * a, -k if k else 3, k + q],
                 f"Substitute the values: k = {nf(p)}({nf(a)}) {sgn(q)}({nf(b)}) = {nf(p * a)} {sgn(q * b)} = {nf(k)}.")
    need(k != 0)
    return Q(f"If ({nf(a)}, {nf(b)}) is a solution of the equation px {sgn(q)}y = {nf(k)}, find the value of p.", p, "",
             [-p, p + 1, p - 1, k - q * b],
             f"Substitute x = {nf(a)}, y = {nf(b)}: {tm(a, 'p')} {sgn(q * b)} = {nf(k)}, so {tm(a, 'p')} = {nf(k - q * b)} and p = {nf(p)}.")


@family(M, C, "Linear Equations in Two Variables", "Graph of a linear equation", "easy", n=320)
def m9_lin_axis_cut(r):
    xi, yi, k = r.int(-9, 9), r.int(-9, 9), r.pick([1, 1, 2, 3])
    need(xi != 0 and yi != 0)
    g = math.gcd(abs(xi), abs(yi))
    p, q = k * yi // g, k * xi // g                       # px + qy = c passes through (xi, 0) and (0, yi)
    if p < 0:
        p, q = -p, -q
    need(abs(p) <= 9 and abs(q) <= 9 and abs(p) != abs(q))
    c = p * xi
    if r.chance():
        return Q(f"At which point does the graph of the equation {lin(p, q, c=c)} cut the x-axis?", f"({nf(xi)}, 0)", "",
                 [f"(0, {nf(xi)})", f"({nf(yi)}, 0)", f"(0, {nf(yi)})", f"({nf(c)}, 0)"],
                 f"On the x-axis y = 0, so {nf(p)}x = {nf(c)} and x = {nf(xi)}. The point is ({nf(xi)}, 0).")
    return Q(f"At which point does the graph of the equation {lin(p, q, c=c)} cut the y-axis?", f"(0, {nf(yi)})", "",
             [f"({nf(yi)}, 0)", f"(0, {nf(xi)})", f"({nf(xi)}, 0)", f"(0, {nf(c)})"],
             f"On the y-axis x = 0, so {nf(q)}y = {nf(c)} and y = {nf(yi)}. The point is (0, {nf(yi)}).")


@family(M, C, "Statistics", "Mean", "easy", n=700)
def m9_mean(r):
    t = r.int(1, 4)
    n, m = r.int(5, 12), r.int(8, 60)
    if t == 1:
        xs = [r.int(m - 9, m + 9) for _ in range(n - 1)]
        last = n * m - sum(xs)
        need(m - 15 <= last <= m + 15 and last > 0)
        xs = r.mix(xs + [last])
        # what the numbers are, the range their mean may lie in, and a factor (wages are in tens of rupees)
        what, lo, hi, k = r.pick([("marks obtained by some students in a test", 12, 60, 1), ("runs scored by a batsman in some innings", 10, 60, 1),
                                  ("ages (in years) of the members of a club", 24, 60, 1), ("daily wages (in ₹) of some workers", 30, 60, 10),
                                  ("weights (in kg) of the students of a class", 32, 55, 1), ("heights (in cm) of some saplings", 12, 60, 1),
                                  ("numbers", 8, 60, 1)])
        need(lo <= m <= hi and min(xs) >= (1 if what == "numbers" else lo - 12))
        xs, m = [x * k for x in xs], m * k
        data = ", ".join(map(str, xs))
        return Q(f"Find the mean of the following {what}: {data}.", m, "", [m + k, m - k, sorted(xs)[n // 2] if sorted(xs)[n // 2] != m else m + 2 * k, m + 3 * k],
                 f"Sum of the {n} values = {sum(xs)}. Mean = {sum(xs)}/{n} = {m}.")
    x = r.int(m - 20, m + 30)
    need(x > 0 and x != m)
    if t == 2:
        new = F(n * m + x, n + 1)
        need(new.denominator == 1)
        return Q(f"The mean of {n} observations is {m}. If one more observation, {x}, is included, find the new mean.", int(new), "",
                 [m + 1 if int(new) != m + 1 else m + 2, F(m + x, 2), m, int(new) + 2],
                 f"Sum of the {n} observations = {n} × {m} = {n * m}. New sum = {n * m + x}, so the new mean = {n * m + x}/{n + 1} = {int(new)}.")
    if t == 3:
        new = F(n * m - x, n - 1)
        need(new.denominator == 1 and new > 0)
        return Q(f"The mean of {n} numbers is {m}. If one of the numbers, {x}, is removed, what is the mean of the remaining numbers?", int(new), "",
                 [m - 1 if int(new) != m - 1 else m - 2, m, int(new) + 1, int(new) - 2],
                 f"Sum of the {n} numbers = {n * m}. Sum of the remaining {n - 1} = {n * m} − {x} = {n * m - x}, so the mean = {n * m - x}/{n - 1} = {int(new)}.")
    k = r.int(2, 9)
    if r.chance():
        return Q(f"The mean of {n} observations is {m}. If each observation is increased by {k}, find the new mean.", m + k, "",
                 [m, m + k * n, m * k, m + k + 1], f"Adding {k} to every observation adds {k} to the mean: {m} + {k} = {m + k}.")
    return Q(f"The mean of {n} observations is {m}. If each observation is multiplied by {k}, find the new mean.", m * k, "",
             [m + k, m, m * k * n, m * k + k], f"Multiplying every observation by {k} multiplies the mean by {k}: {m} × {k} = {m * k}.")


@family(M, C, "Statistics", "Median and mode", "easy", n=600)
def m9_median(r):
    t = r.int(1, 3)
    n = r.pick([7, 9, 11]) if t != 2 else r.pick([6, 8, 10])
    xs = sorted(r.int(3, 60) for _ in range(n))
    if t == 3:
        mode = r.pick(xs)
        xs = sorted(xs[:n - 2] + [mode, mode])
        cnt = {x: xs.count(x) for x in xs}
        need(sorted(cnt.values())[-1] > (sorted(cnt.values())[-2] if len(cnt) > 1 else 0) and cnt[mode] == max(cnt.values()))
        data = ", ".join(map(str, r.mix(xs)))
        others = [x for x in dict.fromkeys(xs) if x != mode]
        return Q(f"Find the mode of the data: {data}.", mode, "", others[:4],
                 f"{mode} occurs {cnt[mode]} times, more often than any other value, so the mode is {mode}.")
    need(len(set(xs)) >= n - 1)
    data = ", ".join(map(str, r.mix(xs)))
    order = ", ".join(map(str, xs))
    if t == 1:
        med = xs[n // 2]
        return Q(f"Find the median of the data: {data}.", med, "", [xs[n // 2 - 1], xs[n // 2 + 1], F(sum(xs), n), xs[n // 2 - 2]],
                 f"In ascending order: {order}. There are {n} values, so the median is the {n // 2 + 1}th value, {med}.")
    med = F(xs[n // 2 - 1] + xs[n // 2], 2)
    need(xs[n // 2 - 1] != xs[n // 2])
    return Q(f"Find the median of the data: {data}.", med, "", [xs[n // 2 - 1], xs[n // 2], F(sum(xs), n), med + 1],
             f"In ascending order: {order}. There are {n} values, so the median is the mean of the {n // 2}th and {n // 2 + 1}th values: "
             f"({xs[n // 2 - 1]} + {xs[n // 2]})/2 = {nf(med)}.")
