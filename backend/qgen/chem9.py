"""Chemistry, Classes 9 and 10 — matter, solutions, atoms and molecules, atomic structure, equations, pH, carbon compounds."""
import re

from . import chemdata as cd
from .chemdata import mass, show
from .core import Fraction as F
from .core import Q, eqs, family, need, nf, sig, sup

Ch = "Chemistry"
SIMPLE = [("water", "H2O"), ("carbon dioxide", "CO2"), ("ammonia", "NH3"), ("methane", "CH4"), ("oxygen", "O2"), ("nitrogen", "N2"), ("hydrogen", "H2"), ("sodium hydroxide", "NaOH"),
          ("sodium chloride", "NaCl"), ("calcium carbonate", "CaCO3"), ("sulphuric acid", "H2SO4"), ("nitric acid", "HNO3"), ("hydrochloric acid", "HCl"), ("glucose", "C6H12O6"),
          ("calcium oxide", "CaO"), ("magnesium oxide", "MgO"), ("sulphur dioxide", "SO2"), ("ethanol", "C2H5OH"), ("calcium hydroxide", "Ca(OH)2"), ("sodium carbonate", "Na2CO3"),
          ("potassium chloride", "KCl"), ("zinc oxide", "ZnO"), ("aluminium oxide", "Al2O3"), ("hydrogen sulphide", "H2S"), ("calcium chloride", "CaCl2"), ("magnesium chloride", "MgCl2"),
          ("ethane", "C2H6"), ("ethene", "C2H4"), ("ethyne", "C2H2"), ("acetic acid", "CH3COOH"), ("sodium bicarbonate", "NaHCO3"), ("potassium nitrate", "KNO3"), ("copper sulphate", "CuSO4")]
KS = [0.1, 0.2, 0.25, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 10]


@family(Ch, 9, "Matter in Our Surroundings", "Temperature scales and latent heat", "easy", n=400)
def c9_matter(r):
    t = r.int(1, 3)
    c = r.int(-50, 400)
    if t == 1:
        return Q(f"Convert {nf(c)} °C to the Kelvin scale.", c + 273, "K", [c - 273, 273 - c, c + 373], f"Temperature in kelvin = temperature in °C + 273 = {nf(c)} + 273 = {c + 273} K.")
    if t == 2:
        K = r.int(200, 700)
        return Q(f"Convert {K} K to the Celsius scale.", K - 273, "°C", [K + 273, 273 - K, K - 373], f"Temperature in °C = temperature in kelvin − 273 = {K} − 273 = {nf(K - 273)} °C.")
    m = r.pick([0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 4, 5, 10])
    what, L, Ltxt = r.pick([("melt {} kg of ice at 0 °C", 3.34e5, "Latent heat of fusion of ice = 3.34 × 10⁵ J/kg"), ("change {} kg of water at 100 °C into steam at 100 °C", 2.26e6, "Latent heat of vaporisation of water = 2.26 × 10⁶ J/kg")])
    return Q(f"How much heat is needed to {what.format(nf(m))}? ({Ltxt}.)", m * L, "J", [m * L / 10, L / m if m != 1 else L * 2, m * L * 2], f"Q = mL = {nf(m)} × {nf(L)} = {nf(m * L)} J.")


@family(Ch, 9, "Is Matter Around Us Pure", "Concentration of solutions", "easy", n=1000)
def c9_mixture(r):
    t = r.int(1, 4)
    solute = r.pick(["common salt", "sugar", "glucose", "copper sulphate", "potassium nitrate", "sodium chloride", "ammonium chloride", "urea"])
    if t == 1:
        a, b = r.int(2, 80), r.int(20, 480, 10)
        pc = F(100 * a, a + b)
        need(pc.denominator in (1, 2, 4, 5))
        return Q(f"A solution contains {a} g of {solute} dissolved in {b} g of water. Find the concentration of the solution in terms of mass by mass percentage.", pc, "%",
                 [F(100 * a, b), 100 - pc, pc / 2], f"Mass of solution = {a} + {b} = {a + b} g. Concentration = ({a}/{a + b}) × 100 = {nf(pc)}%.")
    if t == 2:
        pc, m = r.pick([2, 4, 5, 8, 10, 12, 15, 20, 25, 30, 40]), r.int(50, 1000, 50)
        return Q(f"How much {solute} is present in {m} g of a {pc}% (mass by mass) solution of {solute} in water?", F(pc * m, 100), "g", [m - F(pc * m, 100), F(pc * m, 10), F(m, pc)],
                 f"Mass of solute = ({pc}/100) × {m} = {nf(F(pc * m, 100))} g.")
    if t == 3:
        s, T, w = r.int(10, 120), r.pick([293, 303, 313, 323, 333, 353]), r.pick([20, 25, 40, 50, 150, 200, 250, 500])
        v = F(s * w, 100)
        return Q(f"The solubility of {solute} in water at {T} K is {s} g per 100 g of water. What mass of {solute} is needed to make a saturated solution in {w} g of water at this temperature?",
                 v, "g", [F(s * 100, w), s + w, v * 2], f"100 g of water dissolves {s} g, so {w} g of water dissolves ({s}/100) × {w} = {nf(v)} g.")
    v, V = r.int(5, 60), r.int(100, 600, 50)
    pc = F(100 * v, V)
    need(pc.denominator in (1, 2, 4, 5) and v < V / 2)
    liq = r.pick(["alcohol", "ethanol", "acetone", "glycerine", "vinegar"])
    return Q(f"{v} mL of {liq} is mixed with water to make {V} mL of solution. Find the concentration of the solution in terms of volume by volume percentage.", pc, "%",
             [F(100 * v, V - v), 100 - pc, pc * 2], f"Concentration = (volume of solute/volume of solution) × 100 = ({v}/{V}) × 100 = {nf(pc)}%.")


@family(Ch, 9, "Atoms and Molecules", "Molecular mass and the mole concept", "easy", n=1500)
def c9_mole(r):
    t = r.int(1, 5)
    name, f = r.pick(SIMPLE)
    k = r.pick(KS)
    hint = cd.masses_hint(f)
    if t == 1:
        return Q(f"Calculate the molecular mass of {name}, {show(f)}. {hint}" if (name, f) in cd.MOLECULAR else f"Calculate the formula unit mass of {name}, {show(f)}. {hint}", mass(f), "u",
                 [mass(f) + 16, mass(f) - 1 if mass(f) > 3 else 5, sum(cd.AM[e] for e in cd.atoms(f)) if len(set(cd.atoms(f).values())) > 1 else mass(f) * 2],
                 f"Adding the atomic masses of all the atoms in {show(f)}: " + " + ".join(f"{c} × {cd.AM[e]:g}" if c > 1 else f"{cd.AM[e]:g}" for e, c in cd.atoms(f).items()) + f" = {nf(mass(f))} u.")
    if t == 2:
        return Q(f"How many moles are there in {nf(k * mass(f))} g of {name}, {show(f)}? {hint}", k, "mol", [k * 2, k / 2, k * 10],
                 f"Molar mass of {show(f)} = {nf(mass(f))} g. Number of moles = {nf(k * mass(f))}/{nf(mass(f))} = {nf(k)} mol.")
    if t == 3:
        return Q(f"Find the mass of {nf(k)} mol of {name}, {show(f)}. {hint}", k * mass(f), "g", [mass(f) if k != 1 else mass(f) * 2, k * mass(f) * 2, k * mass(f) / 2],
                 f"Molar mass of {show(f)} = {nf(mass(f))} g. Mass = {nf(k)} × {nf(mass(f))} = {nf(k * mass(f))} g.")
    if t == 4:
        need((name, f) in cd.MOLECULAR)
        n = k * 6.022e23
        return Q(f"How many molecules are present in {nf(k)} mol of {name}? (Avogadro number = 6.022 × 10²³.)", n, "", [n * 2, n / 2, n * 10], f"Number of molecules = {nf(k)} × 6.022 × 10²³ = {nf(n)}.")
    at = cd.atoms(f)
    need(len(at) == 2)
    (e1, c1), (e2, c2) = at.items()
    m1, m2 = F(int(c1 * cd.AM[e1] * 2), 2), F(int(c2 * cd.AM[e2] * 2), 2)
    ratio = m1 / m2
    ans = f"{ratio.numerator} : {ratio.denominator}"
    need(max(ratio.numerator, ratio.denominator) <= 80 and e1 in cd.NAMES and e2 in cd.NAMES)
    return Q(f"Find the ratio by mass of {cd.NAMES[e1]} to {cd.NAMES[e2]} in {name}, {show(f)}. {hint}", ans, "", [f"{ratio.denominator} : {ratio.numerator}", f"{c1} : {c2}", f"{ratio.numerator} : {ratio.denominator + 1}", f"{ratio.numerator + 1} : {ratio.denominator}"],
             f"Mass of {cd.NAMES[e1]} : mass of {cd.NAMES[e2]} = ({c1} × {nf(cd.AM[e1])}) : ({c2} × {nf(cd.AM[e2])}) = {nf(m1)} : {nf(m2)}"
             + ("" if f"{nf(m1)} : {nf(m2)}" == ans else f" = {ans}") + ".")


IONS9 = [("Na", 11, 23, 1), ("Mg", 12, 24, 2), ("Al", 13, 27, 3), ("Cl", 17, 35, -1), ("O", 8, 16, -2), ("K", 19, 39, 1), ("Ca", 20, 40, 2), ("F", 9, 19, -1), ("S", 16, 32, -2), ("N", 7, 14, -3), ("Li", 3, 7, 1)]
ISO = [("chlorine", 35, 37, 75, 25), ("bromine", 79, 81, 50, 50), ("boron", 10, 11, 20, 80), ("copper", 63, 65, 70, 30), ("an element X", 16, 18, 90, 10), ("an element Y", 20, 22, 90, 10),
       ("an element Z", 24, 26, 80, 20), ("neon", 20, 22, 90, 10), ("an element X", 35, 37, 60, 40), ("an element Y", 10, 11, 50, 50), ("an element Z", 12, 14, 95, 5), ("lithium", 6, 7, 10, 90),
       ("an element X", 39, 41, 90, 10), ("an element Y", 107, 109, 50, 50), ("an element Z", 28, 30, 75, 25), ("an element X", 14, 15, 80, 20)]


def shells(Z):
    out = []
    for cap in (2, 8, 8, 2):
        k = min(cap, Z)
        if k:
            out.append(k)
        Z -= k
    return out


@family(Ch, 9, "Structure of the Atom", "Sub-atomic particles, electronic configuration and isotopes", "easy", n=700)
def c9_atom(r):
    t = r.int(1, 6)
    Z, sym, name, A = r.pick(cd.ELEMENTS[:20])
    sh = shells(Z)
    if t == 1:
        return Q(f"An atom of {name} has atomic number {Z} and mass number {A}. How many neutrons does it have?", A - Z, "", [A, Z, A + Z], f"Number of neutrons = mass number − atomic number = {A} − {Z} = {A - Z}.")
    if t == 2:
        need(Z >= 3)
        ans = ", ".join(str(x) for x in sh)
        wrong = [", ".join(str(x) for x in w) for w in ([2, Z - 2] if Z - 2 != sh[-1] or len(sh) != 2 else [1, Z - 1], sh[:-1] + [sh[-1] - 1, 1] if sh[-1] > 1 else sh[:-2] + [sh[-2] - 1, 2],
                                                         [2, 8, Z - 10] if Z > 18 else [2, 6, Z - 8] if Z > 10 else [1, Z - 1], [Z])]
        return Q(f"Write the distribution of electrons in the shells K, L, M, … of an atom of {name} (atomic number {Z}).", ans, "", [w for w in wrong if w != ans],
                 f"The shells are filled in order, with at most 2 electrons in K and 8 in L and in M (for the first 20 elements). For Z = {Z} the distribution is {ans}.")
    if t == 3:
        return Q(f"How many valence electrons does an atom of {name} (atomic number {Z}) have?", sh[-1], "", [Z, sh[-1] + 1, 8 - sh[-1] if 8 - sh[-1] not in (sh[-1], 0) else 6, len(sh)],
                 f"The electronic configuration is {', '.join(str(x) for x in sh)}. The outermost shell has {sh[-1]} electron{'s' if sh[-1] != 1 else ''}.")
    if t == 4:
        ve = sh[-1]
        val = 0 if (Z in (2, 10, 18)) else (ve if ve <= 4 else 8 - ve)
        return Q(f"What is the valency of {name} (atomic number {Z})?", val, "", [ve if ve != val else val + 1, val + 2, 8 - val if 8 - val not in (val, ve) else 5, val + 3],
                 f"The electronic configuration is {', '.join(str(x) for x in sh)}, with {ve} electron{'s' if ve != 1 else ''} in the outermost shell. "
                 f"{'The outermost shell is complete, so the valency is 0' if val == 0 and Z in (2, 10, 18) else ('It loses or shares these, so the valency is ' + str(val)) if ve <= 4 else ('It needs ' + str(val) + ' more to complete the octet, so the valency is ' + str(val))}.")
    if t == 5:
        sym2, Z2, A2, q = r.pick(IONS9)
        ion = sym2 + ("" if abs(q) == 1 else sup(abs(q))) + ("⁺" if q > 0 else "⁻")
        return Q(f"How many electrons are present in the ion {ion}? (Atomic number of {sym2} = {Z2}.)", Z2 - q, "", [Z2 + q, Z2, A2 - Z2 if A2 - Z2 != Z2 - q else Z2 + 2],
                 f"A neutral atom of {sym2} has {Z2} electrons. The ion has {'lost' if q > 0 else 'gained'} {abs(q)} electron{'s' if abs(q) > 1 else ''}, so it has {Z2 - q}.")
    el, a1, a2, p1, p2 = r.pick(ISO)
    avg = F(a1 * p1 + a2 * p2, 100)
    return Q(f"{el.capitalize()} occurs in nature as two isotopes of mass numbers {a1} and {a2}, present in the proportions {p1}% and {p2}%. Find the average atomic mass of {el}.", avg, "u",
             [F(a1 + a2, 2) if F(a1 + a2, 2) != avg else avg + 1, F(a1 * p2 + a2 * p1, 100) if p1 != p2 else avg + 2, a1 + a2],
             f"Average atomic mass = ({a1} × {p1} + {a2} × {p2})/100 = {nf(avg)} u.")


def unbalanced(eq):
    return re.sub(r"(^|[ +→] ?)(\d+)(?=[A-Z(])", lambda m: m.group(1), eq)


@family(Ch, 10, "Chemical Reactions and Equations", "Balancing chemical equations", "medium", n=110)
def c10_balance(r):
    eq, reac, prod = r.pick(cd.REACTIONS)
    need(max(c for _, _, c, _ in reac + prod) > 1)
    skel = unbalanced(eq)
    allsp = reac + prod
    if r.chance(0.7):
        sp = r.pick(allsp)
        return Q(f"When the equation {skel} is balanced using the smallest whole numbers, what is the coefficient of {show(sp[1])}?", sp[2], "", [sp[2] + 1, sp[2] + 2, sp[2] * 2 if sp[2] > 1 else 4, sp[2] + 3],
                 f"Balancing the atoms of each element on the two sides gives {eq}. The coefficient of {show(sp[1])} is {sp[2]}.")
    tot = sum(c for _, _, c, _ in allsp)
    return Q(f"The equation {skel} is balanced using the smallest whole numbers. Find the sum of all the coefficients in the balanced equation.", tot, "", [tot + 1, tot - 1, len(allsp), tot + 2],
             f"The balanced equation is {eq}. Adding the coefficients (counting an unwritten coefficient as 1) gives {tot}.")


HYDRATES = [("copper sulphate crystals (blue vitriol)", "CuSO4.5H2O", 5), ("washing soda", "Na2CO3.10H2O", 10), ("gypsum", "CaSO4.2H2O", 2), ("green vitriol", "FeSO4.7H2O", 7),
            ("Epsom salt", "MgSO4.7H2O", 7), ("Glauber's salt", "Na2SO4.10H2O", 10), ("white vitriol", "ZnSO4.7H2O", 7)]


@family(Ch, 10, "Acids, Bases and Salts", "pH scale and water of crystallisation", "easy", n=160)
def c10_ph(r):
    t = r.int(1, 4)
    n = r.int(1, 13)
    if t == 1:
        return Q(f"The concentration of hydrogen ions in a solution is 10{sup(-n)} mol/L. Find the pH of the solution.", n, "", [14 - n if 14 - n != n else 1, n + 1, n - 1 if n > 1 else 10],
                 f"pH = −log[H⁺] = −log(10{sup(-n)}) = {n}. The solution is {'acidic' if n < 7 else 'neutral' if n == 7 else 'basic'}.")
    name, f, w = r.pick(HYDRATES)
    if t == 2:
        return Q(f"How many molecules of water of crystallisation are present in one formula unit of {name}, {show(f)}?", w, "", [w + 2, w // 2 if w > 2 else 1, w + 5, w + 3],
                 f"The formula {show(f)} shows {w} molecules of water attached to each formula unit of the salt.")
    if t == 3:
        return Q(f"Calculate the formula unit mass of {name}, {show(f)}. {cd.masses_hint(f)}", mass(f), "u", [mass(f) - 18 * w, mass(f) + 18, mass(f) - 18],
                 f"Mass of the anhydrous salt = {nf(mass(f) - 18 * w)} u and mass of {w} molecules of water = {w} × 18 = {18 * w} u. Total = {nf(mass(f))} u.")
    pc = sig(100 * 18 * w / mass(f), 4)
    return Q(f"Find the percentage by mass of water of crystallisation in {name}, {show(f)}. {cd.masses_hint(f)}", pc, "%", [sig(100 * 18 / mass(f), 4), sig(100 - float(pc), 4), sig(float(pc) / 2, 4)],
             f"Formula unit mass = {nf(mass(f))} u, of which water = {w} × 18 = {18 * w} u. Percentage of water = ({18 * w}/{nf(mass(f))}) × 100 {eqs(pc)} {nf(pc)}%.")


@family(Ch, 10, "Carbon and its Compounds", "Homologous series and formulae", "easy", n=330)
def c10_carbon(r):
    t = r.int(1, 5)
    n = r.int(1, 12)
    sub = lambda k: str(k).translate(cd.SUBS) if k > 1 else ""        # noqa: E731
    if t == 1:
        kind, h = r.pick([("alkane", 2 * n + 2), ("alkene", 2 * n), ("alkyne", 2 * n - 2)])
        need(n >= 2 or kind == "alkane")
        return Q(f"How many hydrogen atoms are there in a molecule of the {kind} that has {n} carbon atom{'s' if n > 1 else ''}?", h, "", [h + 2, h - 2 if h > 2 else 8, 2 * n + 1, n],
                 f"The general formula of the {kind}s is {'CnH(2n+2)' if kind == 'alkane' else 'CnH2n' if kind == 'alkene' else 'CnH(2n−2)'}. For n = {n} there are {h} hydrogen atoms.")
    if t == 2:
        return Q(f"Find the molecular mass of the alkane that has {n} carbon atom{'s' if n > 1 else ''}. (C = 12, H = 1.)", 14 * n + 2, "u", [14 * n, 14 * n + 4, 12 * n + 2],
                 f"The alkane is C{sub(n)}H{sub(2 * n + 2)}. Molecular mass = 12 × {n} + 1 × {2 * n + 2} = {14 * n + 2} u.")
    if t == 3:
        return Q(f"How many covalent bonds are there in a molecule of the alkane C{sub(n)}H{sub(2 * n + 2)}?", 3 * n + 1, "", [3 * n, 2 * n + 2, 3 * n + 2, 4 * n],
                 f"There are {n - 1} C–C bond{'s' if n != 2 else ''} and {2 * n + 2} C–H bonds: {n - 1} + {2 * n + 2} = {3 * n + 1} covalent bonds.")
    if t == 4:
        need(n <= 8)
        M = 14 * n + 18
        return Q(f"A saturated alcohol of the series CnH(2n+1)OH has a molecular mass of {M} u. How many carbon atoms does its molecule contain? (C = 12, H = 1, O = 16.)", n, "",
                 [n + 1, n - 1 if n > 1 else 3, n + 2], f"Molecular mass = 12n + (2n + 1) + 16 + 1 = 14n + 18 = {M}, so n = {n}.")
    a, b = r.int(1, 8), r.int(1, 4)
    return Q(f"By how many atomic mass units do two members of a homologous series differ if one has {b} more –CH₂– unit{'s' if b > 1 else ''} than the other? (C = 12, H = 1.)", 14 * b, "u",
             [12 * b, 16 * b, 14 * b + 2], f"Each –CH₂– unit has a mass of 12 + 2 = 14 u, so the difference is {b} × 14 = {14 * b} u.")
