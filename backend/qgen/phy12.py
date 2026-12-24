"""Physics, Class 12 — electricity, magnetism, optics and modern physics."""
import math

from . import fig
from .core import Fraction as F
from .core import Q, eqs, family, fr, need, nf, ordinal, sig, sup
from .m9g import triple

P, C = "Physics", 12
K9 = "(1/4πε₀ = 9 × 10⁹ N m²/C².)"
SERIES2 = [(3, 6), (4, 12), (6, 12), (10, 15), (20, 30), (4, 4), (6, 6), (8, 8), (12, 4), (10, 10), (6, 3), (20, 5), (30, 6), (12, 24), (15, 30), (9, 18),
           (2, 2), (10, 40), (15, 10), (30, 20), (24, 8), (18, 9), (60, 30), (60, 40), (12, 12), (20, 20), (5, 20), (40, 10), (14, 35), (21, 28)]
SERIES3 = [(6, 6, 6), (12, 6, 4), (3, 6, 2), (30, 20, 12), (4, 4, 2), (10, 10, 5), (9, 9, 9), (12, 12, 6), (20, 30, 12), (8, 8, 4), (15, 30, 10), (6, 12, 4)]


def inv_sum(xs):
    return 1 / sum(F(1, x) for x in xs)


def pi_sci(x, e0):
    """x·π × 10^e0 written like 4π × 10⁻⁵."""
    e = math.floor(math.log10(x) + 1e-12)
    m = nf(round(x / 10 ** e, 6))
    return f"{'' if m == '1' else m}π × 10{sup(e0 + e)}"


def net(r, unit, cap=False):
    """A two- or three-element network: (kind, values, figure, description, value between A and B, working)."""
    kind = r.pick(["series", "parallel", "mixed"])
    par = (lambda xs: sum(xs)) if cap else inv_sum                  # capacitors add in parallel, resistors in series
    ser = inv_sum if cap else (lambda xs: sum(xs))
    word = "capacitors" if cap else "resistors"
    if kind == "mixed":
        a, b = r.pick(SERIES2)
        if cap:                                                       # C1 in series with (C2 ∥ C3), C2 + C3 = b
            c2 = r.int(1, b - 1)
            vals, inner = [a, c2, b - c2], b
        else:                                                         # R1 in series with (R2 ∥ R3)
            c2, c3 = r.pick(SERIES2)
            vals, inner = [a, c2, c3], inv_sum([c2, c3])
        total = ser([vals[0], inner])
        desc = (f"a {vals[0]} {unit} {word[:-1]} is joined in series with a parallel combination of {vals[1]} {unit} and {vals[2]} {unit}")
        work = (f"The parallel pair is equivalent to {nf(inner)} {unit}. With {vals[0]} {unit} in series, the total is {nf(total)} {unit}.")
    else:
        vals = list(r.pick(SERIES2 + SERIES3))
        total = (ser if kind == "series" else par)(vals)
        lst = ", ".join(f"{v} {unit}" for v in vals[:-1]) + f" and {vals[-1]} {unit}"
        desc = f"{word} of {lst} are joined in {kind}"
        if (kind == "series") != cap:
            work = f"The values add: {' + '.join(str(v) for v in vals)} = {nf(total)} {unit}."
        else:
            work = f"1/{'C' if cap else 'R'} = {' + '.join(f'1/{v}' for v in vals)}, which gives {nf(total)} {unit}."
    svg = fig.network(kind, [f"{v} {unit}" for v in vals], cap=cap)
    alt = f"A network between two terminals A and B in which {desc}."
    return kind, vals, svg, alt, desc, total, work


# ----------------------------------------------------------------------------- electrostatics
@family(P, C, "Electric Charges and Fields", "Coulomb's law and electric field", "medium", n=1300)
def p12_coulomb(r):
    k = r.int(1, 5)
    if k == 1:
        q1, q2, d = r.int(1, 10), r.int(1, 10), r.pick([10, 20, 30, 50, 60, 100])
        Fv = 9e-3 * q1 * q2 / (d / 100) ** 2
        return Q(f"Two point charges of {q1} μC and {q2} μC are placed {d} cm apart in air. Find the force between them. {K9}", Fv, "N", [Fv / 100, Fv * 10, Fv / 2],
                 f"F = kq₁q₂/r² = (9 × 10⁹ × {q1} × 10⁻⁶ × {q2} × 10⁻⁶)/({nf(d / 100)})² = {nf(Fv)} N.")
    if k == 2:
        j, (pre, e) = r.int(1, 25), r.pick([("μC", 13), ("nC", 10), ("mC", 16)])
        n = j * 10 ** e
        return Q(f"How many electrons must be removed from a neutral body to give it a charge of {nf(1.6 * j)} {pre}? (e = 1.6 × 10⁻¹⁹ C.)", n, "",
                 [n * 10, n // 10, n * 1.6], f"n = q/e = ({nf(1.6 * j)} × 10{sup(e - 19)})/(1.6 × 10⁻¹⁹) = {nf(n)}.")
    if k == 3:
        q, d = r.int(1, 20), r.pick([10, 20, 30, 50, 100, 150, 200, 300])
        E = 9 * q / (d / 100) ** 2
        far = f"{d} cm" if d < 100 else f"{nf(d / 100)} m"
        return Q(f"Find the electric field at a point {far} away from a point charge of {q} nC in air. {K9}", E, "N/C", [E / 100, E * (d / 100), E * 2],
                 f"E = kq/r² = (9 × 10⁹ × {q} × 10⁻⁹)/({nf(d / 100)})² = {nf(E)} N/C.")
    if k == 4:
        q, E = r.int(1, 20), r.pick([200, 500, 1000, 2000, 2500, 4000, 5000, 20000, 50000])
        return Q(f"A charge of {q} μC is placed in a uniform electric field of {E} N/C. Find the force acting on it.", q * E * 1e-6, "N",
                 [q * E * 1e-3, q * E * 1e-9, q * E * 2e-6], f"F = qE = {q} × 10⁻⁶ × {E} = {nf(q * E * 1e-6)} N.")
    F0, d = r.int(1, 30) * 36, r.pick([6, 10, 12, 18, 20, 30, 60])
    how, d2, mult = r.pick([("doubled", 2 * d, F(1, 4)), ("halved", d // 2, 4), ("trebled", 3 * d, F(1, 9)), ("reduced to one-third", d // 3, 9)])
    need(d % 6 == 0 or how in ("doubled", "trebled"))
    return Q(f"Two point charges repel each other with a force of {F0} mN when they are {d} cm apart. Find the force between them when the separation is {d2} cm.",
             F0 * mult, "mN", [F0 * mult * 2, F0 / mult if mult != 1 else F0, F0 * (mult ** 0.5)],
             f"F ∝ 1/r². The distance is {how}, so the force is multiplied by {fr(mult)}: F′ = {F0} × {fr(mult)} = {nf(F0 * mult)} mN.")


@family(P, C, "Electric Charges and Fields", "Electric flux and dipoles", "medium", n=800)
def p12_flux(r):
    k = r.int(1, 4)
    if k == 1:
        j, (pre, e) = r.int(1, 12), r.pick([("μC", 6), ("nC", 3)])
        face = r.chance()
        need(not face or j % 3 == 0)
        phi = j * 10 ** e
        return Q(f"A point charge of {nf(8.85 * j)} {pre} is placed at the centre of a cube. Find the electric flux through "
                 f"{'one face of the cube' if face else 'the whole surface of the cube'}. (ε₀ = 8.85 × 10⁻¹² C²/N m².)", phi / 6 if face else phi, "N m²/C",
                 [phi if face else phi / 6, phi * 6 if not face else phi / 3, phi / 2 if not face else phi / 12],
                 f"Total flux = q/ε₀ = ({nf(8.85 * j)} × 10{sup(e - 12)})/(8.85 × 10⁻¹²) = {nf(phi)} N m²/C." +
                 (f" By symmetry each of the six faces gets one-sixth of it: {nf(phi / 6)} N m²/C." if face else ""))
    if k == 2:
        E, A, th = r.pick([100, 200, 300, 400, 500, 1000, 2000, 5000]), r.pick([0.01, 0.02, 0.05, 0.1, 0.2, 0.25, 0.5, 1, 2]), r.pick([0, 60])
        phi = E * A * (1 if th == 0 else 0.5)
        how = "held at right angles to the field" if th == 0 else "whose normal makes an angle of 60° with the field"
        return Q(f"A uniform electric field of {E} N/C passes through a plane surface of area {nf(A)} m² {how}. Find the electric flux through the surface.",
                 phi, "N m²/C", [E * A * (0.5 if th == 0 else 1), phi * 2 if th else phi / 4, E / A],
                 f"Φ = EA cos θ = {E} × {nf(A)} × {'1' if th == 0 else '½'} = {nf(phi)} N m²/C.")
    if k == 3:
        q, d = r.int(1, 20), r.pick([0.5, 1, 2, 2.5, 4, 5, 10])
        p = q * d * 1e-8
        return Q(f"Two charges of +{q} μC and −{q} μC are {nf(d)} cm apart. Find the electric dipole moment of the pair.", p, "C m", [p * 100, p / 2, p * 10],
                 f"p = q × 2a = {q} × 10⁻⁶ × {nf(d)} × 10⁻² = {nf(p)} C m.")
    a, b, th = r.int(1, 9), r.int(1, 9), r.pick([30, 90])
    t = a * b * 1e-4 * (0.5 if th == 30 else 1)
    return Q(f"An electric dipole of moment {a} × 10⁻⁸ C m is held at an angle of {th}° to a uniform electric field of {b} × 10⁴ N/C. Find the torque acting on it.",
             t, "N m", [a * b * 1e-4 * (1 if th == 30 else 0.5), t * 10, t / 10],
             f"τ = pE sin θ = {a} × 10⁻⁸ × {b} × 10⁴ × {'½' if th == 30 else '1'} = {nf(t)} N m.")


@family(P, C, "Electrostatic Potential and Capacitance", "Electric potential", "medium", n=1100)
def p12_potential(r):
    k = r.int(1, 5)
    if k == 1:
        q, d = r.int(1, 30), r.pick([5, 10, 15, 20, 30, 50, 60, 90, 100])
        V = F(9 * q * 100, d)
        return Q(f"Find the electric potential at a point {d} cm from a point charge of {q} nC in air. {K9}", V, "V", [V * 100 / d, V / 100, V * 2],
                 f"V = kq/r = (9 × 10⁹ × {q} × 10⁻⁹)/{nf(d / 100)} = {nf(V)} V.")
    if k == 2:
        q, V = r.int(1, 50), r.pick([6, 9, 12, 20, 50, 100, 200, 220, 500, 1000])
        return Q(f"How much work is done in moving a charge of {q} μC between two points that have a potential difference of {V} V?", q * V * 1e-6, "J",
                 [q * V * 1e-3, q / V * 1e-6, q * V * 2e-6], f"W = qV = {q} × 10⁻⁶ × {V} = {nf(q * V * 1e-6)} J.")
    if k == 3:
        V, d = r.pick([6, 12, 50, 100, 200, 300, 500, 1000]), r.pick([0.5, 1, 2, 2.5, 4, 5, 10])
        E = V / d * 1000
        return Q(f"A potential difference of {V} V is applied across two parallel plates {nf(d)} mm apart. Find the electric field between the plates.", E, "V/m",
                 [V / d, V * d, E / 10], f"E = V/d = {V}/({nf(d)} × 10⁻³) = {nf(E)} V/m.")
    if k == 4:
        q1, q2, d = r.int(1, 12), r.int(-12, 12), r.pick([20, 40, 60, 100, 200])
        need(q2 != 0 and q1 + q2 != 0)
        V = F(18 * (q1 + q2) * 100, d)
        return Q(f"Two point charges of {q1} nC and {nf(q2)} nC are {d} cm apart in air. Find the electric potential at the point midway between them. {K9}",
                 V, "V", [V / 2, F(18 * (q1 - q2) * 100, d), V * 2],
                 f"Each charge is {nf(d / 200)} m from the midpoint, so V = k(q₁ + q₂)/r = (9 × 10⁹ × {nf(q1 + q2)} × 10⁻⁹)/{nf(d / 200)} = {nf(V)} V.")
    V = r.pick([50, 100, 200, 250, 500, 1000, 2000, 5000, 10000, 20000])
    who, z = r.pick([("An electron", 1), ("A proton", 1), ("An α-particle", 2)])
    return Q(f"{who} is accelerated from rest through a potential difference of {V} V. Find the kinetic energy it gains, in joules. (e = 1.6 × 10⁻¹⁹ C.)",
             z * 1.6e-19 * V, "J", [z * 1.6e-19 * V * 10, 1.6e-19 * V / 2, 1.6e-19 / V],
             f"Kinetic energy gained = qV = {'2 × ' if z == 2 else ''}1.6 × 10⁻¹⁹ × {V} = {nf(z * 1.6e-19 * V)} J.")


@family(P, C, "Electrostatic Potential and Capacitance", "Capacitors", "medium", n=1500)
def p12_capacitor(r):
    k = r.int(1, 6)
    C0, V = r.pick([1, 2, 4, 5, 10, 20, 25, 40, 50, 100]), r.pick([6, 10, 12, 20, 50, 100, 200, 400, 500])
    if k == 1:
        return Q(f"A {C0} μF capacitor is connected to a {V} V battery. Find the charge stored on the capacitor.", C0 * V, "μC", [C0 * V / 2, F(V, C0), C0 * V * 2],
                 f"Q = CV = {C0} μF × {V} V = {C0 * V} μC.")
    if k == 2:
        U = 0.5 * C0 * 1e-6 * V * V
        return Q(f"A {C0} μF capacitor is charged to a potential difference of {V} V. Find the energy stored in it.", U, "J", [U * 2, C0 * 1e-6 * V, U * 1000],
                 f"U = ½CV² = ½ × {C0} × 10⁻⁶ × {V}² = {nf(U)} J.")
    if k in (3, 4):
        kind, vals, svg, alt, desc, total, work = net(r, "μF", cap=True)
        return Q(f"In the figure, {desc} between the points A and B. Find the equivalent capacitance between A and B.", total, "μF",
                 [sum(vals), inv_sum(vals), total * 2], work, fig=svg, alt=alt)
    if k == 5:
        K = r.pick([2, 2.5, 3, 4, 5, 6, 8])
        return Q(f"An air-filled parallel plate capacitor has a capacitance of {C0} μF. Find its capacitance when the space between the plates is completely filled "
                 f"with a material of dielectric constant {nf(K)}.", C0 * K, "μF", [C0 / K, C0 + K, C0 * K * 2], f"C = KC₀ = {nf(K)} × {C0} = {nf(C0 * K)} μF.")
    A, d = r.pick([10, 20, 50, 100, 200, 400, 500]), r.pick([0.5, 1, 2, 2.5, 4, 5])
    Cp = 0.885 * A / d
    return Q(f"The plates of an air-filled parallel plate capacitor each have an area of {A} cm² and are {nf(d)} mm apart. Find its capacitance. "
             "(ε₀ = 8.85 × 10⁻¹² F/m.)", Cp, "pF", [Cp * 10, Cp / 10, Cp * 2],
             f"C = ε₀A/d = (8.85 × 10⁻¹² × {A} × 10⁻⁴)/({nf(d)} × 10⁻³) = {nf(Cp * 1e-12)} F = {nf(Cp)} pF.")


@family(P, C, "Electrostatic Potential and Capacitance", "Sharing of charge between capacitors", "hard", n=600)
def p12_cap_share(r):
    C1, C2, V1 = r.pick([1, 2, 3, 4, 5, 6, 8, 10, 12, 20]), r.pick([1, 2, 3, 4, 5, 6, 8, 10, 12, 20]), r.pick([10, 20, 30, 50, 60, 100, 120, 200, 300])
    V = F(C1 * V1, C1 + C2)
    base = (f"A {C1} μF capacitor charged to {V1} V is disconnected from the battery and then connected across an uncharged {C2} μF capacitor. ")
    if r.chance():
        return Q(base + "Find the common potential difference across the two capacitors.", V, "V", [F(V1, 2) if C1 != C2 else V1, F(C2 * V1, C1 + C2) if C1 != C2 else V1 * 2, V1],
                 f"Charge is conserved: {C1} × {V1} = ({C1} + {C2})V, so V = {nf(V)} V.")
    Ui, Uf = F(C1 * V1 * V1, 2), F(C1 + C2, 2) * V * V
    loss = (Ui - Uf) / 1000
    return Q(base + "Find the energy lost in the process.", loss, "mJ", [Ui / 1000, Uf / 1000, loss * 2],
             f"Common potential = ({C1} × {V1})/({C1} + {C2}) = {nf(V)} V. Initial energy = ½ × {C1} × 10⁻⁶ × {V1}² = {nf(Ui / 1000)} mJ; "
             f"final energy = ½ × {C1 + C2} × 10⁻⁶ × ({nf(V)})² = {nf(Uf / 1000)} mJ. Energy lost = {nf(loss)} mJ.")


# ----------------------------------------------------------------------------- current electricity
@family(P, C, "Current Electricity", "Ohm's law, resistivity and power", "easy", n=1500)
def p12_ohm(r):
    k = r.int(1, 6)
    if k == 1:
        R, I = r.pick([2, 4, 5, 8, 10, 12, 20, 25, 40, 50, 100, 200, 440, 1000]), r.pick([0.1, 0.2, 0.25, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5])
        need(R * I <= 240)                               # cells, batteries and the mains
        if r.chance():
            return Q(f"A potential difference of {nf(R * I)} V is applied across a resistor of {R} Ω. Find the current through it.", I, "A", [R * I * R, I * 2, I / 2],
                     f"I = V/R = {nf(R * I)}/{R} = {nf(I)} A.")
        return Q(f"A current of {nf(I)} A flows through a wire when a potential difference of {nf(R * I)} V is applied across it. Find the resistance of the wire.",
                 R, "Ω", [R * I * I, R * 2, R / 2], f"R = V/I = {nf(R * I)}/{nf(I)} = {R} Ω.")
    if k == 2:
        mat, a = r.pick([("copper", 1.7), ("aluminium", 2.7), ("nichrome", 100), ("constantan", 49), ("manganin", 44), ("tungsten", 5.6), ("iron", 10)])
        l, A = r.pick([1, 2, 5, 10, 20, 50, 100]), r.pick([0.1, 0.2, 0.5, 1, 2])
        R = a * l / (100 * A)
        return Q(f"Find the resistance of a {mat} wire {l} m long with a cross-sectional area of {nf(A)} mm². (Resistivity of {mat} = {nf(a * 1e-8)} Ω m.)", R, "Ω",
                 [R * 10, R / 10, R * A * A], f"R = ρl/A = ({nf(a * 1e-8)} × {l})/({nf(A)} × 10⁻⁶) = {nf(R)} Ω.")
    if k == 3:
        R0 = r.int(1, 40)
        how, mult, why = r.pick([
            ("stretched uniformly to double its length", 4, "The length doubles and the area halves, so R becomes 4 times"),
            ("stretched uniformly to three times its length", 9, "The length trebles and the area becomes one-third, so R becomes 9 times"),
            ("stretched uniformly to four times its length", 16, "The length becomes 4 times and the area one-quarter, so R becomes 16 times"),
            ("doubled on itself", F(1, 4), "The length halves and the area doubles, so R becomes one-quarter"),
            ("cut into two equal parts which are then joined in parallel", F(1, 4), "Each half has resistance R/2, and two of them in parallel give R/4"),
            ("cut into three equal parts which are then joined in parallel", F(1, 9), "Each part has resistance R/3, and three of them in parallel give R/9")])
        R0 = R0 * mult.denominator if isinstance(mult, F) else R0
        return Q(f"A wire of resistance {R0} Ω is {how}. Find its new resistance.", R0 * mult, "Ω", [R0 * (2 if mult > 1 else F(1, 2)), R0, R0 * mult * 2],
                 f"{why}: {R0} × {fr(mult)} = {nf(R0 * mult)} Ω.")
    if k == 4:
        I, t = r.pick([0.2, 0.5, 1, 1.5, 2, 3, 4, 5, 10]), r.pick([10, 20, 30, 60, 120, 300, 600])
        return Q(f"A current of {nf(I)} A flows through a conductor for {t} s. How much charge passes through any cross-section of the conductor?", I * t, "C",
                 [I / t, I * t * 60, I * t / 2], f"Q = It = {nf(I)} × {t} = {nf(I * t)} C.")
    if k == 5:
        Pw, V = r.pick([(100, 220), (1000, 220), (500, 250), (200, 200), (40, 200), (60, 240), (100, 200), (25, 200), (2000, 250), (1000, 250), (100, 250), (40, 240),
                        (1000, 200), (500, 200), (2000, 200), (1100, 220), (2200, 220), (440, 220), (880, 220), (50, 200), (60, 120), (100, 110), (1210, 220), (55, 220)])
        thing = r.pick(["bulb", "lamp"]) if Pw <= 200 else r.pick(["heater", "electric iron", "geyser", "kettle"])
        if r.chance():
            return Q(f"An electric {thing} is rated {Pw} W, {V} V. Find its resistance when it is working.", F(V * V, Pw), "Ω", [F(V, Pw) * 100, F(Pw, V), F(V * V, Pw) * 2],
                     f"R = V²/P = {V}²/{Pw} = {nf(F(V * V, Pw))} Ω.")
        return Q(f"An electric {thing} is rated {Pw} W, {V} V. Find the current it draws when connected to a {V} V supply.", F(Pw, V), "A", [F(V, Pw), F(Pw, V) * 2, Pw * V],
                 f"I = P/V = {Pw}/{V} = {nf(F(Pw, V))} A.")
    I, R, t = r.pick([0.5, 1, 2, 3, 4, 5]), r.pick([2, 5, 10, 20, 50, 100]), r.pick([10, 30, 60, 120, 300])
    return Q(f"A current of {nf(I)} A flows through a resistor of {R} Ω for {t} s. Find the heat produced in the resistor.", I * I * R * t, "J",
             [I * R * t, I * I * R, I * I * R * t / 2], f"H = I²Rt = ({nf(I)})² × {R} × {t} = {nf(I * I * R * t)} J.")


@family(P, C, "Current Electricity", "Combination of resistors and cells", "medium", n=1500)
def p12_circuits(r):
    k = r.int(1, 6)
    if k <= 3:
        kind, vals, svg, alt, desc, total, work = net(r, "Ω")
        if k == 3:
            V = r.pick([2, 3, 4, 6, 10, 12, 20, 24, 30, 60])
            I = F(V) / total
            return Q(f"In the figure, {desc} between the points A and B. A battery of emf {V} V and negligible internal resistance is connected across AB. "
                     "Find the current drawn from the battery.", I, "A", [F(V) / sum(vals), I * 2, I / 2],
                     f"{work} Current = V/R = {V}/{nf(total)} = {nf(I)} A.", fig=svg, alt=alt)
        return Q(f"In the figure, {desc} between the points A and B. Find the equivalent resistance between A and B.", total, "Ω",
                 [sum(vals) if kind != "series" else inv_sum(vals), total * 2, inv_sum(vals) if kind == "mixed" else total / 2], work, fig=svg, alt=alt)
    if k == 4:
        E, rr, R = r.pick([1.5, 2, 3, 6, 9, 12, 24]), r.pick([0.5, 1, 2]), r.pick([1, 2, 2.5, 4, 5, 5.5, 7, 9, 10, 11, 23])
        I = F(int(E * 2), 2) / (F(int(R * 2), 2) + F(int(rr * 2), 2))
        if r.chance():
            return Q(f"A cell of emf {nf(E)} V and internal resistance {nf(rr)} Ω is connected to a resistor of {nf(R)} Ω. Find the current in the circuit.", I, "A",
                     [F(int(E * 2), int(R * 2)), I * 2, I / 2], f"I = E/(R + r) = {nf(E)}/({nf(R)} + {nf(rr)}) = {nf(I)} A.")
        Vt = I * F(int(R * 2), 2)
        return Q(f"A cell of emf {nf(E)} V and internal resistance {nf(rr)} Ω is connected to a resistor of {nf(R)} Ω. Find the terminal potential difference of the cell.",
                 Vt, "V", [E, I * F(int(rr * 2), 2), Vt / 2],
                 f"I = E/(R + r) = {nf(E)}/({nf(R)} + {nf(rr)}) = {nf(I)} A. Terminal potential difference = IR = {nf(I)} × {nf(R)} = {nf(Vt)} V.")
    if k == 5:
        R1, R2, V = r.int(1, 30), r.int(1, 30), r.pick([6, 9, 10, 12, 20, 24, 30, 60, 100, 120, 220])
        V2 = F(V * R2, R1 + R2)
        need(R1 != R2)
        return Q(f"Resistors of {R1} Ω and {R2} Ω are connected in series across a {V} V supply. Find the potential difference across the {R2} Ω resistor.", V2, "V",
                 [F(V * R1, R1 + R2), F(V, 2), V], f"Current = {V}/({R1} + {R2}) = {nf(F(V, R1 + R2))} A. Potential difference across {R2} Ω = {nf(F(V, R1 + R2))} × {R2} = {nf(V2)} V.")
    R1, R2 = r.pick(SERIES2)
    I = r.pick([1, 1.5, 2, 3, 4.5, 5, 6, 9, 10, 12]) * 1.0
    I1 = F(int(I * 2), 2) * F(R2, R1 + R2)
    need(R1 != R2)
    return Q(f"A current of {nf(I)} A divides between two resistors of {R1} Ω and {R2} Ω connected in parallel. Find the current through the {R1} Ω resistor.", I1, "A",
             [F(int(I * 2), 2) * F(R1, R1 + R2), F(int(I * 2), 4), I], f"In parallel the current divides inversely as the resistances: I₁ = I × R₂/(R₁ + R₂) = {nf(I)} × {R2}/{R1 + R2} = {nf(I1)} A.")


@family(P, C, "Current Electricity", "Bridges, cells and temperature dependence", "medium", n=1000)
def p12_bridge(r):
    k = r.int(1, 4)
    if k == 1:
        Pp, Qq, Rr = r.pick([2, 3, 4, 5, 6, 10, 12, 15, 20]), r.pick([2, 3, 4, 5, 6, 10, 12, 15, 20]), r.pick([3, 4, 6, 8, 9, 10, 12, 15, 18, 20, 30])
        S = F(Qq * Rr, Pp)
        need(Pp != Qq)
        return Q(f"In a Wheatstone bridge the arms P, Q and R have resistances {Pp} Ω, {Qq} Ω and {Rr} Ω. What must the resistance S of the fourth arm be "
                 "for the bridge to be balanced (P/Q = R/S)?", S, "Ω", [F(Pp * Rr, Qq), F(Pp * Qq, Rr), S * 2], f"S = QR/P = ({Qq} × {Rr})/{Pp} = {nf(S)} Ω.")
    if k == 2:
        l, R = r.pick([20, 25, 30, 40, 50, 60, 70, 75, 80]), r.pick([2, 3, 4, 5, 6, 8, 10, 12, 15, 20])
        X = F(R * (100 - l), l)
        return Q(f"In a metre bridge a resistance of {R} Ω is placed in the left gap and an unknown resistance X in the right gap. The balance point is found "
                 f"{l} cm from the left end of the wire. Find X.", X, "Ω", [F(R * l, 100 - l) if l != 50 else R * 2, F(R * l, 100), F(R * 100, l)],
                 f"At balance R/X = l/(100 − l), so X = R(100 − l)/l = ({R} × {100 - l})/{l} = {nf(X)} Ω.")
    if k == 3:
        E1, E2, r1, r2, R = r.pick([6, 9, 10, 12, 20, 24]), r.pick([2, 3, 4, 5, 6]), r.pick([0.5, 1, 2]), r.pick([0.5, 1, 2]), r.pick([2, 3, 4, 5, 6, 7, 8, 10])
        aid = r.chance()
        need(E1 > E2)
        I = F(E1 + E2 if aid else E1 - E2) / F(int((R + r1 + r2) * 2), 2)
        return Q(f"Two cells of emf {E1} V and {E2} V, with internal resistances {nf(r1)} Ω and {nf(r2)} Ω, are joined in series so that they "
                 f"{'help' if aid else 'oppose'} each other, and the combination is connected to a {R} Ω resistor. Find the current in the circuit.", I, "A",
                 [F(E1 - E2 if aid else E1 + E2) / F(int((R + r1 + r2) * 2), 2), F(E1 + E2 if aid else E1 - E2, R), I / 2],
                 f"Net emf = {E1} {'+' if aid else '−'} {E2} = {E1 + E2 if aid else E1 - E2} V and total resistance = {R} + {nf(r1)} + {nf(r2)} = {nf(R + r1 + r2)} Ω. "
                 f"I = {E1 + E2 if aid else E1 - E2}/{nf(R + r1 + r2)} = {nf(I)} A.")
    R0, a, dT = r.pick([10, 20, 25, 40, 50, 100, 200]), r.pick([2, 2.5, 4, 5]), r.pick([20, 40, 50, 80, 100, 200])
    Rt = R0 * (1 + a * dT / 1000)
    return Q(f"A wire has a resistance of {R0} Ω at 0 °C. Find its resistance at {dT} °C if the temperature coefficient of resistance of its material is "
             f"{nf(a)} × 10⁻³ per °C.", Rt, "Ω", [R0 * a * dT / 1000, R0 * (1 - a * dT / 1000), Rt + R0 / 10],
             f"R = R₀(1 + αΔT) = {R0} × (1 + {nf(a)} × 10⁻³ × {dT}) = {nf(Rt)} Ω.")


@family(P, C, "Current Electricity", "Grouping of cells", "hard", n=600)
def p12_cells(r):
    n, E, rr, R = r.int(2, 10), r.pick([1.5, 2]), r.pick([0.1, 0.2, 0.25, 0.5, 1]), r.pick([1, 2, 3, 4, 5, 8, 10])
    ser = r.chance()
    Ef, rf, Rf = F(int(E * 2), 2), F(int(rr * 100), 100), F(R)
    I = n * Ef / (Rf + n * rf) if ser else Ef / (Rf + rf / n)
    need(I.denominator in (1, 2, 4, 5, 8, 10, 20, 25))
    base = f"{n} identical cells, each of emf {nf(E)} V and internal resistance {nf(rr)} Ω, are connected in {'series' if ser else 'parallel'} and the battery so formed is joined to a {R} Ω resistor. "
    work = (f"Total emf = {n} × {nf(E)} = {nf(n * Ef)} V and total internal resistance = {n} × {nf(rr)} = {nf(n * rf)} Ω. I = {nf(n * Ef)}/({R} + {nf(n * rf)}) = {nf(I)} A."
            if ser else f"The emf of the battery is {nf(E)} V and its internal resistance is {nf(rr)}/{n} = {nf(rf / n)} Ω. I = {nf(E)}/({R} + {nf(rf / n)}) = {nf(I)} A.")
    if r.chance():
        return Q(base + "Find the current through the resistor.", I, "A", [n * Ef / Rf if ser else Ef / Rf, Ef / (Rf + rf), I / 2], work)
    Pw = I * I * Rf
    need(Pw.denominator in (1, 2, 4, 5, 8, 10, 16, 20, 25, 50, 100))
    return Q(base + "Find the power dissipated in the resistor.", Pw, "W", [I * Rf, Pw * 2, I * I], work + f" Power = I²R = ({nf(I)})² × {R} = {nf(Pw)} W.")


# ----------------------------------------------------------------------------- magnetism
@family(P, C, "Moving Charges and Magnetism", "Force on moving charges and currents", "medium", n=1300)
def p12_mag_force(r):
    k = r.int(1, 5)
    if k == 1:
        a, b, th = r.int(1, 9), r.pick([0.1, 0.2, 0.25, 0.5, 1, 1.5, 2]), r.pick([90, 90, 30])
        who = r.pick(["A proton", "An electron"])
        Fv = 1.6e-13 * a * b * (1 if th == 90 else 0.5)
        how = "at right angles to the field" if th == 90 else "in a direction making an angle of 30° with the field"
        return Q(f"{who} moving at {a} × 10⁶ m/s enters a uniform magnetic field of {nf(b)} T {how}. Find the magnetic force on it. (Charge = 1.6 × 10⁻¹⁹ C.)",
                 Fv, "N", [Fv * 2 if th == 30 else Fv / 2, Fv * 10, Fv / 10],
                 f"F = qvB sin θ = 1.6 × 10⁻¹⁹ × {a} × 10⁶ × {nf(b)} × {'1' if th == 90 else '½'} = {nf(Fv)} N.")
    if k == 2:
        if r.chance():
            a, b = r.int(1, 9), r.int(1, 12)
            rad = sig(9.1e-31 * a * 1e7 / (1.6e-19 * b * 1e-4) * 100)
            return Q(f"An electron moving at {a} × 10⁷ m/s enters a uniform magnetic field of {b} × 10⁻⁴ T at right angles to the field. Find the radius of its circular path. "
                     "(m = 9.1 × 10⁻³¹ kg, e = 1.6 × 10⁻¹⁹ C.)", rad, "cm", [rad * 10, rad / 10, rad * 2],
                     f"r = mv/(eB) = (9.1 × 10⁻³¹ × {a} × 10⁷)/(1.6 × 10⁻¹⁹ × {b} × 10⁻⁴) {eqs(rad)} {nf(rad / 100)} m = {nf(rad)} cm.")
        a, b = r.int(1, 9), r.pick([0.1, 0.2, 0.25, 0.5, 1])
        rad = sig(1.67e-27 * a * 1e6 / (1.6e-19 * b) * 100)
        return Q(f"A proton moving at {a} × 10⁶ m/s enters a uniform magnetic field of {nf(b)} T at right angles to the field. Find the radius of its circular path. "
                 "(m = 1.67 × 10⁻²⁷ kg, e = 1.6 × 10⁻¹⁹ C.)", rad, "cm", [rad * 10, rad / 10, rad * 2],
                 f"r = mv/(eB) = (1.67 × 10⁻²⁷ × {a} × 10⁶)/(1.6 × 10⁻¹⁹ × {nf(b)}) {eqs(rad)} {nf(rad / 100)} m = {nf(rad)} cm.")
    if k == 3:
        B, I, L, th = r.pick([0.1, 0.2, 0.25, 0.4, 0.5, 1, 1.5, 2]), r.int(1, 20), r.pick([10, 20, 25, 40, 50, 100]), r.pick([90, 90, 30])
        Fv = B * I * L / 100 * (1 if th == 90 else 0.5)
        how = "at right angles to" if th == 90 else "at an angle of 30° to"
        long = f"{L} cm" if L < 100 else f"{nf(L / 100)} m"
        return Q(f"A straight wire {long} long carrying a current of {I} A is placed {how} a uniform magnetic field of {nf(B)} T. Find the force on the wire.", Fv, "N",
                 [Fv * 100, Fv * 2 if th == 30 else Fv / 2, Fv / 10], f"F = BIl sin θ = {nf(B)} × {I} × {nf(L / 100)} × {'1' if th == 90 else '½'} = {nf(Fv)} N.")
    if k == 4:
        I1, I2, d = r.int(1, 30), r.int(1, 30), r.pick([1, 2, 4, 5, 10, 20, 25, 50])
        f = 2e-7 * I1 * I2 / (d / 100)
        return Q(f"Two long parallel wires {d} cm apart carry currents of {I1} A and {I2} A. Find the force per metre length on each wire. (μ₀/4π = 10⁻⁷ T m/A.)",
                 f, "N/m", [f / 2, f * 100, f * 10], f"F/l = μ₀I₁I₂/(2πd) = (2 × 10⁻⁷ × {I1} × {I2})/{nf(d / 100)} = {nf(f)} N/m.")
    N, I, A, B = r.pick([10, 20, 50, 100, 200, 500]), r.pick([0.1, 0.2, 0.5, 1, 2, 5]), r.pick([4, 5, 10, 20, 25, 50, 100]), r.pick([0.1, 0.2, 0.25, 0.5, 1])
    t = N * I * A * 1e-4 * B
    return Q(f"A rectangular coil of {N} turns and area {A} cm² carries a current of {nf(I)} A. It is placed with its plane parallel to a uniform magnetic field "
             f"of {nf(B)} T. Find the torque acting on the coil.", t, "N m", [t * 100, t / N, t / 2], f"τ = NIAB = {N} × {nf(I)} × {A} × 10⁻⁴ × {nf(B)} = {nf(t)} N m.")


@family(P, C, "Moving Charges and Magnetism", "Magnetic field of currents and the galvanometer", "medium", n=1100)
def p12_mag_field(r):
    k = r.int(1, 5)
    if k == 1:
        I, d = r.int(1, 50), r.pick([1, 2, 4, 5, 10, 20, 25, 50])
        B = 2e-7 * I / (d / 100)
        return Q(f"A long straight wire carries a current of {I} A. Find the magnetic field at a point {d} cm from the wire. (μ₀ = 4π × 10⁻⁷ T m/A.)", B, "T",
                 [B / 2, B * 100, B * 10], f"B = μ₀I/(2πr) = (2 × 10⁻⁷ × {I})/{nf(d / 100)} = {nf(B)} T.")
    if k == 2:
        N, I, R = r.pick([1, 10, 20, 50, 100, 200, 500]), r.pick([0.5, 1, 2, 4, 5, 10]), r.pick([2, 4, 5, 10, 20, 25, 50])
        x = 2 * N * I / (R / 100)
        coil = "A circular loop of wire of" if N == 1 else f"A circular coil of {N} turns and"
        return Q(f"{coil} radius {R} cm carries a current of {nf(I)} A. Find the magnetic field at its centre. "
                 "(μ₀ = 4π × 10⁻⁷ T m/A.)", f"{pi_sci(x, -7)} T", "", [f"{pi_sci(x * 2, -7)} T", f"{pi_sci(x / 2, -7)} T", f"{pi_sci(x, -5)} T"],
                 f"B = μ₀NI/(2R) = (4π × 10⁻⁷ × {N} × {nf(I)})/(2 × {nf(R / 100)}) = {pi_sci(x, -7)} T.")
    if k == 3:
        N, L, I = r.pick([100, 200, 400, 500, 1000, 2000]), r.pick([10, 20, 25, 40, 50, 100]), r.pick([0.5, 1, 2, 2.5, 4, 5])
        n = N / (L / 100)
        return Q(f"A solenoid {L} cm long has {N} turns and carries a current of {nf(I)} A. Find the magnetic field inside it, near its centre. "
                 "(μ₀ = 4π × 10⁻⁷ T m/A.)", f"{pi_sci(4 * n * I, -7)} T", "", [f"{pi_sci(2 * n * I, -7)} T", f"{pi_sci(4 * N * I, -7)} T", f"{pi_sci(8 * n * I, -7)} T", f"{pi_sci(4 * n * I, -5)} T"],
                 f"Turns per metre n = {N}/{nf(L / 100)} = {nf(n)}. B = μ₀nI = 4π × 10⁻⁷ × {nf(n)} × {nf(I)} = {pi_sci(4 * n * I, -7)} T.")
    if k == 4:
        n, s = r.pick([5, 10, 20, 50, 100]), r.pick([0.1, 0.2, 0.5, 1, 2])
        G, Ig = (n - 1) * s, r.pick([1, 2, 5, 10, 20])
        return Q(f"A galvanometer of resistance {nf(G)} Ω gives full-scale deflection for a current of {Ig} mA. What shunt resistance is needed to convert it into an "
                 f"ammeter of range 0–{nf(Ig * n / 1000)} A?", s, "Ω", [G / n, s * 10, s / 2 if s > 0.1 else 0.5],
                 f"S = IgG/(I − Ig) = ({nf(Ig / 1000)} × {nf(G)})/({nf(Ig * n / 1000)} − {nf(Ig / 1000)}) = {nf(s)} Ω.")
    G, Ig, V = r.pick([10, 20, 25, 40, 50, 100]), r.pick([1, 2, 5, 10]), r.pick([1, 2, 5, 10, 20, 50])
    R = V * 1000 / Ig - G
    need(R > 0)
    return Q(f"A galvanometer of resistance {G} Ω gives full-scale deflection for a current of {Ig} mA. What resistance must be connected in series with it to convert it "
             f"into a voltmeter of range 0–{V} V?", R, "Ω", [R + G, V * 1000 / Ig + G, R / 10],
             f"R = V/Ig − G = {V}/{nf(Ig / 1000)} − {G} = {nf(R)} Ω.")


@family(P, C, "Magnetism and Matter", "Bar magnet in a magnetic field", "medium", n=600)
def p12_magnetism(r):
    k = r.int(1, 4)
    M, B = r.pick([0.2, 0.4, 0.5, 1, 1.5, 2, 2.5, 4, 5, 8]), r.pick([0.02, 0.05, 0.1, 0.2, 0.25, 0.4, 0.5, 0.8])
    if k == 1:
        th = r.pick([30, 90])
        t = M * B * (0.5 if th == 30 else 1)
        return Q(f"A bar magnet of magnetic moment {nf(M)} A m² is placed with its axis at {th}° to a uniform magnetic field of {nf(B)} T. Find the torque acting on it.",
                 t, "N m", [M * B * (1 if th == 30 else 0.5), t * 10, M / B], f"τ = MB sin θ = {nf(M)} × {nf(B)} × {'½' if th == 30 else '1'} = {nf(t)} N m.")
    if k == 2:
        th, c, word = r.pick([(60, 0.5, "1 − cos 60° = ½"), (90, 1, "1 − cos 90° = 1"), (180, 2, "1 − cos 180° = 2")])
        W = M * B * c
        return Q(f"A bar magnet of magnetic moment {nf(M)} A m² lies along a uniform magnetic field of {nf(B)} T. How much work is needed to turn it through {th}°?",
                 W, "J", [M * B * (2 if c != 2 else 1), M * B / 2 if c != 0.5 else M * B, W * 10], f"W = MB(1 − cos θ), and {word}. So W = {nf(M)} × {nf(B)} × {nf(c)} = {nf(W)} J.")
    if k == 3:
        N, I, A = r.pick([10, 20, 50, 100, 200, 500]), r.pick([0.1, 0.2, 0.5, 1, 2, 5]), r.pick([2, 4, 5, 10, 20, 25, 50])
        return Q(f"A circular coil of {N} turns, each of area {A} cm², carries a current of {nf(I)} A. Find its magnetic moment.", N * I * A * 1e-4, "A m²",
                 [N * I * A, I * A * 1e-4, N * I * A * 1e-2], f"M = NIA = {N} × {nf(I)} × {A} × 10⁻⁴ = {nf(N * I * A * 1e-4)} A m².")
    chi = r.pick([199, 499, 999, 1999, 4999, 99, 299, 799, 5499, 3999, 149, 249])
    if r.chance():
        return Q(f"The magnetic susceptibility of a specimen of soft iron is {chi}. Find its relative permeability.", chi + 1, "", [chi - 1, chi, chi * 2],
                 f"μr = 1 + χ = 1 + {chi} = {chi + 1}.")
    return Q(f"The relative permeability of a magnetic material is {chi + 1}. Find its magnetic susceptibility.", chi, "", [chi + 2, chi + 1, chi // 2],
             f"χ = μr − 1 = {chi + 1} − 1 = {chi}.")


@family(P, C, "Electromagnetic Induction", "Induced emf and inductance", "medium", n=1400)
def p12_induction(r):
    k = r.int(1, 6)
    if k == 1:
        N, d, t = r.pick([20, 50, 100, 200, 500, 1000]), r.pick([1, 2, 4, 5, 8, 10, 20]), r.pick([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
        e = N * d * 1e-3 / t
        return Q(f"The magnetic flux linked with each turn of a coil of {N} turns changes by {d} mWb in {nf(t)} s. Find the emf induced in the coil.", e, "V",
                 [e / N, e * t, e / 10], f"e = NΔΦ/Δt = ({N} × {d} × 10⁻³)/{nf(t)} = {nf(e)} V.")
    if k == 2:
        B, l, v = r.pick([0.1, 0.2, 0.25, 0.4, 0.5, 1, 2]), r.pick([10, 20, 25, 40, 50, 100, 200]), r.int(1, 30)
        e = B * l / 100 * v
        l = l if l < 100 else F(l, 100)
        return Q(f"A straight conductor {l} {'cm' if l >= 10 else 'm'} long moves at {v} m/s at right angles to its length and to a uniform magnetic field of {nf(B)} T. Find the emf induced "
                 "between its ends.", e, "V", [e * 100, e / v, e / 2], f"e = Blv = {nf(B)} × {nf(l / 100 if l >= 10 else l)} × {v} = {nf(e)} V.")
    if k == 3:
        L, dI, t = r.pick([10, 20, 40, 50, 100, 200, 500]), r.pick([0.5, 1, 2, 4, 5, 10]), r.pick([0.01, 0.02, 0.05, 0.1, 0.2])
        e = L * 1e-3 * dI / t
        return Q(f"The current in a coil of self-inductance {L} mH changes by {nf(dI)} A in {nf(t)} s. Find the emf induced in the coil.", e, "V",
                 [e * 1000, e * t, e / 10], f"e = L ΔI/Δt = ({L} × 10⁻³ × {nf(dI)})/{nf(t)} = {nf(e)} V.")
    if k == 4:
        L, I = r.pick([10, 20, 50, 100, 200, 500, 1000, 2000]), r.pick([0.5, 1, 2, 3, 4, 5, 10])
        U = 0.5 * L * 1e-3 * I * I
        return Q(f"Find the energy stored in a coil of self-inductance {L} mH when it carries a current of {nf(I)} A.", U, "J", [U * 2, L * 1e-3 * I, U * 1000],
                 f"U = ½LI² = ½ × {L} × 10⁻³ × ({nf(I)})² = {nf(U)} J.")
    if k == 5:
        Mi, dI, t = r.pick([0.1, 0.2, 0.5, 1, 1.5, 2, 5]), r.pick([1, 2, 4, 5, 10]), r.pick([0.01, 0.02, 0.05, 0.1, 0.5])
        e = Mi * dI / t
        return Q(f"The mutual inductance of two coils is {nf(Mi)} H. Find the emf induced in one coil when the current in the other changes by {dI} A in {nf(t)} s.", e, "V",
                 [e / 10, Mi * dI * t, e / 2], f"e = M ΔI/Δt = ({nf(Mi)} × {dI})/{nf(t)} = {nf(e)} V.")
    N, A, B = r.pick([1, 10, 20, 50, 100, 200]), r.pick([10, 20, 50, 100, 200, 500]), r.pick([0.1, 0.2, 0.5, 1, 2])
    phi = N * B * A * 1e-4
    return Q(("A single loop of wire" if N == 1 else f"A coil of {N} turns, each") + f" of area {A} cm², is placed with its plane at right angles to a uniform magnetic field of {nf(B)} T. "
             "Find the total magnetic flux linked with the coil.", phi, "Wb", [phi * 100, phi / 2, B * A * 1e-2],
             f"Φ = NBA = {N} × {nf(B)} × {A} × 10⁻⁴ = {nf(phi)} Wb.")


@family(P, C, "Alternating Current", "AC circuits and transformers", "medium", n=1300)
def p12_ac(r):
    k = r.int(1, 6)
    if k == 1:
        V0, w = r.pick([10, 20, 50, 100, 141, 200, 220, 282, 311, 400]), r.pick([50, 100, 120, 200, 314, 400, 1000])
        base = f"An alternating voltage is given by V = {V0} sin({w}πt), where V is in volts and t in seconds. "
        if r.chance():
            return Q(base + "Find its frequency.", F(w, 2), "Hz", [w, 2 * w, F(w, 4)], f"ω = {w}π rad/s, so f = ω/2π = {nf(F(w, 2))} Hz.")
        need(V0 % 2 == 0)
        return Q(base + "Find its rms value.", f"{V0 // 2}√2 V", "", [f"{V0} V", f"{V0}√2 V", f"{V0 // 2} V"], f"rms value = V₀/√2 = {V0}/√2 = {V0 // 2}√2 V.")
    if k == 2:
        w, L = r.pick([100, 200, 250, 400, 500, 1000, 2000]), r.pick([10, 20, 25, 40, 50, 100, 200, 500])
        return Q(f"Find the reactance of a {L} mH inductor in an ac circuit of angular frequency {w} rad/s.", w * L / 1000, "Ω", [w * L, 1000 / (w * L) * 1000, w * L / 100],
                 f"XL = ωL = {w} × {L} × 10⁻³ = {nf(w * L / 1000)} Ω.")
    if k == 3:
        w, Cc = r.pick([100, 200, 250, 400, 500, 1000, 2000, 5000]), r.pick([1, 2, 4, 5, 10, 20, 25, 50, 100])
        X = F(10 ** 6, w * Cc)
        return Q(f"Find the reactance of a {Cc} μF capacitor in an ac circuit of angular frequency {w} rad/s.", X, "Ω", [F(w * Cc, 1000), X * 10, X / 10],
                 f"XC = 1/(ωC) = 1/({w} × {Cc} × 10⁻⁶) = {nf(X)} Ω.")
    if k == 4:
        L, Cc, w0 = r.pick([(1, 1, 1000), (0.1, 10, 1000), (0.4, 2.5, 1000), (2, 0.5, 1000), (0.25, 4, 1000), (1, 100, 100), (0.01, 1, 10000), (0.04, 1, 5000),
                            (4, 1, 500), (0.5, 2, 1000), (0.2, 5, 1000), (0.1, 0.1, 10000), (1, 4, 500), (0.25, 1, 2000), (2.5, 0.4, 1000), (0.01, 4, 5000),
                            (0.05, 20, 1000), (0.5, 50, 200), (0.2, 20, 500), (0.1, 40, 500), (1, 25, 200), (4, 25, 100)])
        return Q(f"A series LCR circuit has L = {nf(L)} H and C = {nf(Cc)} μF. Find the angular frequency at which the circuit is in resonance.", w0, "rad/s",
                 [w0 * 10, w0 / 10, w0 * 2], f"ω₀ = 1/√(LC) = 1/√({nf(L)} × {nf(Cc)} × 10⁻⁶) = {w0} rad/s.")
    if k == 5:
        Np, Ns, Vp = r.pick([100, 200, 400, 500, 1000, 2000]), r.pick([20, 50, 100, 200, 500, 1000, 4000]), r.pick([110, 120, 200, 220, 240, 2200])
        Vs = F(Vp * Ns, Np)
        need(Np != Ns)
        return Q(f"A transformer has {Np} turns in the primary and {Ns} turns in the secondary. If the primary is connected to a {Vp} V ac supply, "
                 "find the voltage across the secondary.", Vs, "V", [F(Vp * Np, Ns), Vp, Vs * 2], f"Vs/Vp = Ns/Np, so Vs = {Vp} × {Ns}/{Np} = {nf(Vs)} V.")
    a, b, c = triple(r, 12, 300)
    return Q(f"A resistor of {a} Ω and a coil of inductive reactance {b} Ω are connected in series to an ac source. Find the impedance of the circuit.", c, "Ω",
             [a + b, abs(a - b), c * 2], f"Z = √(R² + XL²) = √({a}² + {b}²) = {c} Ω.")


@family(P, C, "Alternating Current", "Series LCR circuit", "hard", n=700)
def p12_lcr(r):
    R, X, Z = triple(r, 10, 260)
    XC = r.int(1, 12) * 5
    XL, V = XC + X, Z * r.pick([1, 2, 4, 5, 10])
    need(V <= 500)
    I = V // Z
    base = (f"A resistor of {R} Ω, a coil of inductive reactance {XL} Ω and a capacitor of capacitive reactance {XC} Ω are connected in series to a {V} V ac supply. ")
    zline = f"Z = √[R² + (XL − XC)²] = √({R}² + {X}²) = {Z} Ω."
    k = r.int(1, 4)
    if k == 1:
        return Q(base + "Find the current in the circuit.", I, "A", [F(V, R + XL + XC), F(V, R), I * 2], f"{zline} I = V/Z = {V}/{Z} = {I} A.")
    if k == 2:
        return Q(base + "Find the power factor of the circuit.", F(R, Z), "", [F(X, Z), F(R, XL), F(Z, R * 2)], f"{zline} Power factor = R/Z = {R}/{Z} = {nf(F(R, Z))}.")
    if k == 3:
        return Q(base + "Find the average power consumed by the circuit.", I * I * R, "W", [V * I, I * I * Z, I * R],
                 f"{zline} I = {V}/{Z} = {I} A. Only the resistor consumes power: P = I²R = {I}² × {R} = {I * I * R} W.")
    return Q(base + "Find the potential difference across the coil.", I * XL, "V", [I * X, I * R, V],
             f"{zline} I = {V}/{Z} = {I} A. Potential difference across the coil = IXL = {I} × {XL} = {I * XL} V.")


@family(P, C, "Electromagnetic Waves", "Speed, frequency and wavelength", "easy", n=420)
def p12_emwaves(r):
    k = r.int(1, 3)
    if k == 1:
        f = r.pick([0.6, 0.75, 1, 1.2, 1.5, 3, 5, 6, 7.5, 10, 12, 15, 20, 25, 30, 50, 60, 75, 80, 96, 100, 120, 125, 150, 200, 250, 300, 600])
        lam = F(300 * 100, int(f * 100))
        what = r.pick(["A radio station", "A radio transmitter", "A broadcasting station"])
        return Q(f"{what} broadcasts at a frequency of {nf(f)} MHz. Find the wavelength of the waves it sends out. (c = 3 × 10⁸ m/s.)", lam, "m", [lam * 10, lam / 10, F(int(f * 100), 30000)],
                 f"λ = c/f = (3 × 10⁸)/({nf(f)} × 10⁶) = {nf(lam)} m.")
    if k == 2:
        lam = r.pick([300, 400, 500, 600, 750, 200, 250, 150, 100, 1000, 1200, 1500, 2000, 3000, 6000, 800, 375, 480, 625])
        f = 3e17 / lam
        return Q(f"Find the frequency of electromagnetic radiation of wavelength {lam} nm in vacuum. (c = 3 × 10⁸ m/s.)", f, "Hz", [f / 1000, f * 10, 3e8 * lam],
                 f"f = c/λ = (3 × 10⁸)/({lam} × 10⁻⁹) = {nf(f)} Hz.")
    E0 = r.pick([3, 6, 9, 12, 15, 18, 24, 30, 45, 60, 75, 90, 120, 150, 300, 450, 600, 900])
    return Q(f"The amplitude of the electric field in an electromagnetic wave in vacuum is {E0} N/C. Find the amplitude of its magnetic field. (c = 3 × 10⁸ m/s.)",
             E0 / 3e8, "T", [E0 * 3e8, E0 / 3e6, E0 / 3e10], f"B₀ = E₀/c = {E0}/(3 × 10⁸) = {nf(E0 / 3e8)} T.")


# ----------------------------------------------------------------------------- optics
@family(P, C, "Ray Optics and Optical Instruments", "Mirror and lens formulae", "medium", n=1300)
def p12_mirror_lens(r):
    k = r.int(1, 6)
    f = r.pick([6, 8, 10, 12, 15, 18, 20, 24, 30, 36, 40])
    if k <= 2:
        m = F(r.pick([F(1, 2), 1, 2, 3, F(1, 3), 4, F(3, 2), F(2, 3), F(1, 4), 5]))
        u, v = f * (m + 1) / m, f * (m + 1)
        need(u.denominator == 1 and v.denominator == 1)
        if k == 1:
            return Q(f"An object is placed {nf(u)} cm in front of a concave mirror of focal length {f} cm. How far from the mirror is the image formed?", v, "cm",
                     [F(u * f, u + f), u + f, v * 2], f"1/v + 1/u = 1/f with u = −{nf(u)} cm and f = −{f} cm gives 1/v = −1/{f} + 1/{nf(u)}, so v = −{nf(v)} cm. "
                     f"The image is real and is {nf(v)} cm in front of the mirror.")
        return Q(f"An object is placed {nf(u)} cm from a convex lens of focal length {f} cm. How far from the lens is the image formed?", v, "cm",
                 [F(u * f, u + f), u + f, v * 2], f"1/v − 1/u = 1/f with u = −{nf(u)} cm gives 1/v = 1/{f} − 1/{nf(u)}, so v = {nf(v)} cm. "
                 f"The image is real and is {nf(v)} cm from the lens on the other side.")
    if k == 3:
        m, h = F(r.pick([2, 3, 4, 5, F(3, 2), F(5, 2)])), r.pick([1, 2, 3, 4, 5])
        u = f * (m - 1) / m
        need(u.denominator == 1)
        return Q(f"An object {h} cm tall is placed {nf(u)} cm from a convex lens of focal length {f} cm. Find the height of the image.", h * m, "cm",
                 [h * (m - 1), h * (m + 1), F(h) / m], f"1/v = 1/{f} − 1/{nf(u)} gives v = −{nf(f * (m - 1))} cm (a virtual image). Magnification = v/u = {nf(m)}, "
                 f"so the image is {h} × {nf(m)} = {nf(h * m)} cm tall.")
    if k == 4:
        m = r.pick([F(1, 2), F(1, 3), F(1, 4), F(2, 3), F(3, 4), F(1, 5), F(2, 5)])
        u, v = f * (1 / m - 1), f * (1 - m)
        need(u.denominator == 1 and v.denominator == 1)
        what = r.pick(["convex mirror", "concave lens"])
        where = "behind the mirror" if what == "convex mirror" else "from the lens, on the same side as the object"
        return Q(f"An object is placed {nf(u)} cm in front of a {what} of focal length {f} cm. At what distance {'behind the mirror' if what == 'convex mirror' else 'from the lens'} "
                 "is the image formed?", v, "cm", [F(u * f, abs(u - f)) if u != f else u * 2, u + f, v * 2],
                 f"Using the {'mirror' if what == 'convex mirror' else 'lens'} formula with u = −{nf(u)} cm and f = {'+' if what == 'convex mirror' else '−'}{f} cm, "
                 f"the image distance comes out as {nf(v)} cm. The image is virtual, {nf(v)} cm {where}.")
    if k == 5:
        f2, kind = r.pick([10, 20, 25, 40, 50, 80, 100, 125, 200]), r.pick(["convex", "concave"])
        Pw = F(100, f2) * (1 if kind == "convex" else -1)
        return Q(f"Find the power of a {kind} lens of focal length {f2} cm.", Pw, "D", [-Pw, Pw * 100, F(f2, 100) * (1 if kind == "convex" else -1)],
                 f"P = 1/f (in metres) = {'' if kind == 'convex' else '−'}1/{nf(f2 / 100)} = {nf(Pw)} D.")
    P1, P2 = r.pick([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]), r.pick([-1, -1.5, -2, -2.5, -4, 1, 2, 2.5, 5])
    Pt = P1 + P2
    need(Pt > 0)
    if r.chance():
        return Q(f"Two thin lenses of powers +{nf(P1)} D and {'+' if P2 > 0 else ''}{nf(P2)} D are placed in contact. Find the power of the combination.", Pt, "D",
                 [P1 - P2, P1 * abs(P2), Pt * 2], f"P = P₁ + P₂ = {nf(P1)} + ({nf(P2)}) = {nf(Pt)} D.")
    fc = F(1000, int(Pt * 10))
    need(fc.denominator in (1, 2, 4, 5))
    return Q(f"Two thin lenses of powers +{nf(P1)} D and {'+' if P2 > 0 else ''}{nf(P2)} D are placed in contact. Find the focal length of the combination.", fc, "cm",
             [F(1000, int(P1 * 10)), fc * 2, fc / 2], f"P = P₁ + P₂ = {nf(Pt)} D, so f = 100/P = 100/{nf(Pt)} = {nf(fc)} cm.")


@family(P, C, "Ray Optics and Optical Instruments", "Refraction and total internal reflection", "medium", n=800)
def p12_refraction(r):
    k = r.int(1, 5)
    med, n = r.pick([("glass", F(3, 2)), ("water", F(4, 3)), ("diamond", F(12, 5)), ("a liquid", F(5, 4)), ("a transparent plastic", F(8, 5)), ("a liquid", F(6, 5)),
                     ("a crystal", F(2)), ("glass", F(5, 3)), ("a liquid", F(3, 2))])
    if k == 1:
        v = 3e8 / float(n)
        return Q(f"The refractive index of {med} is {nf(n) if n.denominator in (1, 2, 4, 5) else fr(n)}. Find the speed of light in it. (c = 3 × 10⁸ m/s.)", v, "m/s",
                 [3e8 * float(n), 3e8, v / 2], f"v = c/n = (3 × 10⁸)/{nf(n) if n.denominator in (1, 2, 4, 5) else '(' + fr(n) + ')'} = {nf(v)} m/s.")
    if k == 2:
        d = r.int(1, 30) * n.numerator
        # a container, the liquids it may sensibly hold, and how deep it may be (cm)
        what, liquids, lo, hi = r.pick([("A coin lies at the bottom of a tank", ["water", "a liquid", "oil"], 30, 240),
                                        ("A small stone lies at the bottom of a pond", ["water"], 80, 400),
                                        ("A mark is made on the bottom of a beaker", ["water", "a liquid", "glycerine", "oil"], 6, 30),
                                        ("A coin lies at the bottom of a bucket", ["water"], 16, 48),
                                        ("A coin lies at the bottom of a trough", ["water", "a liquid", "glycerine"], 12, 60)])
        liq = r.pick(liquids)
        n2 = F(4, 3) if liq == "water" else F(3, 2) if liq == "glycerine" else F(8, 5) if liq == "oil" else r.pick([F(3, 2), F(5, 4), F(8, 5)])
        d = r.int(1, 60) * n2.numerator
        need(lo <= d <= hi)
        the = "the liquid" if liq == "a liquid" else liq
        return Q(f"{what} filled with {liq} to a depth of {d} cm. How deep does it appear to be when seen from directly above? "
                 f"(Refractive index of {the} = {nf(n2) if n2.denominator in (1, 2, 4, 5) else fr(n2)}.)", d / n2, "cm", [d * n2, d, d / n2 / 2],
                 f"Apparent depth = real depth/n = {d}/{nf(n2) if n2.denominator in (1, 2, 4, 5) else '(' + fr(n2) + ')'} = {nf(d / n2)} cm.")
    if k == 3:
        txt, C_ = r.pick([("2", 30), ("√2", 45), ("2/√3", 60)])
        m2 = r.pick(["a transparent medium", "a certain glass", "a liquid", "a crystal"])
        return Q(f"The refractive index of {m2} is {txt}. Find the critical angle for a ray of light going from this medium into air.", C_, "°",
                 [x for x in (30, 45, 60, 90, 15) if x != C_], f"sin C = 1/n = 1/{'(' + txt + ')' if '/' in txt else txt}, so C = {C_}°.", only={"mcq_single", "subjective"})
    if k == 4:
        A, n3 = r.pick([4, 5, 6, 8, 10]), r.pick([1.5, 1.52, 1.6, 1.62, 1.65, 1.7, 1.48, 1.55, 1.45, 1.75])
        d = (n3 - 1) * A
        return Q(f"A thin prism of refracting angle {A}° is made of glass of refractive index {nf(n3)}. Find the deviation it produces in a ray of light.", d, "°",
                 [n3 * A, (n3 + 1) * A, A / n3], f"For a thin prism δ = (n − 1)A = ({nf(n3)} − 1) × {A}° = {nf(d)}°.")
    lam = r.pick([400, 450, 480, 500, 540, 560, 600, 640, 660, 700, 720]) 
    need((lam * n.denominator) % n.numerator == 0)
    return Q(f"Light of wavelength {lam} nm in air enters {med} of refractive index {nf(n) if n.denominator in (1, 2, 4, 5) else fr(n)}. Find its wavelength in {med.replace('a ', 'the ', 1) if med.startswith('a ') else med}.",
             lam / n, "nm", [lam * n, lam, lam / n / 2], f"The frequency does not change, so λ′ = λ/n = {lam}/{nf(n) if n.denominator in (1, 2, 4, 5) else '(' + fr(n) + ')'} = {nf(lam / n)} nm.")


@family(P, C, "Ray Optics and Optical Instruments", "Optical instruments", "medium", n=600)
def p12_instruments(r):
    k = r.int(1, 4)
    if k == 1:
        f = r.pick([2, 2.5, 4, 5, 6.25, 10, 12.5, 20, 25])
        M = 1 + 25 / f
        return Q(f"A convex lens of focal length {nf(f)} cm is used as a simple microscope. Find its magnifying power when the image is formed at the least "
                 "distance of distinct vision (D = 25 cm).", M, "", [25 / f, M + 1, M * 2], f"M = 1 + D/f = 1 + 25/{nf(f)} = {nf(M)}.")
    if k == 2:
        fo, fe = r.pick([50, 60, 80, 100, 120, 150, 200, 240]), r.pick([2, 2.5, 4, 5, 6, 8, 10])
        M = F(fo * 10, int(fe * 10))
        need(M.denominator == 1)
        if r.chance():
            return Q(f"An astronomical telescope has an objective of focal length {fo} cm and an eyepiece of focal length {nf(fe)} cm. Find its magnifying power "
                     "in normal adjustment.", M, "", [fo + fe, M * 2, fo * fe], f"M = f(objective)/f(eyepiece) = {fo}/{nf(fe)} = {nf(M)}.")
        return Q(f"An astronomical telescope has an objective of focal length {fo} cm and an eyepiece of focal length {nf(fe)} cm. Find the distance between the two "
                 "lenses in normal adjustment.", fo + fe, "cm", [fo - fe, M, fo * fe / 10], f"In normal adjustment the length of the telescope = f(objective) + f(eyepiece) = {fo} + {nf(fe)} = {nf(fo + fe)} cm.")
    if k == 3:
        mo, me = r.int(5, 40, 5), r.pick([5, 6, 8, 10, 12, 15, 20])
        return Q(f"In a compound microscope the objective produces a magnification of {mo} and the eyepiece a magnification of {me}. Find the total magnifying power.",
                 mo * me, "", [mo + me, mo * me / 2, abs(mo - me) + 10], f"M = m(objective) × m(eyepiece) = {mo} × {me} = {mo * me}.")
    fo, fe, L = r.pick([1, 1.25, 2, 2.5, 4]), r.pick([2.5, 5, 6.25, 10]), r.pick([10, 15, 16, 20, 25])
    M = (L / fo) * (25 / fe)
    return Q(f"A compound microscope has an objective of focal length {nf(fo)} cm, an eyepiece of focal length {nf(fe)} cm and a tube length of {L} cm. "
             "Find its magnifying power for the final image at infinity (D = 25 cm).", M, "", [L / fo + 25 / fe, M * 2, L * 25 / (fo + fe)],
             f"M = (L/f(objective)) × (D/f(eyepiece)) = ({L}/{nf(fo)}) × (25/{nf(fe)}) = {nf(M)}.")


@family(P, C, "Wave Optics", "Interference and polarisation", "medium", n=1100)
def p12_wave_optics(r):
    k = r.int(1, 5)
    lam, D, d = r.pick([400, 450, 480, 500, 540, 550, 560, 589, 600, 640, 650, 660, 700]), r.pick([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5]), r.pick([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 1, 1.2, 2])
    beta = F(lam) * F(int(D * 10), 10) / F(int(d * 100), 100) / 1000
    base = f"In Young's double-slit experiment the slits are {nf(d)} mm apart and the screen is {nf(D)} m away. Light of wavelength {lam} nm is used. "
    if k == 1:
        need(beta.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 125, 200, 250, 500, 1000))
        return Q(base + "Find the fringe width.", beta, "mm", [beta * 2, beta / 2, beta * 10],
                 f"β = λD/d = ({lam} × 10⁻⁹ × {nf(D)})/({nf(d)} × 10⁻³) = {nf(beta / 1000)} m = {nf(beta)} mm.")
    if k == 2:
        n = r.int(2, 6)
        need(beta.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 125, 200, 250, 500, 1000))
        return Q(base + f"Find the distance of the {ordinal(n)} bright fringe from the central bright fringe.", n * beta, "mm", [(n + F(1, 2)) * beta, beta, (n - 1) * beta],
                 f"Fringe width β = λD/d = {nf(beta)} mm. The {ordinal(n)} bright fringe is at nβ = {n} × {nf(beta)} = {nf(n * beta)} mm.")
    if k == 3:
        a, b = r.pick([(4, 1), (9, 1), (9, 4), (16, 1), (16, 9), (25, 1), (25, 4), (25, 9), (25, 16), (36, 1), (49, 1), (49, 9), (36, 25), (4, 1), (64, 1), (81, 1), (16, 1)])
        ra, rb = math.isqrt(a), math.isqrt(b)
        ratio = F((ra + rb) ** 2, (ra - rb) ** 2)
        ans = f"{ratio.numerator} : {ratio.denominator}"
        return Q(f"Two coherent sources whose intensities are in the ratio {a} : {b} produce interference fringes. Find the ratio of the maximum intensity to the "
                 "minimum intensity in the fringe pattern.", ans, "", [f"{a} : {b}", f"{ra + rb} : {ra - rb}", f"{a + b} : {a - b}", f"{ra} : {rb}"],
                 f"The amplitudes are in the ratio {ra} : {rb}. Maximum : minimum intensity = ({ra} + {rb})² : ({ra} − {rb})² = {ans}.")
    if k == 4:
        I0, (th, c, cs) = r.int(1, 40) * 4, r.pick([(60, F(1, 4), "¼"), (45, F(1, 2), "½"), (30, F(3, 4), "¾")])
        if r.chance():
            return Q(f"Plane-polarised light of intensity {I0} W/m² falls on a polaroid whose pass axis makes an angle of {th}° with the direction of polarisation. "
                     "Find the intensity of the light that passes through.", I0 * c, "W/m²", [I0 * (1 - c), F(I0, 2) if c != F(1, 2) else F(I0, 4), I0],
                     f"By Malus's law I = I₀ cos²θ = {I0} × {cs} = {nf(I0 * c)} W/m².")
        return Q(f"Unpolarised light of intensity {I0} W/m² passes through two polaroids whose pass axes are inclined at {th}° to each other. Find the intensity "
                 "of the light that emerges from the second polaroid.", I0 * c / 2, "W/m²", [I0 * c, F(I0, 2), I0 * (1 - c) / 2],
                 f"The first polaroid passes half the intensity, {nf(F(I0, 2))} W/m². The second passes cos²{th}° = {cs} of that: {nf(I0 * c / 2)} W/m².")
    lam2, a = r.pick([400, 450, 500, 540, 600, 640, 700]), r.pick([0.1, 0.2, 0.25, 0.4, 0.5])
    D2 = r.pick([1, 1.5, 2, 2.5])
    w = 2 * lam2 * D2 / a / 1000                                          # width of the central maximum, mm
    return Q(f"Light of wavelength {lam2} nm falls on a single slit of width {nf(a)} mm and the diffraction pattern is seen on a screen {nf(D2)} m away. "
             "Find the width of the central maximum.", w, "mm", [w / 2, w * 2, w * 10],
             f"Width of the central maximum = 2λD/a = (2 × {lam2} × 10⁻⁹ × {nf(D2)})/({nf(a)} × 10⁻³) = {nf(w / 1000)} m = {nf(w)} mm.")


# ----------------------------------------------------------------------------- modern physics
@family(P, C, "Dual Nature of Radiation and Matter", "Photoelectric effect and matter waves", "medium", n=1000)
def p12_photo(r):
    k = r.int(1, 5)
    HC = "(Take hc = 1240 eV nm.)"
    if k == 1:
        lam = r.pick([155, 200, 248, 250, 310, 400, 496, 500, 620, 775, 800, 1240, 124, 620, 1000, 2480])
        E = F(1240, lam)
        return Q(f"Find the energy, in electron-volts, of a photon of wavelength {lam} nm. {HC}", E, "eV", [E * 2, E / 2, F(lam, 1240)], f"E = hc/λ = 1240/{lam} = {nf(E)} eV.")
    if k in (2, 3):
        lam, phi = r.pick([155, 200, 248, 310, 400, 496, 620]), r.pick([1.5, 1.9, 2, 2.1, 2.2, 2.3, 2.5, 3, 3.5, 4, 4.2, 4.5, 4.7, 5])
        E = F(1240, lam)
        K = E - F(int(phi * 10), 10)
        need(K > 0)
        metal = r.pick(["a metal", "caesium", "sodium", "potassium", "zinc", "a photosensitive surface"])
        base = f"Light of wavelength {lam} nm falls on {metal} of work function {nf(phi)} eV. "
        if k == 2:
            return Q(base + f"Find the maximum kinetic energy of the photoelectrons emitted. {HC}", K, "eV", [E, K + 2 * F(int(phi * 10), 10), K / 2],
                     f"Energy of each photon = 1240/{lam} = {nf(E)} eV. Maximum kinetic energy = hf − φ = {nf(E)} − {nf(phi)} = {nf(K)} eV.")
        return Q(base + f"Find the stopping potential. {HC}", K, "V", [E, K * 2, K / 2],
                 f"Energy of each photon = 1240/{lam} = {nf(E)} eV, so the maximum kinetic energy = {nf(E)} − {nf(phi)} = {nf(K)} eV. The stopping potential is therefore {nf(K)} V.")
    if k == 4:
        phi = r.pick([1.24, 1.55, 2, 2.48, 3.1, 4, 4.96, 5, 6.2, 2.5, 3.875, 1.6, 4.133])
        lam0 = sig(1240 / phi, 3)
        return Q(f"The work function of a metal is {nf(phi)} eV. Find its threshold wavelength. {HC}", lam0, "nm", [lam0 * 2, lam0 / 2, sig(1240 * phi / 10, 3)],
                 f"λ₀ = hc/φ = 1240/{nf(phi)} {eqs(lam0)} {nf(lam0)} nm.")
    V = r.pick([25, 50, 100, 150, 200, 400, 600, 900, 1600, 2500, 10000])
    lam = sig(12.27 / math.sqrt(V), 3)
    return Q(f"Find the de Broglie wavelength of an electron that has been accelerated from rest through a potential difference of {V} V. "
             "(For an electron, λ = 12.27/√V Å.)", lam, "Å", [sig(12.27 / V * 10, 3), lam * 2, sig(12.27 * math.sqrt(V) / 100, 3)],
             f"λ = 12.27/√V = 12.27/√{V} {eqs(lam)} {nf(lam)} Å.")


@family(P, C, "Atoms", "Bohr model of the hydrogen atom", "medium", n=420)
def p12_atoms(r):
    k = r.int(1, 5)
    if k == 1:
        n = r.int(2, 6)
        E = sig(-13.6 / n ** 2, 4)
        return Q(f"The energy of an electron in the ground state of hydrogen is −13.6 eV. Find its energy in the orbit with n = {n}.", E, "eV",
                 [sig(-13.6 / n, 4), sig(-13.6 * n, 4), -E], f"E = −13.6/n² = −13.6/{n * n} {eqs(E)} {nf(E)} eV.")
    if k == 2:
        n1, n2 = r.pick([(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (1, 5), (2, 6), (3, 6)])
        E = sig(13.6 * (1 / n1 ** 2 - 1 / n2 ** 2), 4)
        return Q(f"Find the energy of the photon emitted when the electron in a hydrogen atom jumps from the orbit n = {n2} to the orbit n = {n1}. "
                 "(Ground-state energy of hydrogen = −13.6 eV.)", E, "eV", [sig(13.6 / n1 ** 2, 3), sig(13.6 * (1 / n1 - 1 / n2), 3), sig(13.6 / n2 ** 2, 3)],
                 f"E = 13.6(1/{n1}² − 1/{n2}²) {eqs(E)} {nf(E)} eV.")
    if k == 3:
        n = r.int(2, 7)
        rad = sig(0.53 * n * n, 3)
        return Q(f"The radius of the first Bohr orbit of hydrogen is 0.53 Å. Find the radius of the orbit with n = {n}.", rad, "Å", [sig(0.53 * n, 3), sig(0.53 / n, 3), rad * 2],
                 f"r = n² × 0.53 Å = {n * n} × 0.53 {eqs(rad)} {nf(rad)} Å.")
    if k == 4:
        n = r.int(3, 9)
        what = r.pick(["Hydrogen atoms", "The atoms of a sample of hydrogen gas", "A large number of hydrogen atoms"])
        return Q(f"{what} are excited to the level n = {n}. What is the greatest number of different spectral lines that can be emitted as they return to the ground state?",
                 n * (n - 1) // 2, "", [n, n - 1, n * (n - 1)], f"Number of lines = n(n − 1)/2 = ({n} × {n - 1})/2 = {n * (n - 1) // 2}.")
    ion, Z = r.pick([("a singly ionised helium atom (He⁺)", 2), ("a doubly ionised lithium atom (Li²⁺)", 3), ("a Be³⁺ ion", 4)])
    n = r.int(1, 3)
    E = sig(13.6 * Z * Z / (n * n), 3)
    state = "its ground state" if n == 1 else f"the orbit n = {n}"
    return Q(f"The ionisation energy of hydrogen is 13.6 eV. Find the energy needed to remove the electron from {ion} in {state}.", E, "eV",
             [sig(13.6 * Z / n, 3), sig(13.6 / (Z * Z), 3), sig(13.6 * Z * Z, 3) if n > 1 else sig(13.6 * Z, 3) * 3],
             f"For a hydrogen-like ion the energy needed = 13.6 Z²/n² = 13.6 × {Z}²/{n}² {eqs(E)} {nf(E)} eV.")


@family(P, C, "Nuclei", "Nuclear size, radioactive decay and binding energy", "medium", n=1200)
def p12_nuclei(r):
    k = r.int(1, 5)
    if k == 1:
        A = r.pick([8, 27, 64, 125, 216])
        c = round(A ** (1 / 3))
        R0 = r.pick([1.2, 1.25, 1.3])
        return Q(f"Find the radius of a nucleus of mass number {A}. (R₀ = {nf(R0)} fm.)", R0 * c, "fm", [R0 * A, R0 * c * c, R0 * c / 2],
                 f"R = R₀ × (cube root of A) = {nf(R0)} × {c} = {nf(R0 * c)} fm.")
    if k == 2:
        T, n, m0 = r.pick([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30]), r.int(1, 5), r.pick([16, 32, 48, 64, 80, 96, 160, 320, 640])
        unit = r.pick(["days", "hours", "years", "minutes"])
        left = F(m0, 2 ** n)
        if r.chance():
            return Q(f"The half-life of a radioactive substance is {T} {unit}. How much of a {m0} g sample remains undecayed after {T * n} {unit}?", left, "g",
                     [m0 - left, F(m0, 2 * n), F(m0, n + 1)], f"{T * n} {unit} is {n} half-{'life' if n == 1 else 'lives'}, so the amount left = {m0}/2{sup(n)} = {nf(left)} g.")
        return Q(f"The half-life of a radioactive substance is {T} {unit}. How much of a {m0} g sample decays in {T * n} {unit}?", m0 - left, "g",
                 [left, F(m0, 2 * n), m0], f"{T * n} {unit} is {n} half-{'life' if n == 1 else 'lives'}, so the amount left = {m0}/2{sup(n)} = {nf(left)} g. Amount decayed = {m0} − {nf(left)} = {nf(m0 - left)} g.")
    if k == 3:
        A, Z, a, b = r.int(210, 240), r.int(84, 94), r.int(1, 8), r.int(0, 6)
        ask = r.chance()
        how = f"{a} α-particle{'s' if a > 1 else ''}" + (f" and {b} β⁻-particle{'s' if b > 1 else ''}" if b else "")
        if ask:
            return Q(f"A nucleus of mass number {A} and atomic number {Z} emits {how}. Find the mass number of the nucleus that is left.", A - 4 * a, "",
                     [A - 2 * a, A - 4 * a - b, A - 4 * a + b if b else A - a], f"Each α-particle lowers the mass number by 4 and a β⁻-particle does not change it: A′ = {A} − 4 × {a} = {A - 4 * a}.")
        return Q(f"A nucleus of mass number {A} and atomic number {Z} emits {how}. Find the atomic number of the nucleus that is left.", Z - 2 * a + b, "",
                 [Z - 2 * a, Z - 2 * a - b if b else Z - a, Z - 4 * a + b], f"Each α-particle lowers the atomic number by 2 and each β⁻-particle raises it by 1: Z′ = {Z} − 2 × {a} + {b} = {Z - 2 * a + b}.")
    if k == 4:
        dm = r.pick([0.002, 0.004, 0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.12, 0.2, 0.25, 0.3, 0.5, 1])
        E = dm * 931.5
        return Q(f"The mass defect of a nucleus is {nf(dm)} u. Find its binding energy. (1 u = 931.5 MeV.)", E, "MeV", [E * 10, E / 10, E / 2],
                 f"Binding energy = Δm × 931.5 = {nf(dm)} × 931.5 = {nf(E)} MeV.")
    T, n = r.pick([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 50]), r.int(2, 6)
    unit = r.pick(["days", "hours", "years", "minutes"])
    frac = F(1, 2 ** n)
    return Q(f"The activity of a radioactive sample falls to {fr(frac)} of its initial value in {T * n} {unit}. Find the half-life of the sample.", T, unit,
             [T * n, T * 2, F(T * n, 2 ** n) if n > 2 else T * 3], f"{fr(frac)} = (1/2){sup(n)}, so {T * n} {unit} is {n} half-lives. Half-life = {T * n}/{n} = {T} {unit}.")


@family(P, C, "Semiconductor Electronics", "Diodes, logic gates and carriers", "medium", n=800)
def p12_semi(r):
    k = r.int(1, 5)
    if k == 1:
        V, R = r.pick([1.7, 2.7, 3.7, 4.7, 5.7, 6.7, 9.7, 10.7, 12.7, 2.2, 3.2, 5.2]), r.pick([100, 200, 250, 400, 500, 1000, 2000])
        I = (V - 0.7) / R * 1000
        return Q(f"A silicon diode is connected in forward bias in series with a {R} Ω resistor and a {nf(V)} V battery. Taking the forward voltage drop of the diode as "
                 "0.7 V, find the current in the circuit.", I, "mA", [V / R * 1000, I / 2, (V + 0.7) / R * 1000], f"I = (V − 0.7)/R = ({nf(V)} − 0.7)/{R} = {nf(I / 1000)} A = {nf(I)} mA.")
    if k == 2:
        f, full = r.pick([25, 40, 50, 60, 100, 200, 400]), r.chance()
        return Q(f"A {'full-wave' if full else 'half-wave'} rectifier is fed with an alternating voltage of frequency {f} Hz. Find the frequency of the ripple in its output.",
                 2 * f if full else f, "Hz", [f if full else 2 * f, f // 2 if f % 2 == 0 else 4 * f, 4 * f],
                 f"A {'full-wave rectifier gives two pulses in each cycle of the input, so the ripple frequency is 2 × ' + str(f) + ' = ' + str(2 * f) if full else 'half-wave rectifier gives one pulse in each cycle of the input, so the ripple frequency is ' + str(f)} Hz.")
    if k == 3:
        a, b, e = r.pick([1, 1.5, 2, 3, 6]), r.pick([1, 2, 3, 4, 4.5, 5, 6, 8, 9]), r.pick([21, 22, 23])
        ni, ne = a * 1e16, b * 10 ** e
        nh = ni * ni / ne
        nh = sig(nh, 3)
        return Q(f"A pure silicon crystal has an intrinsic carrier concentration of {nf(ni)} per m³. It is doped so that the electron concentration becomes "
                 f"{nf(ne)} per m³. Find the hole concentration in the doped crystal.", nh, "per m³", [sig(ni / ne * 1e20, 3), sig(float(nh) * 10, 3), sig(ne / ni * 1e6, 3)],
                 f"(electron concentration) × (hole concentration) = (intrinsic concentration)², so the hole concentration = ({nf(ni)})²/({nf(ne)}) {eqs(nh)} {nf(nh)} per m³.")
    if k == 4:
        Vin, Vz, Rs = r.pick([9, 10, 12, 15, 18, 20, 24]), r.pick([3, 5, 6, 8, 9, 10, 12]), r.pick([100, 200, 250, 500, 1000])
        need(Vin > Vz)
        I = (Vin - Vz) / Rs * 1000
        return Q(f"A Zener diode of breakdown voltage {Vz} V is used as a voltage regulator with an unregulated supply of {Vin} V and a series resistor of {Rs} Ω. "
                 "Find the current through the series resistor.", I, "mA", [Vin / Rs * 1000, Vz / Rs * 1000, I * 2],
                 f"Voltage across the series resistor = {Vin} − {Vz} = {Vin - Vz} V, so the current = {Vin - Vz}/{Rs} = {nf(I / 1000)} A = {nf(I)} mA.")
    gate, ones3, ones2, rule = r.pick([("AND", 1, 1, "is 1 only when every input is 1"), ("OR", 7, 3, "is 0 only when every input is 0"),
                                       ("NAND", 7, 3, "is 0 only when every input is 1"), ("NOR", 1, 1, "is 1 only when every input is 0")])
    n = r.pick([2, 3])
    ones = ones2 if n == 2 else ones3
    zero = r.chance()
    return Q(f"For how many of the {2 ** n} possible combinations of inputs is the output of a {n}-input {gate} gate equal to {'0' if zero else '1'}?",
             2 ** n - ones if zero else ones, "", [ones if zero else 2 ** n - ones, 2 ** n, n, 2],
             f"The output of {'an' if gate in ('AND', 'OR') else 'a'} {gate} gate {rule}. So out of {2 ** n} combinations the output is 1 for {ones} and 0 for {2 ** n - ones}; "
             f"the required number is {2 ** n - ones if zero else ones}.")
