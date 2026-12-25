"""Mathematics, Class 10 — numbers, algebra, progressions, trigonometric ratios, statistics, probability."""
import math

from .core import Fraction as F
from .core import Q, family, fr, lin, need, nf, poly, sgn, sup, tm

M, C = "Mathematics", 10


def cnt(n, item):
    return f"{n} {item}" + ("" if n == 1 else "s")


def pw(p, a):
    return str(p) if a == 1 else f"{p}{sup(a)}"


@family(M, C, "Real Numbers", "HCF and LCM", "easy", n=800)
def m10_hcf_lcm(r):
    g, m, n = r.pick([2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 18, 20, 25]), r.int(2, 12), r.int(2, 13)
    need(m != n and math.gcd(m, n) == 1)
    a, b, l = g * m, g * n, g * m * n
    t = r.int(1, 6)
    if t == 1:
        return Q(f"Find the HCF of {a} and {b}.", g, "", [g * 2, math.gcd(m + n, g) if math.gcd(m + n, g) != g else 1, l, g + 1],
                 f"{a} = {g} × {m} and {b} = {g} × {n}, where {m} and {n} have no common factor. So HCF = {g}.")
    if t == 2:
        return Q(f"Find the LCM of {a} and {b}.", l, "", [a * b if a * b != l else l * 2, g, l // 2 if l % 2 == 0 else l * 3, l + g],
                 f"HCF({a}, {b}) = {g}, so LCM = ({a} × {b})/{g} = {l}.")
    if t == 3:
        return Q(f"The HCF of two numbers is {g} and their LCM is {l}. If one of the numbers is {a}, find the other.", b, "",
                 [l // a if l // a != b else b + g, a + g, b * 2, b + g],
                 f"Product of two numbers = HCF × LCM, so the other number = ({g} × {l})/{a} = {b}.")
    if t == 4:
        r1, r2 = r.int(1, g - 1), r.int(1, g - 1)
        return Q(f"Find the largest number which divides {a + r1} and {b + r2} leaving remainders {r1} and {r2} respectively.", g, "",
                 [g * 2, g - 1 if g > 2 else 5, math.gcd(a + r1, b + r2) if math.gcd(a + r1, b + r2) != g else g + 2, g + 3],
                 f"The number divides {a + r1} − {r1} = {a} and {b + r2} − {r2} = {b} exactly, so it is HCF({a}, {b}) = {g}.")
    x, y, z = r.some([2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 21, 24, 25, 27, 28, 30, 32, 35, 36, 40, 42, 45, 48], 3)
    L = math.lcm(x, y, z)
    need(L <= 720 and all(p % q for p in (x, y, z) for q in (x, y, z) if p != q))
    if t == 5:
        return Q(f"Find the least number that is divisible by each of {x}, {y} and {z}.", L, "", [x * y * z if x * y * z != L else L * 2, L // 2, L * 2 if x * y * z == L * 2 else L + x, math.gcd(x, math.gcd(y, z)) + L],
                 f"The required number is the LCM of {x}, {y} and {z}, which is {L}.")
    what, unit = r.pick([("Three bells toll", "minutes"), ("Three traffic lights change", "seconds"), ("Three alarm clocks ring", "minutes"),
                         ("Three runners complete one round of a circular track", "seconds")])
    if unit == "seconds":                       # lights and laps: tens of seconds, not two or three
        k = r.pick([4, 6]) if max(x, y, z) <= 24 else 2
        x, y, z, L = x * k, y * k, z * k, L * k
        need(L <= 1800 and min(x, y, z) >= 24)
    else:
        need(max(x, y, z) <= 36 and L <= 360)
    if "runners" in what:
        return Q(f"Three runners take {x} s, {y} s and {z} s to complete one round of a circular track. If they start together from the same point and run in the "
                 "same direction, after how long will they next be together at the starting point?", L, "s", [x * y * z if x * y * z != L else L * 2, x + y + z, L // 2, L + max(x, y, z)],
                 f"They are together at the starting point after LCM({x}, {y}, {z}) = {L} s.")
    return Q(f"{what} at intervals of {x}, {y} and {z} {unit}. If they start together, after how long will they next do so together?", L, unit,
             [x * y * z if x * y * z != L else L * 2, x + y + z, L // 2, L + max(x, y, z)],
             f"They next act together after LCM({x}, {y}, {z}) = {L} {unit}.")


@family(M, C, "Real Numbers", "Fundamental theorem of arithmetic", "easy", n=220)
def m10_prime_power(r):
    p, q = r.some([2, 3, 5, 7], 2)
    a, b = r.int(1, 6), r.int(1, 3)
    N = p ** a * q ** b
    need(N <= 20000)
    if r.chance():
        return Q(f"What is the exponent of {p} in the prime factorisation of {N}?", a, "", [b if b != a else a + 2, a + 1, a - 1 if a > 1 else a + 3, a + b],
                 f"{N} = {pw(p, a)} × {pw(q, b)}, so the exponent of {p} is {a}.")
    return Q(f"If {N} = {p}ᵃ × {q}ᵇ, find the value of a + b.", a + b, "", [a * b if a * b != a + b else a + b + 2, a + b + 1, a, a + b - 1 if a + b > 2 else 6],
             f"{N} = {pw(p, a)} × {pw(q, b)}, so a = {a}, b = {b} and a + b = {a + b}.")


@family(M, C, "Polynomials", "Zeroes and coefficients", "medium", n=800)
def m10_zeroes(r):
    t = r.int(1, 5)
    p, q = r.int(-9, 9), r.int(-9, 9)
    need(p and q and p != q and p != -q)
    a = r.pick([1, 1, 1, 2, 3])
    b, c = -a * (p + q), a * p * q
    P = poly([a, b, c])
    if t == 1:
        return Q(f"Find the sum of the zeroes of the polynomial {P}.", F(-b, a), "", [F(b, a), F(c, a), F(-c, a), F(-b, a) + 1],
                 f"Sum of the zeroes = −b/a = {fr(F(-b, a))}.", frac=True)
    if t == 2:
        return Q(f"Find the product of the zeroes of the polynomial {P}.", F(c, a), "", [F(-c, a), F(-b, a), F(b, a), F(c, a) + 1],
                 f"Product of the zeroes = c/a = {fr(F(c, a))}.", frac=True)
    if t == 3:
        return Q(f"If one zero of the polynomial {P} is {nf(p)}, find the other zero.", q, "", [-q, p + q, -p, q + 1],
                 f"Sum of the zeroes = −b/a = {nf(p + q)}, so the other zero = {nf(p + q)} − ({nf(p)}) = {nf(q)}.")
    if t == 4:
        v = (p + q) ** 2 - 2 * p * q
        return Q(f"If α and β are the zeroes of the polynomial {P}, find the value of α² + β².", v, "", [(p + q) ** 2, (p + q) ** 2 + 2 * p * q, v + 2, abs(p * q)],
                 f"α + β = {nf(p + q)} and αβ = {nf(p * q)}. So α² + β² = (α + β)² − 2αβ = {(p + q) ** 2} {sgn(-2 * p * q)} = {v}.")
    v = F(p + q, p * q)
    return Q(f"If α and β are the zeroes of the polynomial {P}, find the value of 1/α + 1/β.", v, "", [F(p * q, p + q), -v, F(p + q), F(1, p * q)],
             f"1/α + 1/β = (α + β)/(αβ) = {nf(p + q)}/({nf(p * q)}) = {fr(v)}.", frac=True)


@family(M, C, "Polynomials", "Forming a quadratic polynomial", "easy", n=330)
def m10_poly_from_zeroes(r):
    p, q = r.int(-9, 9), r.int(-9, 9)
    need(p and q and p != q and p != -q)
    s, pr = p + q, p * q
    ans = poly([1, -s, pr])
    wrong = [poly([1, s, pr]), poly([1, -s, -pr]), poly([1, s, -pr]), poly([1, -pr, s])]
    if r.chance():
        return Q(f"Find a quadratic polynomial whose zeroes are {nf(p)} and {nf(q)}.", ans, "", wrong,
                 f"Sum of the zeroes = {nf(s)} and product = {nf(pr)}. The polynomial is x² − (sum)x + product = {ans}.")
    return Q(f"Find a quadratic polynomial, the sum and product of whose zeroes are {nf(s)} and {nf(pr)} respectively.", ans, "", wrong,
             f"The polynomial is x² − (sum of zeroes)x + (product of zeroes) = {ans}.")


@family(M, C, "Pair of Linear Equations in Two Variables", "Solving a pair of linear equations", "medium", n=800)
def m10_pair_solve(r):
    x, y = r.int(-6, 8), r.int(-6, 8)
    a1, b1, a2, b2 = r.int(1, 7), r.int(-7, 7), r.int(1, 7), r.int(-7, 7)
    need(x and y and x != y and b1 and b2 and a1 * b2 != a2 * b1)
    c1, c2 = a1 * x + b1 * y, a2 * x + b2 * y
    eqs = f"{lin(a1, b1, c=c1)} and {lin(a2, b2, c=c2)}"
    ask = r.pick(["x", "y", "x + y", "x − y"])
    v = {"x": x, "y": y, "x + y": x + y, "x − y": x - y}[ask]
    return Q(r.pick([f"Solve the pair of equations {eqs}. What is the value of {ask}?", f"If {eqs}, find the value of {ask}."]), v, "",
             [{"x": y, "y": x, "x + y": x - y, "x − y": x + y}[ask], -v if v else 4, v + 1, v - 2],
             f"Solving the two equations by elimination gives x = {nf(x)} and y = {nf(y)}"
             + (f", so {ask} = {nf(v)}." if ask in ("x + y", "x − y") else f". Hence {ask} = {nf(v)}."))


@family(M, C, "Pair of Linear Equations in Two Variables", "Word problems", "medium", n=800)
def m10_pair_word(r):
    t = r.int(1, 4)
    if t == 1:
        a, b = r.int(12, 95), r.int(3, 60)
        need(a > b + 2)
        s, d = a + b, a - b
        big = r.chance()
        return Q(f"The sum of two numbers is {s} and their difference is {d}. Find the {'larger' if big else 'smaller'} number.", a if big else b, "",
                 [b if big else a, s // 2 if s // 2 not in (a, b) else s, d, (a if big else b) + 1],
                 f"Let the numbers be x and y. x + y = {s} and x − y = {d}. Adding, 2x = {s + d}, so x = {a} and y = {b}.")
    if t == 2:
        i1, i2, (a1, b1, s1), (a2, b2, s2) = r.pick([
            ("pen", "pencil", (10, 40, 5), (3, 9, 1)), ("notebook", "eraser", (20, 60, 5), (3, 10, 1)), ("chair", "stool", (400, 900, 50), (150, 350, 50)),
            ("bat", "ball", (300, 800, 50), (30, 90, 10)), ("cup", "plate", (20, 60, 5), (30, 90, 5)), ("table", "chair", (1200, 2500, 100), (400, 900, 50)),
            ("book", "pen", (60, 150, 10), (10, 40, 5)), ("shirt", "tie", (400, 900, 50), (100, 300, 50))])
        p, q = r.int(a1, b1, s1), r.int(a2, b2, s2)
        n1, n2, m1, m2 = r.int(2, 6), r.int(1, 6), r.int(1, 5), r.int(2, 7)
        need(n1 * m2 != n2 * m1 and p != q)
        c1, c2 = n1 * p + n2 * q, m1 * p + m2 * q
        first = r.chance()
        return Q(f"The cost of {cnt(n1, i1)} and {cnt(n2, i2)} is ₹{c1}, while {cnt(m1, i1)} and {cnt(m2, i2)} cost ₹{c2}. "
                 f"Find the cost of one {i1 if first else i2}.", p if first else q, "₹",
                 [q if first else p, p + q, (p if first else q) + 2, abs(p - q) if abs(p - q) not in (p, q) else p + q + 1],
                 f"Let one {i1} cost ₹x and one {i2} cost ₹y. Then {lin(n1, n2, c=c1)} and {lin(m1, m2, c=c2)}. Solving, x = {p} and y = {q}.")
    if t == 3:
        son, k, yrs = r.int(4, 16), r.int(2, 7), r.int(2, 20)
        father = k * son
        need(25 <= father <= 60 and father - son >= 20)
        k2 = F(father + yrs, son + yrs)
        need(k2.denominator == 1 and k2 >= 2)
        par, ch, he, his = r.pick([("father", "son", "he", "his"), ("mother", "daughter", "she", "her"), ("father", "daughter", "he", "his"), ("mother", "son", "she", "her")])
        ask_f = r.chance()
        return Q(f"A {par} is {k} times as old as {his} {ch}. After {yrs} years, {he} will be {int(k2)} times as old as {his} {ch}. "
                 f"Find the present age of the {par if ask_f else ch}.",
                 father if ask_f else son, "years", [son if ask_f else father, father + yrs if ask_f else son + yrs, (father if ask_f else son) + 2, father - son],
                 f"Let the {ch}'s age be x years; then the {par}'s age is {k}x. After {yrs} years: {k}x + {yrs} = {int(k2)}(x + {yrs}), "
                 f"so x = {son}. The {ch} is {son} years old and the {par} is {father} years old.")
    t_, u = r.int(1, 9), r.int(0, 9)
    need(t_ != u and t_ > u and u > 0)
    n, rev = 10 * t_ + u, 10 * u + t_
    return Q(f"The sum of the digits of a two-digit number is {t_ + u}. The number obtained by reversing the digits is {n - rev} less than the original number. Find the number.",
             n, "", [rev, n + 9 if n + 9 < 100 else n - 9, n - 11 if n > 20 else n + 11, 10 * (t_ + u) % 100 or 55],
             f"Let the tens digit be x and the units digit be y. x + y = {t_ + u} and (10x + y) − (10y + x) = {n - rev}, i.e. x − y = {t_ - u}. "
             f"So x = {t_}, y = {u} and the number is {n}.")


@family(M, C, "Pair of Linear Equations in Two Variables", "Conditions for consistency", "medium", n=330)
def m10_consistency(r):
    a2, b2, k, m = r.int(1, 6), r.int(1, 7), r.int(2, 9), r.pick([2, 3, 4, 5])
    c2 = r.int(1, 9)
    a1, b1 = m * a2, m * b2
    need(a2 != b2)
    if r.chance():
        c1 = m * c2 + r.pick([-3, -2, -1, 1, 2, 4])
        which = r.chance()
        if which:
            return Q(f"For what value of k does the pair of equations kx + {b1}y = {c1} and {lin(a2, b2, c=c2)} have no solution?", a1, "",
                     [a2, b1, a1 + 1, F(b1, a2)],
                     f"For no solution a₁/a₂ = b₁/b₂ ≠ c₁/c₂. So k/{a2} = {b1}/{b2} = {m}, which gives k = {a1}.")
        return Q(f"For what value of k does the pair of equations {a1}x + ky = {c1} and {lin(a2, b2, c=c2)} have no solution?", b1, "",
                 [b2, a1, b1 + 1, F(a1, b2)],
                 f"For no solution a₁/a₂ = b₁/b₂ ≠ c₁/c₂. So {a1}/{a2} = k/{b2}, which gives k = {b1}.")
    c1 = m * c2
    return Q(f"For what value of k does the pair of equations {a1}x + {b1}y = k and {lin(a2, b2, c=c2)} have infinitely many solutions?", c1, "",
             [c2, c1 + m, a1 + b1 if a1 + b1 != c1 else c1 + 1, c1 * 2],
             f"For infinitely many solutions a₁/a₂ = b₁/b₂ = c₁/c₂. Here a₁/a₂ = {m}, so k/{c2} = {m} and k = {c1}.")


@family(M, C, "Quadratic Equations", "Roots of a quadratic equation", "medium", n=650)
def m10_quad_roots(r):
    p, q = r.int(-9, 12), r.int(-9, 12)
    need(p and q and p < q and p != -q)
    eq = f"{poly([1, -(p + q), p * q])} = 0"
    t = r.int(1, 3)
    fact = f"{eq[:-4]} = (x {sgn(-p)})(x {sgn(-q)}) = 0, so the roots are {nf(p)} and {nf(q)}."
    if t == 1:
        ans = f"{nf(p)} and {nf(q)}"
        return Q(f"Find the roots of the quadratic equation {eq}.", ans, "",
                 [f"{nf(-p)} and {nf(-q)}", f"{nf(p)} and {nf(-q)}", f"{nf(-p)} and {nf(q)}", f"{nf(p + q)} and {nf(p * q)}"], fact)
    if t == 2:
        big = r.chance()
        return Q(f"Find the {'larger' if big else 'smaller'} root of the equation {eq}.", q if big else p, "", [p if big else q, -q if big else -p, p + q, (q if big else p) + 1],
                 fact + f" The {'larger' if big else 'smaller'} root is {nf(q if big else p)}.")
    need(p > 0)
    return Q(f"Find the positive difference between the roots of the equation {eq}.", q - p, "", [p + q, q - p + 1, abs(p * q), q - p + 2],
             fact + f" Their difference is {q - p}.")


@family(M, C, "Quadratic Equations", "Discriminant and nature of roots", "medium", n=650)
def m10_discriminant(r):
    a, b, c = r.int(1, 6), r.int(-12, 12), r.int(-9, 9)
    need(b and c)
    D = b * b - 4 * a * c
    eq = f"{poly([a, b, c])} = 0"
    t = r.int(1, 3)
    if t == 1:
        return Q(f"Find the discriminant of the quadratic equation {eq}.", D, "", [b * b + 4 * a * c, b * b - a * c, D + 4, -D if D else 8],
                 f"D = b² − 4ac = ({nf(b)})² − 4 × {a} × ({nf(c)}) = {b * b} {sgn(-4 * a * c)} = {nf(D)}.")
    if t == 2:
        kinds = ["two distinct real roots", "two equal real roots", "no real roots"]
        i = 0 if D > 0 else 1 if D == 0 else 2
        need(i != 1 or r.chance(0.9))
        return Q(f"What is the nature of the roots of the quadratic equation {eq}?", kinds[i], "", [k for k in kinds if k != kinds[i]] + ["one real root and one root that is not real"],
                 f"D = b² − 4ac = {b * b} {sgn(-4 * a * c)} = {nf(D)}. Since D {'> 0' if D > 0 else '= 0' if D == 0 else '< 0'}, the equation has {kinds[i]}.")
    m, n = r.int(1, 7), r.int(1, 5)
    return Q(f"For what positive value of k does the equation {n * n}x² + kx + {m * m} = 0 have equal roots?", 2 * m * n, "",
             [m * n, 4 * m * n, 2 * m * n + 2, m * m + n * n if m * m + n * n != 2 * m * n else 3 * m * n],
             f"For equal roots D = 0: k² − 4 × {n * n} × {m * m} = 0, so k² = {4 * m * m * n * n} and k = {2 * m * n} (positive value).")


@family(M, C, "Quadratic Equations", "Word problems", "medium", n=420)
def m10_quad_word(r):
    t = r.int(1, 3)
    if t == 1:
        n = r.int(5, 45)
        step = r.pick([1, 2])
        kind = "consecutive positive integers" if step == 1 else f"consecutive positive {'odd' if n % 2 else 'even'} integers"
        return Q(f"The product of two {kind} is {n * (n + step)}. Find the smaller integer.", n, "", [n + step, n - step, n + 2 * step, 2 * n],
                 f"Let the integers be x and x + {step}. Then x(x + {step}) = {n * (n + step)}, i.e. x² + {tm(step, 'x')} − {n * (n + step)} = 0, "
                 f"which gives x = {n} (taking the positive value).")
    if t == 2:
        b, d = r.int(4, 30), r.int(2, 15)
        l = b + d
        return Q(f"The length of a rectangular plot is {d} m more than its breadth. If its area is {l * b} m², find its breadth.", b, "m",
                 [l, b + 1, d, b - 1], f"Let the breadth be x m. Then x(x + {d}) = {l * b}, so x² + {d}x − {l * b} = 0 and x = {b} (positive root). The breadth is {b} m.")
    a, b = r.int(2, 14), r.int(2, 14)
    need(a < b)
    return Q(f"The sum of two positive numbers is {a + b} and their product is {a * b}. Find the larger number.", b, "", [a, a + b, b + 1, b - a if b - a not in (a, b) else b + 2],
             f"If one number is x, the other is {a + b} − x, so x({a + b} − x) = {a * b}, i.e. x² − {a + b}x + {a * b} = 0. "
             f"This gives x = {a} or {b}, so the larger number is {b}.")


@family(M, C, "Arithmetic Progressions", "nth term of an AP", "easy", n=850)
def m10_ap_nth(r):
    a, d, n = r.int(-20, 40), r.pick([-7, -6, -5, -4, -3, -2, 2, 3, 4, 5, 6, 7, 8, 9, 11]), r.int(8, 45)
    an = a + (n - 1) * d
    ap = f"{nf(a)}, {nf(a + d)}, {nf(a + 2 * d)}, …"
    t = r.int(1, 4)
    if t == 1:
        return Q(r.pick([f"The first three terms of an AP are {nf(a)}, {nf(a + d)} and {nf(a + 2 * d)}. Find its {n}th term.",
                         f"What is the {n}th term of the AP {ap}?"]), an, "", [a + n * d, an - d * 2, a * n + d, an + d + 1],
                 f"Here a = {nf(a)} and d = {nf(d)}. nth term = a + (n − 1)d = {nf(a)} + {n - 1} × ({nf(d)}) = {nf(an)}.")
    if t == 2:
        return Q(f"Which term of the AP {ap} is {nf(an)}?", n, "", [n + 1, n - 1, n + 2, 2 * n],
                 f"a + (n − 1)d = {nf(an)} gives {nf(a)} + (n − 1)({nf(d)}) = {nf(an)}, so n − 1 = {n - 1} and n = {n}.")
    if t == 3:
        return Q(f"How many terms are there in the AP {nf(a)}, {nf(a + d)}, {nf(a + 2 * d)}, …, {nf(an)}?", n, "", [n + 1, n - 1, n - 2, n + 5],
                 f"Last term = a + (n − 1)d: {nf(an)} = {nf(a)} + (n − 1)({nf(d)}), so n − 1 = {n - 1} and n = {n}.")
    i, j = r.int(3, 9), r.int(10, 20)
    ai, aj = a + (i - 1) * d, a + (j - 1) * d
    return Q(f"The {i}th term of an AP is {nf(ai)} and its {j}th term is {nf(aj)}. Find the common difference.", d, "", [-d, d + 1, d - 1, F(aj - ai, j)],
             f"a + {i - 1}d = {nf(ai)} and a + {j - 1}d = {nf(aj)}. Subtracting, {j - i}d = {nf(aj - ai)}, so d = {nf(d)}.")


@family(M, C, "Arithmetic Progressions", "Sum of the first n terms", "medium", n=750)
def m10_ap_sum(r):
    t = r.int(1, 4)
    a, d, n = r.int(-10, 30), r.pick([-4, -3, -2, 2, 3, 4, 5, 6, 7]), r.int(8, 40)
    if t == 1:
        S = n * (2 * a + (n - 1) * d) // 2
        return Q(f"The first three terms of an AP are {nf(a)}, {nf(a + d)} and {nf(a + 2 * d)}. Find the sum of its first {n} terms.", S, "",
                 [n * (a + (n - 1) * d), S + n, S - d * n if d * n else S + 5, n * (2 * a + n * d) // 2],
                 f"S = (n/2)[2a + (n − 1)d] = ({n}/2)[2 × ({nf(a)}) + {n - 1} × ({nf(d)})] = {nf(S)}.")
    if t == 2:
        k = r.int(10, 100)
        kind = r.pick(["natural numbers", "odd natural numbers", "even natural numbers"])
        S = {"natural numbers": k * (k + 1) // 2, "odd natural numbers": k * k, "even natural numbers": k * (k + 1)}[kind]
        how = {"natural numbers": f"n(n + 1)/2 = {k} × {k + 1}/2", "odd natural numbers": f"n² = {k}²", "even natural numbers": f"n(n + 1) = {k} × {k + 1}"}[kind]
        return Q(f"Find the sum of the first {k} {kind}.", S, "", [k * (k + 1), k * k + k // 2, S + k, k * (k - 1) // 2 if k * (k - 1) // 2 != S else S - k],
                 f"The sum of the first n {kind} is {how} = {S}.")
    if t == 3:
        l = a + (n - 1) * d
        S = n * (a + l) // 2
        need((n * (a + l)) % 2 == 0)
        return Q(f"The first term of an AP is {nf(a)} and its last term is {nf(l)}. If the AP has {n} terms, find their sum.", S, "",
                 [n * (a + l), S + n, (a + l) // 2 if (a + l) % 2 == 0 and (a + l) // 2 != S else S - n, S * 2 + 1],
                 f"S = (n/2)(a + l) = ({n}/2)({nf(a)} {sgn(l)}) = {nf(S)}.")
    k = r.pick([3, 4, 5, 6, 7, 8, 9, 11])
    first, last = (10 + k - 1) // k * k, 99 // k * k
    cnt = (last - first) // k + 1
    S = cnt * (first + last) // 2
    return Q(f"Find the sum of all two-digit numbers that are divisible by {k}.", S, "", [S + k, S - first, cnt * last, S + 99],
             f"The numbers are {first}, {first + k}, …, {last}: an AP of {cnt} terms. Sum = ({cnt}/2)({first} + {last}) = {S}.")


SQ = {("sin", 30): F(1, 4), ("cos", 30): F(3, 4), ("tan", 30): F(1, 3), ("sin", 45): F(1, 2), ("cos", 45): F(1, 2), ("tan", 45): F(1),
      ("sin", 60): F(3, 4), ("cos", 60): F(1, 4), ("tan", 60): F(3), ("sec", 30): F(4, 3), ("sec", 45): F(2), ("sec", 60): F(4),
      ("cosec", 30): F(4), ("cosec", 45): F(2), ("cosec", 60): F(4, 3), ("cot", 30): F(3), ("cot", 45): F(1), ("cot", 60): F(1, 3)}
ONE = {("sin", 30): F(1, 2), ("cos", 60): F(1, 2), ("tan", 45): F(1), ("cot", 45): F(1), ("sec", 60): F(2), ("cosec", 30): F(2),
       ("sin", 90): F(1), ("cos", 0): F(1), ("sin", 0): F(0), ("cos", 90): F(0), ("tan", 0): F(0)}


@family(M, C, "Introduction to Trigonometry", "Trigonometric ratios of specific angles", "easy", n=650)
def m10_trig_values(r):
    names, total, shown, vals = [], F(0), [], []
    for i in range(r.pick([2, 3, 3])):
        sq = r.chance(0.7)
        (fn, ang), val = r.pick(list((SQ if sq else ONE).items()))
        k = r.pick([1, 2, 3, 4, 5, 6, 8])
        sg = 1 if i == 0 else r.pick([1, 1, -1])
        name = f"{fn}{'²' if sq else ''} {ang}°"
        need(name not in names)
        names.append(name)
        term = name if k == 1 else f"{k} {name}"
        shown.append(term if i == 0 else ("− " if sg < 0 else "+ ") + term)
        v = sg * k * val
        vals.append(fr(v) if i == 0 else ("− " if v < 0 else "+ ") + fr(abs(v)))
        total += v
    expr = " ".join(shown)
    need(total.denominator in (1, 2, 3, 4, 6, 12) and abs(total) <= 40)
    return Q(f"Evaluate: {expr}.", total, "", [total + 1, total - F(1, 2), -total if total else F(1, 2), total + F(1, 4), total * 2 if total else F(3)],
             f"Using the values of the ratios for these angles, {expr} = {' '.join(vals)} = {fr(total)}.", frac=True)


TRIP = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61)]


@family(M, C, "Introduction to Trigonometry", "Finding the other ratios", "medium", n=330)
def m10_trig_ratio(r):
    p, b, h = r.pick(TRIP)
    if r.chance():
        p, b = b, p
    vals = {"sin": F(p, h), "cos": F(b, h), "tan": F(p, b), "cosec": F(h, p), "sec": F(h, b), "cot": F(b, p)}
    g, a = r.some(list(vals), 2)
    need({g, a} not in ({"sin", "cosec"}, {"cos", "sec"}, {"tan", "cot"}))
    others = [v for k, v in vals.items() if k not in (a,) and v != vals[a]]
    return Q(f"If {g} A = {fr(vals[g])}, where A is an acute angle, find the value of {a} A.", vals[a], "", r.mix(others)[:4],
             f"Take a right triangle in which the side opposite to A is {p}k, the adjacent side is {b}k and the hypotenuse is {h}k "
             f"({p}² + {b}² = {h}²). Then {a} A = {fr(vals[a])}.", frac=True)


@family(M, C, "Introduction to Trigonometry", "Trigonometric identities", "easy", n=150)
def m10_trig_identity(r):
    k, c = r.int(2, 15), r.int(1, 9)
    th = r.pick(["θ", "A", "α"])
    forms = [(f"{k} sec² {th} − {k} tan² {th}", k, "sec² θ − tan² θ = 1"), (f"{k} cosec² {th} − {k} cot² {th}", k, "cosec² θ − cot² θ = 1"),
             (f"{k} sin² {th} + {k} cos² {th}", k, "sin² θ + cos² θ = 1"), (f"{k} tan² {th} − {k} sec² {th}", -k, "sec² θ − tan² θ = 1"),
             (f"{k} sin² {th} + {k} cos² {th} + {c}", k + c, "sin² θ + cos² θ = 1"), (f"{k} cot² {th} − {k} cosec² {th}", -k, "cosec² θ − cot² θ = 1")]
    e, v, idn = r.pick(forms)
    return Q(f"Find the value of {e}.", v, "", [-v, 0, 1, v + 1 if v + 1 not in (0, 1) else v + 3, 2 * v],
             f"Using the identity {idn}, the expression equals {nf(v)}.")


@family(M, C, "Probability", "Probability of an event", "easy", n=900)
def m10_prob(r):
    t = r.int(1, 5)
    if t == 1:
        ev = r.pick([("a number greater than 4", 2), ("an even number", 3), ("a prime number", 3), ("a number less than 3", 2), ("a multiple of 3", 2),
                     ("a number greater than 2", 4), ("an odd prime number", 2), ("a composite number", 2), ("a number less than or equal to 5", 5)])
        p = F(ev[1], 6)
        return Q(f"A die is thrown once. Find the probability of getting {ev[0]}.", p, "", [1 - p, F(ev[1] + 1, 6), F(1, 6) if p != F(1, 6) else F(1, 3), F(1, 2) if p != F(1, 2) else F(2, 3)],
                 f"There are 6 equally likely outcomes and {ev[1]} of them are favourable, so P = {ev[1]}/6 = {fr(p)}.", frac=True)
    if t == 2:
        ev = r.pick([("a king", 4), ("a red card", 26), ("a face card", 12), ("a spade", 13), ("the queen of hearts", 1), ("a red king", 2), ("a black face card", 6),
                     ("an ace", 4), ("a card that is neither a king nor a queen", 44), ("a diamond", 13), ("a jack of a black suit", 2), ("a red face card", 6),
                     ("a card that is not an ace", 48), ("a ten", 4), ("a king or a queen", 8)])
        p = F(ev[1], 52)
        return Q(f"One card is drawn at random from a well-shuffled pack of 52 playing cards. Find the probability that it is {ev[0]}.", p, "",
                 [1 - p, F(ev[1], 26) if ev[1] < 26 else F(1, 4), F(1, 52) if ev[1] != 1 else F(1, 13), F(ev[1] + 4, 52)],
                 f"Number of favourable cards = {ev[1]} out of 52, so P = {ev[1]}/52 = {fr(p)}.", frac=True)
    if t == 3:
        cols = r.some(["red", "blue", "green", "white", "black", "yellow"], 3)
        ns = [r.int(2, 12) for _ in range(3)]
        tot = sum(ns)
        i = r.int(0, 2)
        neg = r.chance(0.35)
        fav = tot - ns[i] if neg else ns[i]
        p = F(fav, tot)
        thing = r.pick(["balls", "marbles"])
        return Q(f"A bag contains {ns[0]} {cols[0]}, {ns[1]} {cols[1]} and {ns[2]} {cols[2]} {thing}. One of them is taken out at random. "
                 f"Find the probability that it is {'not ' if neg else ''}{cols[i]}.", p, "", [1 - p, F(ns[(i + 1) % 3], tot), F(1, 3) if p != F(1, 3) else F(1, 2), F(fav, tot + 1)],
                 f"Total number of {thing} = {tot}. Favourable outcomes = {fav}, so P = {fav}/{tot}" + (f" = {fr(p)}." if p.denominator != tot else "."), frac=True)
    if t == 4:
        N = r.pick([20, 25, 30, 40, 50, 60, 100])
        kind = r.pick(["a multiple of {k}", "a perfect square", "a prime number", "divisible by both 2 and 3", "an even number"])
        k = r.int(3, 9)
        nums = range(1, N + 1)
        fav = {"a multiple of {k}": [n for n in nums if n % k == 0], "a perfect square": [n for n in nums if math.isqrt(n) ** 2 == n],
               "a prime number": [n for n in nums if n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))],
               "divisible by both 2 and 3": [n for n in nums if n % 6 == 0], "an even number": [n for n in nums if n % 2 == 0]}[kind]
        p = F(len(fav), N)
        return Q(f"Cards numbered 1 to {N} are put in a box and mixed well. One card is drawn at random. Find the probability that the number on it is {kind.format(k=k)}.",
                 p, "", [1 - p, F(len(fav) + 1, N), F(len(fav) - 1, N) if len(fav) > 1 else F(1, 2), F(len(fav), N + 1)],
                 f"Favourable numbers: {len(fav)} out of {N}, so P = {len(fav)}/{N}" + (f" = {fr(p)}." if p.denominator != N else "."), frac=True)
    s = r.int(2, 12)
    fav = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
    p = F(fav, 36)
    return Q(f"Two dice are thrown together. Find the probability that the sum of the numbers on them is {s}.", p, "",
             [F(fav + 1, 36), F(1, 6) if p != F(1, 6) else F(1, 12), F(s, 36) if F(s, 36) != p else F(1, 4), F(fav, 12) if fav > 1 else F(1, 9)],
             f"There are 36 outcomes, of which {fav} give a sum of {s}. So P = {fav}/36" + (f" = {fr(p)}." if p.denominator != 36 else "."), frac=True)


@family(M, C, "Statistics", "Mean, median and mode of grouped data", "medium", n=700)
def m10_grouped(r):
    t = r.int(1, 3)
    h, lo, n = r.pick([5, 10, 10, 20]), r.pick([0, 10, 20, 100]), r.pick([5, 5, 6])
    fs = [r.int(2, 14) for _ in range(n)]
    cls = [(lo + i * h, lo + (i + 1) * h) for i in range(n)]
    table = "; ".join(f"{a}–{b}: {f}" for (a, b), f in zip(cls, fs))
    N = sum(fs)
    if t == 1:
        mean = F(sum(f * (a + b) for (a, b), f in zip(cls, fs)), 2 * N)
        need(mean.denominator in (1, 2, 4, 5, 10))
        return Q(f"Find the mean of the following frequency distribution (class interval: frequency) — {table}.", float(mean) if mean.denominator > 1 else int(mean), "",
                 [float(mean) + h / 2, float(mean) - h / 2, float(mean) + 1, (cls[0][0] + cls[-1][1]) / 2 if (cls[0][0] + cls[-1][1]) / 2 != mean else float(mean) + 2],
                 f"Using the class marks, Σfx = {sum(f * (a + b) for (a, b), f in zip(cls, fs)) // 2 if sum(f * (a + b) for (a, b), f in zip(cls, fs)) % 2 == 0 else nf(sum(f * (a + b) for (a, b), f in zip(cls, fs)) / 2)} "
                 f"and Σf = {N}. Mean = Σfx/Σf = {nf(float(mean))}.", noint=True)
    if t == 2:
        i = r.int(1, n - 2)
        fs[i] = max(fs) + r.int(2, 6)
        table = "; ".join(f"{a}–{b}: {f}" for (a, b), f in zip(cls, fs))
        f0, f1, f2 = fs[i - 1], fs[i], fs[i + 1]
        mode = F(cls[i][0]) + F(f1 - f0, 2 * f1 - f0 - f2) * h
        need(mode.denominator in (1, 2, 4, 5, 10))
        return Q(f"Find the mode of the following frequency distribution (class interval: frequency) — {table}.", float(mode) if mode.denominator > 1 else int(mode), "",
                 [(cls[i][0] + cls[i][1]) / 2 if F(cls[i][0] + cls[i][1], 2) != mode else float(mode) + 1.5, float(mode) + h / 2, cls[i][0] if cls[i][0] != mode else cls[i][1], float(mode) - 1],
                 f"The modal class is {cls[i][0]}–{cls[i][1]} (highest frequency {f1}). Mode = l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h "
                 f"= {cls[i][0]} + [({f1} − {f0})/({2 * f1} − {f0} − {f2})] × {h} = {nf(float(mode))}.", noint=True)
    need(N % 2 == 0)
    cf, i = 0, 0
    while cf + fs[i] < N / 2:
        cf += fs[i]
        i += 1
    med = F(cls[i][0]) + F(N // 2 - cf, fs[i]) * h
    need(med.denominator in (1, 2, 4, 5, 10) and 0 < i < n - 1)
    return Q(f"Find the median of the following frequency distribution (class interval: frequency) — {table}.", float(med) if med.denominator > 1 else int(med), "",
             [(cls[i][0] + cls[i][1]) / 2 if F(cls[i][0] + cls[i][1], 2) != med else float(med) + 1.5, float(med) + h / 2, float(med) - 2, cls[i][1] if cls[i][1] != med else cls[i][0]],
             f"N = {N}, so N/2 = {N // 2}. The median class is {cls[i][0]}–{cls[i][1]} (cumulative frequency before it = {cf}, f = {fs[i]}). "
             f"Median = l + [(N/2 − cf)/f] × h = {cls[i][0]} + [({N // 2} − {cf})/{fs[i]}] × {h} = {nf(float(med))}.", noint=True)
