"""Chemistry, Class 11 — mole concept, atomic structure, bonding, thermodynamics, equilibrium, redox, organic basics."""
import math

from . import chemdata as cd
from .chemdata import mass, show
from .core import Fraction as F
from .core import Q, eqs, family, fr, need, nf, sig, sup

Ch, C = "Chemistry", 11
KS = [0.1, 0.2, 0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 4, 5]
NA = "(Avogadro constant = 6.022 × 10²³ per mol.)"


def signed(x):
    return ("+" if x > 0 else "") + nf(x)


# ----------------------------------------------------------------------------- some basic concepts
@family(Ch, C, "Some Basic Concepts of Chemistry", "Mole concept", "easy", n=1500)
def c11_mole(r):
    t, k = r.int(1, 5), r.pick(KS)
    if t == 1:
        name, f = r.pick(cd.COMPOUNDS)
        return Q(f"How many moles are there in {nf(k * mass(f))} g of {name}, {show(f)}? {cd.masses_hint(f)}", k, "mol", [k * 2, k / 2, k * 10],
                 f"Molar mass of {show(f)} = {nf(mass(f))} g/mol. Number of moles = {nf(k * mass(f))}/{nf(mass(f))} = {nf(k)} mol.")
    if t == 2:
        name, f = r.pick(cd.COMPOUNDS)
        return Q(f"Find the mass of {nf(k)} mol of {name}, {show(f)}. {cd.masses_hint(f)}", k * mass(f), "g", [mass(f), k * mass(f) * 2, mass(f) / k if k != 1 else mass(f) * 3],
                 f"Molar mass of {show(f)} = {nf(mass(f))} g/mol. Mass = {nf(k)} × {nf(mass(f))} = {nf(k * mass(f))} g.")
    if t == 3:
        name, f = r.pick(cd.MOLECULAR)
        n = k * 6.022e23
        return Q(f"How many molecules are present in {nf(k * mass(f))} g of {name}, {show(f)}? {NA}", n, "", [n * 2, n / 2, n * 10],
                 f"Number of moles = {nf(k * mass(f))}/{nf(mass(f))} = {nf(k)}. Number of molecules = {nf(k)} × 6.022 × 10²³ = {nf(n)}.")
    if t == 4:
        name, f = r.pick(cd.GASES)
        return Q(f"What volume does {nf(k * mass(f))} g of {name}, {show(f)}, occupy at STP? (Molar volume of a gas at STP = 22.4 L.)", 22.4 * k, "L",
                 [22.4 * k * 2, 22.4, 22.4 * k / 2], f"Number of moles = {nf(k * mass(f))}/{nf(mass(f))} = {nf(k)}. Volume = {nf(k)} × 22.4 = {nf(22.4 * k)} L.")
    name, f = r.pick(cd.MOLECULAR)
    per = sum(cd.atoms(f).values())
    n = k * per * 6.022e23
    return Q(f"How many atoms are present in {nf(k)} mol of {name}, {show(f)}? {NA}", n, "", [k * 6.022e23, n * 2, n / 2],
             f"One molecule of {show(f)} contains {per} atoms. Number of atoms = {nf(k)} × {per} × 6.022 × 10²³ = {nf(n)}.")


EMPIRICAL = [("CH", 13, [("C₂H₂", 26), ("C₆H₆", 78)]), ("CH₂", 14, [("C₂H₄", 28), ("C₃H₆", 42), ("C₄H₈", 56), ("C₅H₁₀", 70), ("C₆H₁₂", 84)]),
             ("CH₂O", 30, [("C₂H₄O₂", 60), ("C₃H₆O₃", 90), ("C₆H₁₂O₆", 180), ("C₄H₈O₄", 120), ("C₅H₁₀O₅", 150)]), ("NO₂", 46, [("N₂O₄", 92)]),
             ("HO", 17, [("H₂O₂", 34)]), ("CH₃", 15, [("C₂H₆", 30)]), ("C₂H₅", 29, [("C₄H₁₀", 58)]), ("P₂O₅", 142, [("P₄O₁₀", 284)]),
             ("CH₂Cl", 49.5, [("C₂H₄Cl₂", 99)]), ("C₂H₄O", 44, [("C₄H₈O₂", 88)]), ("CH₃O", 31, [("C₂H₆O₂", 62)]), ("C₃H₄", 40, [("C₆H₈", 80), ("C₉H₁₂", 120)])]
SUBN = {"₀": 0, "₁": 1, "₂": 2, "₃": 3, "₄": 4, "₅": 5, "₆": 6, "₇": 7, "₈": 8, "₉": 9}


@family(Ch, C, "Some Basic Concepts of Chemistry", "Percentage composition and formulae", "medium", n=700)
def c11_percent(r):
    t = r.int(1, 3)
    if t == 1:
        name, f = r.pick(cd.COMPOUNDS)
        el = r.pick(list(cd.atoms(f)))
        need(el in cd.NAMES and len(cd.atoms(f)) > 1)
        part = cd.atoms(f)[el] * cd.AM[el]
        pc = sig(100 * part / mass(f), 4)
        return Q(f"Find the percentage by mass of {cd.NAMES[el]} in {name}, {show(f)}. {cd.masses_hint(f)}", pc, "%",
                 [sig(100 * cd.AM[el] / mass(f), 4) if cd.atoms(f)[el] > 1 else sig(100 - float(pc), 4), sig(100 * cd.atoms(f)[el] / sum(cd.atoms(f).values()), 4), sig(float(pc) / 2, 4)],
                 f"Molar mass of {show(f)} = {nf(mass(f))} g/mol, of which {cd.NAMES[el]} contributes {nf(part)} g. Percentage = ({nf(part)}/{nf(mass(f))}) × 100 {eqs(pc)} {nf(pc)}%.")
    if t == 2:
        ef, efm, mols = r.pick(EMPIRICAL)
        mf, M = r.pick(mols)
        n = round(M / efm)
        others = [m for e, _, ms in EMPIRICAL for m, _ in ms if m != mf][:]
        wrong = r.some([o for o in others if o[0] == mf[0]] or others, 3) + r.some(others, 3)
        return Q(f"A compound has the empirical formula {ef} and a molar mass of {nf(M)} g/mol. Find its molecular formula.", mf, "", [ef] + wrong,
                 f"Empirical formula mass of {ef} = {nf(efm)}. n = {nf(M)}/{nf(efm)} = {n}, so the molecular formula is ({ef}){str(n).translate(cd.SUBS)} = {mf}.")
    name, f = r.pick(cd.COMPOUNDS)
    el, k = r.pick(list(cd.atoms(f))), r.pick(KS)
    need(el in cd.NAMES and len(cd.atoms(f)) > 1)
    part = cd.atoms(f)[el] * cd.AM[el]
    return Q(f"What mass of {cd.NAMES[el]} is contained in {nf(k * mass(f))} g of {name}, {show(f)}? {cd.masses_hint(f)}", k * part, "g",
             [k * cd.AM[el] if cd.atoms(f)[el] > 1 else k * part / 2, k * mass(f) - k * part, k * part * 2],
             f"{nf(k * mass(f))} g of {show(f)} is {nf(k)} mol, and each mole contains {nf(part)} g of {cd.NAMES[el]}. Mass = {nf(k)} × {nf(part)} = {nf(k * part)} g.")


def cond(reactants, A):
    others = [x for x in reactants if x is not A]
    return f"reacts completely with excess {others[0][0]}" if others else "is decomposed completely by heating"


@family(Ch, C, "Some Basic Concepts of Chemistry", "Stoichiometry", "medium", n=1300)
def c11_stoich(r):
    eq, reac, prod = r.pick(cd.REACTIONS)
    A, Pd, k, t = r.pick(reac), r.pick(prod), r.pick([0.05, 0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 4, 5]), r.int(1, 4)
    mA = k * A[2] * mass(A[1])
    if t == 1:
        mP = k * Pd[2] * mass(Pd[1])
        return Q(f"What mass of {Pd[0]} is formed when {nf(mA)} g of {A[0]} {cond(reac, A)}? ({eq}; molar masses: {show(A[1])} = {nf(mass(A[1]))}, {show(Pd[1])} = {nf(mass(Pd[1]))} g/mol.)",
                 mP, "g", [k * mass(Pd[1]) if Pd[2] > 1 else mP / 2, mA, mP * 2],
                 f"{nf(mA)} g of {show(A[1])} = {nf(k * A[2])} mol. From the equation, {A[2]} mol of {show(A[1])} gives {Pd[2]} mol of {show(Pd[1])}, "
                 f"so {nf(k * Pd[2])} mol of {show(Pd[1])} is formed. Mass = {nf(k * Pd[2])} × {nf(mass(Pd[1]))} = {nf(mP)} g.")
    if t == 2:
        need(Pd[3])
        V = 22.4 * k * Pd[2]
        return Q(f"What volume of {Pd[0]}, measured at STP, is formed when {nf(mA)} g of {A[0]} {cond(reac, A)}? ({eq}; molar mass of {show(A[1])} = {nf(mass(A[1]))} g/mol; "
                 "molar volume at STP = 22.4 L.)", V, "L", [22.4 * k, V * 2, V / 2],
                 f"{nf(mA)} g of {show(A[1])} = {nf(k * A[2])} mol, which gives {nf(k * Pd[2])} mol of {show(Pd[1])}. Volume at STP = {nf(k * Pd[2])} × 22.4 = {nf(V)} L.")
    if t == 3:
        n = r.pick([0.2, 0.5, 1, 1.5, 2, 3, 4, 5, 6, 10])
        out = F(int(n * 10), 10) * F(Pd[2], A[2])
        need(out.denominator in (1, 2, 4, 5, 10, 20))
        return Q(f"How many moles of {Pd[0]} are formed when {nf(n)} mol of {A[0]} {cond(reac, A)}? ({eq})", out, "mol",
                 [F(int(n * 10), 10) * F(A[2], Pd[2]) if A[2] != Pd[2] else out * 2, n if out != n else out * 3, out / 2],
                 f"From the equation, {A[2]} mol of {show(A[1])} gives {Pd[2]} mol of {show(Pd[1])}. So {nf(n)} mol gives {nf(n)} × {Pd[2]}/{A[2]} = {nf(out)} mol.")
    need(len(reac) == 2)
    B = [x for x in reac if x is not A][0]
    mB = k * B[2] * mass(B[1])
    return Q(f"What mass of {B[0]} is needed to react completely with {nf(mA)} g of {A[0]}? ({eq}; molar masses: {show(A[1])} = {nf(mass(A[1]))}, {show(B[1])} = {nf(mass(B[1]))} g/mol.)",
             mB, "g", [k * mass(B[1]) if B[2] > 1 else mB * 2, mA, mB / 2],
             f"{nf(mA)} g of {show(A[1])} = {nf(k * A[2])} mol. It needs {nf(k * B[2])} mol of {show(B[1])}, i.e. {nf(k * B[2])} × {nf(mass(B[1]))} = {nf(mB)} g.")


@family(Ch, C, "Some Basic Concepts of Chemistry", "Limiting reagent", "hard", n=600)
def c11_limiting(r):
    eq, reac, prod = r.pick([x for x in cd.REACTIONS if len(x[1]) == 2])
    (A, B), Pd = reac, r.pick(prod)
    nA, nB = r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]), r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10])
    ea, eb = F(int(nA * 2), 2) / A[2], F(int(nB * 2), 2) / B[2]
    need(ea != eb)
    lim, ext = (A, ea) if ea < eb else (B, eb)
    out = ext * Pd[2]
    need(out.denominator in (1, 2, 4, 5, 10))
    slip = max(ea, eb) * Pd[2]
    if r.chance():
        return Q(f"{nf(nA)} mol of {A[0]} and {nf(nB)} mol of {B[0]} are allowed to react according to {eq}. Find the greatest number of moles of {Pd[0]} that can be formed.",
                 out, "mol", [slip, out * 2, F(int((nA + nB) * 2), 2)],
                 f"{nf(nA)} mol of {show(A[1])} needs {nf(ea * B[2])} mol of {show(B[1])}; {nf(nB)} mol is available, so {show(lim[1])} is the limiting reagent. "
                 f"Moles of {show(Pd[1])} formed = {nf(F(int((nA if lim is A else nB) * 2), 2))} × {Pd[2]}/{lim[2]} = {nf(out)} mol.")
    mP = out * F(int(mass(Pd[1]) * 2), 2)
    return Q(f"{nf(nA)} mol of {A[0]} and {nf(nB)} mol of {B[0]} are allowed to react according to {eq}. Find the greatest mass of {Pd[0]} that can be formed. "
             f"(Molar mass of {show(Pd[1])} = {nf(mass(Pd[1]))} g/mol.)", mP, "g", [slip * F(int(mass(Pd[1]) * 2), 2), mP * 2, mP / 2],
             f"{nf(nA)} mol of {show(A[1])} needs {nf(ea * B[2])} mol of {show(B[1])}; {nf(nB)} mol is available, so {show(lim[1])} is the limiting reagent. "
             f"Moles of {show(Pd[1])} formed = {nf(out)}, i.e. {nf(out)} × {nf(mass(Pd[1]))} = {nf(mP)} g.")


SOLUTES = [("sodium hydroxide", "NaOH"), ("sodium chloride", "NaCl"), ("glucose", "C6H12O6"), ("urea", "NH2CONH2"), ("potassium hydroxide", "KOH"),
           ("sulphuric acid", "H2SO4"), ("sodium carbonate", "Na2CO3"), ("potassium chloride", "KCl"), ("silver nitrate", "AgNO3"), ("sucrose", "C12H22O11"),
           ("nitric acid", "HNO3"), ("calcium chloride", "CaCl2"), ("potassium nitrate", "KNO3"), ("magnesium sulphate", "MgSO4"), ("hydrogen chloride", "HCl"),
           ("oxalic acid", "H2C2O4"), ("potassium permanganate", "KMnO4"), ("acetic acid", "CH3COOH")]


@family(Ch, C, "Some Basic Concepts of Chemistry", "Concentration of solutions", "medium", n=1300)
def c11_conc(r):
    t = r.int(1, 5)
    name, f = r.pick(SOLUTES)
    if t == 1:
        k, V = r.pick([0.05, 0.1, 0.2, 0.25, 0.5, 1, 2]), r.pick([100, 200, 250, 400, 500, 1000, 2000])
        M = F(int(k * 100), 100) / F(V, 1000)
        return Q(f"{nf(k * mass(f))} g of {name}, {show(f)}, is dissolved in water and the solution is made up to {V} mL. Find the molarity of the solution. "
                 f"(Molar mass of {show(f)} = {nf(mass(f))} g/mol.)", M, "M", [k, M / 10, M * 2],
                 f"Moles of {show(f)} = {nf(k * mass(f))}/{nf(mass(f))} = {nf(k)}. Molarity = {nf(k)}/{nf(V / 1000)} L = {nf(M)} M.")
    if t == 2:
        M, V = r.pick([0.05, 0.1, 0.2, 0.25, 0.5, 1, 2]), r.pick([100, 200, 250, 400, 500, 1000])
        m = M * V / 1000 * mass(f)
        return Q(f"What mass of {name}, {show(f)}, is needed to prepare {V} mL of a {nf(M)} M solution? (Molar mass of {show(f)} = {nf(mass(f))} g/mol.)", m, "g",
                 [M * mass(f), m * 10, m / 2], f"Moles needed = {nf(M)} × {nf(V / 1000)} = {nf(M * V / 1000)}. Mass = {nf(M * V / 1000)} × {nf(mass(f))} = {nf(m)} g.")
    if t == 3:
        M1, V1, V2 = r.pick([0.5, 1, 2, 2.5, 4, 5, 6, 10, 12]), r.pick([10, 20, 25, 50, 100, 200, 250]), r.pick([100, 200, 250, 400, 500, 1000, 2000])
        M2 = F(int(M1 * 10), 10) * F(V1, V2)
        need(V2 > V1 and M2.denominator in (1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100))
        return Q(f"{V1} mL of a {nf(M1)} M solution of {name} is diluted with water to {V2} mL. Find the molarity of the diluted solution.", M2, "M",
                 [F(int(M1 * 10), 10) * F(V2, V1), M2 * 10, M2 / 2], f"M₁V₁ = M₂V₂, so M₂ = ({nf(M1)} × {V1})/{V2} = {nf(M2)} M.")
    if t == 4:
        a, b = r.int(1, 9), r.int(1, 19)
        x = F(a, a + b)
        need(x.denominator in (2, 4, 5, 8, 10, 20, 25))
        liq = r.pick(["ethanol", "methanol", "acetone", "ethylene glycol", "acetic acid"])
        return Q(f"A solution contains {a} mol of {liq} and {b} mol of water. Find the mole fraction of {liq} in the solution.", x, "", [F(b, a + b), F(a, b) if a != b else F(1, 3), x / 2],
                 f"Mole fraction of {liq} = {a}/({a} + {b}) = {nf(x)}.")
    a, b = r.int(2, 60), r.int(20, 480, 10)
    pc = F(100 * a, a + b)
    need(pc.denominator in (1, 2, 4, 5))
    return Q(f"{a} g of {name} is dissolved in {b} g of water. Find the mass percentage of {name} in the solution.", pc, "%", [F(100 * a, b), 100 - pc, pc / 2],
             f"Mass of solution = {a} + {b} = {a + b} g. Mass percentage = ({a}/{a + b}) × 100 = {nf(pc)}%.")


# ----------------------------------------------------------------------------- structure of atom
SUBSHELL = {0: "s", 1: "p", 2: "d", 3: "f"}


@family(Ch, C, "Structure of Atom", "Quantum numbers and orbitals", "easy", n=90)
def c11_quantum(r):
    t, n = r.int(1, 6), r.int(1, 6)
    l = r.int(0, min(n - 1, 3))
    orb = f"{n}{SUBSHELL[l]}"
    if t == 1:
        return Q(f"How many orbitals are there in the shell with principal quantum number n = {n}?", n * n, "", [2 * n * n, n, 2 * n + 1],
                 f"Number of orbitals in a shell = n² = {n}² = {n * n}.")
    if t == 2:
        return Q(f"What is the maximum number of electrons that can be accommodated in the shell with n = {n}?", 2 * n * n, "", [n * n, 2 * n, 2 * (2 * n + 1)],
                 f"Maximum number of electrons in a shell = 2n² = 2 × {n}² = {2 * n * n}.")
    if t == 3:
        l2 = r.int(0, 3)
        return Q(f"What is the maximum number of electrons that a {SUBSHELL[l2]} subshell can hold?", 2 * (2 * l2 + 1), "", [2 * l2 + 1, 2 * l2 + 4, 4 * l2 + 6],
                 f"A subshell with azimuthal quantum number l = {l2} has 2l + 1 = {2 * l2 + 1} orbitals, each holding 2 electrons: {2 * (2 * l2 + 1)} electrons.")
    need(n >= 2)
    if t == 4:
        return Q(f"How many radial nodes does a {orb} orbital have?", n - l - 1, "", [n - 1, l, n - l], f"Number of radial nodes = n − l − 1 = {n} − {l} − 1 = {n - l - 1}.")
    if t == 5:
        return Q(f"What is the total number of nodes (radial and angular) in a {orb} orbital?", n - 1, "", [n - l - 1 if l else n, n, l if l != n - 1 else n + 1],
                 f"Radial nodes = n − l − 1 = {n - l - 1} and angular nodes = l = {l}. Total = n − 1 = {n - 1}.")
    return Q(f"How many orbitals are there in the {orb} subshell?", 2 * l + 1, "", [2 * (2 * l + 1), l + 1 if l else 2, n * n],
             f"For the {SUBSHELL[l]} subshell l = {l}, so the number of orbitals = 2l + 1 = {2 * l + 1}.")


IONS = [("Na", 11, 1), ("Mg", 12, 2), ("Al", 13, 3), ("Cl", 17, -1), ("O", 8, -2), ("K", 19, 1), ("Ca", 20, 2), ("F", 9, -1), ("S", 16, -2), ("N", 7, -3),
        ("Fe", 26, 2), ("Fe", 26, 3), ("Cu", 29, 2), ("Zn", 30, 2), ("Li", 3, 1), ("Be", 4, 2), ("Br", 35, -1), ("Cr", 24, 3), ("Mn", 25, 2), ("Co", 27, 3), ("Ni", 28, 2)]


def ion(sym, q):
    return sym + ("" if abs(q) == 1 else sup(abs(q))) + ("⁺" if q > 0 else "⁻")


@family(Ch, C, "Structure of Atom", "Electrons, protons and neutrons; electronic configuration", "easy", n=200)
def c11_config(r):
    t = r.int(1, 5)
    Z, sym, name, A = r.pick(cd.ELEMENTS[2:30])
    cfg = cd.config(Z)
    if t == 1:
        return Q(f"How many unpaired electrons are there in the ground state of an atom of {name} (Z = {Z})?", cd.unpaired(cfg), "",
                 [cd.unpaired(cfg) + 1, max(cfg.values()) % 7, cfg[list(cfg)[-1]] + 2, 0 if cd.unpaired(cfg) else 2],
                 f"The electronic configuration of {name} is {cd.config_text(cfg)}. Filling the orbitals singly first (Hund's rule) leaves {cd.unpaired(cfg)} unpaired electron{'' if cd.unpaired(cfg) == 1 else 's'}.")
    if t == 2:
        return Q(f"How many neutrons are there in the nucleus of an atom of {name} with atomic number {Z} and mass number {A}?", A - Z, "", [A, Z, A + Z],
                 f"Number of neutrons = mass number − atomic number = {A} − {Z} = {A - Z}.")
    if t == 3:
        sym2, Z2, q = r.pick(IONS)
        return Q(f"How many electrons are there in the ion {ion(sym2, q)}? (Atomic number of {sym2} = {Z2}.)", Z2 - q, "", [Z2 + q, Z2, Z2 - 2 * q],
                 f"A neutral atom of {sym2} has {Z2} electrons. The ion has {'lost' if q > 0 else 'gained'} {abs(q)}, so it has {Z2 - q} electrons.")
    if t == 4:
        p = sum(v for k, v in cfg.items() if k.endswith("p"))
        need(Z >= 5)
        return Q(f"How many electrons in an atom of {name} (Z = {Z}) are present in p orbitals?", p, "", [p + 2, Z - p, p - 1 if p > 1 else 4],
                 f"The electronic configuration of {name} is {cd.config_text(cfg)}. The p subshells together hold {p} electrons.")
    s = sum(v for k, v in cfg.items() if k.endswith("s"))
    return Q(f"How many electrons in an atom of {name} (Z = {Z}) are present in s orbitals?", s, "", [s + 2, s - 1, Z - s if Z - s != s else s + 3],
             f"The electronic configuration of {name} is {cd.config_text(cfg)}. The s subshells together hold {s} electrons.")


@family(Ch, C, "Structure of Atom", "Radiation, Bohr model and matter waves", "medium", n=800)
def c11_photon(r):
    t = r.int(1, 5)
    if t == 1:
        lam = r.pick([300, 400, 500, 600, 750, 200, 250, 150, 100, 1000, 1200, 1500, 800, 375, 480, 625])
        v = 3e17 / lam
        return Q(f"Find the frequency of radiation of wavelength {lam} nm. (c = 3 × 10⁸ m/s.)", v, "Hz", [v / 1000, v * 10, v / 2],
                 f"ν = c/λ = (3 × 10⁸)/({lam} × 10⁻⁹) = {nf(v)} Hz.")
    if t == 2:
        a, e = r.pick([1, 2, 3, 4, 5, 6, 7.5, 8]), r.pick([13, 14, 15, 16])
        E = sig(6.626e-34 * a * 10 ** e, 4)
        return Q(f"Find the energy of one photon of radiation of frequency {nf(a * 10 ** e)} Hz. (h = 6.626 × 10⁻³⁴ J s.)", E, "J", [float(E) * 10, float(E) / 10, float(E) * 2],
                 f"E = hν = 6.626 × 10⁻³⁴ × {nf(a * 10 ** e)} {eqs(E)} {nf(E)} J.")
    if t == 3:
        m, v = r.pick([0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.5, 1]), r.pick([10, 20, 30, 33, 50, 60, 66, 100, 110, 132, 300, 330])
        lam = sig(6.626e-34 / (m * v), 3)
        what = r.pick(["A ball", "A bullet", "A stone", "A body"])
        return Q(f"{what} of mass {nf(m)} kg moves with a speed of {v} m/s. Find its de Broglie wavelength. (h = 6.626 × 10⁻³⁴ J s.)", lam, "m",
                 [float(lam) * 10, float(lam) / 10, sig(6.626e-34 * m * v, 3)], f"λ = h/(mv) = (6.626 × 10⁻³⁴)/({nf(m)} × {v}) {eqs(lam)} {nf(lam)} m.")
    if t == 4:
        Z, n, who = r.pick([(1, 1, "a hydrogen atom"), (1, 2, "a hydrogen atom"), (1, 3, "a hydrogen atom"), (1, 4, "a hydrogen atom"), (2, 1, "the He⁺ ion"),
                            (2, 2, "the He⁺ ion"), (2, 3, "the He⁺ ion"), (2, 4, "the He⁺ ion"), (3, 1, "the Li²⁺ ion"), (3, 2, "the Li²⁺ ion"), (3, 3, "the Li²⁺ ion"), (1, 5, "a hydrogen atom")])
        rad = sig(52.9 * n * n / Z, 4)
        return Q(f"The radius of the first Bohr orbit of hydrogen is 52.9 pm. Find the radius of the orbit with n = {n} in {who}.", rad, "pm",
                 [sig(52.9 * n / Z, 4), sig(52.9 * n * n * Z, 4) if Z > 1 else sig(52.9 * n * n * 2, 4), sig(52.9 * Z / (n * n), 4) if n > 1 else sig(52.9 * 4, 4)],
                 f"r = 52.9 × n²/Z pm = 52.9 × {n * n}/{Z} {eqs(rad)} {nf(rad)} pm.")
    Pw, lam = r.pick([10, 25, 40, 60, 100, 150, 200]), r.pick([400, 450, 500, 550, 600, 650, 700])
    n = sig(Pw * lam * 1e-9 / (6.626e-34 * 3e8), 3)
    return Q(f"A {Pw} W lamp gives out light of wavelength {lam} nm only. How many photons does it emit each second? (h = 6.626 × 10⁻³⁴ J s; c = 3 × 10⁸ m/s.)", n, "",
             [float(n) * 10, float(n) / 10, float(n) * 2],
             f"Energy of one photon = hc/λ = (6.626 × 10⁻³⁴ × 3 × 10⁸)/({lam} × 10⁻⁹) J. Number of photons per second = {Pw} J ÷ that energy {eqs(n)} {nf(n)}.")


# ----------------------------------------------------------------------------- periodicity and bonding
def position(Z):
    cfg = cd.config(Z)
    period = max(int(k[0]) for k in cfg)
    last = [k for k in ("1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p") if k in cfg][-1]
    if Z == 2:
        return period, 18, "s"
    if last.endswith("s"):
        return period, cfg[last], "s"
    if last.endswith("p"):
        return period, 12 + cfg[last], "p"
    return period, cfg["3d"] + cfg["4s"], "d"


@family(Ch, C, "Classification of Elements and Periodicity in Properties", "Position of elements in the periodic table", "easy", n=110)
def c11_periodic(r):
    Z, sym, name, A = r.pick(cd.ELEMENTS[2:])
    period, group, block = position(Z)
    cfg = cd.config_text(cd.config(Z))
    t = r.int(1, 3)
    if t == 1:
        return Q(f"An element has atomic number {Z}. In which group of the modern periodic table is it placed?", group, "", [group + 1 if group < 18 else 16, period, group - 1 if group > 1 else 3, (group + 10) % 18 + 1],
                 f"Its electronic configuration is {cfg}, so it is {'an' if block == 's' else 'a'} {block}-block element of group {group}.")
    if t == 2:
        return Q(f"An element has atomic number {Z}. To which period of the periodic table does it belong?", period, "", [period + 1, period - 1 if period > 1 else 5, group if group != period else 6, 6],
                 f"Its electronic configuration is {cfg}. The outermost shell is n = {period}, so it belongs to period {period}.")
    return Q(f"To which block of the periodic table does the element with atomic number {Z} belong?", f"{block}-block", "", [f"{b}-block" for b in "spdf" if b != block],
             f"Its electronic configuration is {cfg}. The last electron enters a {block} subshell, so it is a {block}-block element.")


def bond_order(n):
    b = a = 0
    for cap, kind in ((2, "b"), (2, "a"), (2, "b"), (2, "a"), (6, "b"), (4, "a"), (2, "a")):
        k = min(cap, n)
        n -= k
        b, a = (b + k, a) if kind == "b" else (b, a + k)
    return F(b - a, 2)


DIATOMIC = [("H₂", 2), ("He₂⁺", 3), ("Li₂", 6), ("B₂", 10), ("C₂", 12), ("N₂", 14), ("N₂⁺", 13), ("N₂⁻", 15), ("O₂", 16), ("O₂⁺", 15), ("O₂⁻", 17), ("O₂²⁻", 18),
            ("F₂", 18), ("CO", 14), ("NO", 15), ("NO⁺", 14), ("CN⁻", 14), ("H₂⁺", 1), ("Be₂", 8), ("Ne₂", 20), ("He₂", 4)]
# (formula, bond pairs round the central atom, lone pairs on it, hybridisation, shape)
VSEPR = [("BeCl₂", 2, 0, "sp", "linear"), ("BF₃", 3, 0, "sp²", "trigonal planar"), ("CH₄", 4, 0, "sp³", "tetrahedral"), ("NH₃", 3, 1, "sp³", "trigonal pyramidal"),
         ("H₂O", 2, 2, "sp³", "bent"), ("PCl₅", 5, 0, "sp³d", "trigonal bipyramidal"), ("SF₆", 6, 0, "sp³d²", "octahedral"), ("SF₄", 4, 1, "sp³d", "see-saw"),
         ("ClF₃", 3, 2, "sp³d", "T-shaped"), ("XeF₂", 2, 3, "sp³d", "linear"), ("XeF₄", 4, 2, "sp³d²", "square planar"), ("BrF₅", 5, 1, "sp³d²", "square pyramidal"),
         ("NH₄⁺", 4, 0, "sp³", "tetrahedral"), ("H₃O⁺", 3, 1, "sp³", "trigonal pyramidal"), ("PCl₃", 3, 1, "sp³", "trigonal pyramidal"), ("SiF₄", 4, 0, "sp³", "tetrahedral"),
         ("CCl₄", 4, 0, "sp³", "tetrahedral"), ("BCl₃", 3, 0, "sp²", "trigonal planar"), ("H₂S", 2, 2, "sp³", "bent"), ("NF₃", 3, 1, "sp³", "trigonal pyramidal"),
         ("OF₂", 2, 2, "sp³", "bent"), ("PF₅", 5, 0, "sp³d", "trigonal bipyramidal"), ("IF₅", 5, 1, "sp³d²", "square pyramidal"), ("ICl₄⁻", 4, 2, "sp³d²", "square planar"),
         ("I₃⁻", 2, 3, "sp³d", "linear"), ("BeF₂", 2, 0, "sp", "linear"), ("AlCl₃", 3, 0, "sp²", "trigonal planar"), ("PH₃", 3, 1, "sp³", "trigonal pyramidal"),
         ("SCl₂", 2, 2, "sp³", "bent"), ("BrF₃", 3, 2, "sp³d", "T-shaped"), ("XeOF₄", 5, 1, "sp³d²", "square pyramidal"), ("SiCl₄", 4, 0, "sp³", "tetrahedral")]


@family(Ch, C, "Chemical Bonding and Molecular Structure", "Bond order, hybridisation and shape", "medium", n=170)
def c11_bonding(r):
    t = r.int(1, 5)
    if t == 1:
        sp, n = r.pick(DIATOMIC)
        bo = bond_order(n)
        return Q(f"Using molecular orbital theory, find the bond order of {sp}.", bo, "", [bo + F(1, 2), bo + 1, abs(bo - 1) if bo != F(1, 2) else F(3, 2), bo + F(3, 2)],
                 f"{sp} has {n} electrons. Bond order = ½(electrons in bonding orbitals − electrons in antibonding orbitals) = {nf(bo)}.")
    f, bp, lp, hyb, shape = r.pick(VSEPR)
    if t == 2:
        return Q(f"How many lone pairs of electrons are there on the central atom in {f}?", lp, "", [lp + 1, bp, lp + 2, 4 if lp != 4 else 5],
                 f"In {f} the central atom forms {bp} bonds and has {lp} lone {'pair' if lp == 1 else 'pairs'} of electrons left over.")
    if t == 3:
        return Q(f"What is the hybridisation of the central atom in {f}?", hyb, "", [h for h in ("sp", "sp²", "sp³", "sp³d", "sp³d²") if h != hyb],
                 f"The central atom has {bp} bond pairs and {lp} lone {'pair' if lp == 1 else 'pairs'}, i.e. {bp + lp} electron pairs, which corresponds to {hyb} hybridisation.")
    if t == 4:
        shapes = ["linear", "trigonal planar", "tetrahedral", "trigonal pyramidal", "bent", "trigonal bipyramidal", "octahedral", "see-saw", "T-shaped", "square planar", "square pyramidal"]
        return Q(f"What is the shape of {f} according to VSEPR theory?", shape, "", r.mix([s for s in shapes if s != shape])[:5],
                 f"The central atom has {bp} bond pairs and {lp} lone {'pair' if lp == 1 else 'pairs'}. This arrangement gives a {shape} shape.")
    return Q(f"What is the total number of electron pairs (bond pairs and lone pairs) around the central atom in {f}?", bp + lp, "", [bp, bp + lp + 1, lp + 1, bp + lp - 1 if bp + lp > 2 else 7],
             f"There are {bp} bond pairs and {lp} lone {'pair' if lp == 1 else 'pairs'} around the central atom: {bp + lp} electron pairs in all.")


# ----------------------------------------------------------------------------- thermodynamics and equilibrium
FORM = {"CH₄(g)": -74.8, "C₂H₆(g)": -84.7, "C₂H₄(g)": 52.3, "C₃H₈(g)": -103.8, "C₂H₂(g)": 226.7, "CO(g)": -110.5, "CO₂(g)": -393.5, "H₂O(l)": -285.8,
        "CaCO₃(s)": -1206.9, "CaO(s)": -635.1, "NH₃(g)": -46.1, "NO(g)": 90.3, "NO₂(g)": 33.2, "SO₂(g)": -296.8, "SO₃(g)": -395.7, "C₂H₅OH(l)": -277.7,
        "C₆H₆(l)": 49.0, "HCl(g)": -92.3, "H₂O(g)": -241.8, "CH₃OH(l)": -238.7}
HESS = [("CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l)", {"CH₄(g)": 1}, {"CO₂(g)": 1, "H₂O(l)": 2}), ("2C₂H₆(g) + 7O₂(g) → 4CO₂(g) + 6H₂O(l)", {"C₂H₆(g)": 2}, {"CO₂(g)": 4, "H₂O(l)": 6}),
        ("C₂H₄(g) + 3O₂(g) → 2CO₂(g) + 2H₂O(l)", {"C₂H₄(g)": 1}, {"CO₂(g)": 2, "H₂O(l)": 2}), ("C₃H₈(g) + 5O₂(g) → 3CO₂(g) + 4H₂O(l)", {"C₃H₈(g)": 1}, {"CO₂(g)": 3, "H₂O(l)": 4}),
        ("2C₂H₂(g) + 5O₂(g) → 4CO₂(g) + 2H₂O(l)", {"C₂H₂(g)": 2}, {"CO₂(g)": 4, "H₂O(l)": 2}), ("2CO(g) + O₂(g) → 2CO₂(g)", {"CO(g)": 2}, {"CO₂(g)": 2}),
        ("CaCO₃(s) → CaO(s) + CO₂(g)", {"CaCO₃(s)": 1}, {"CaO(s)": 1, "CO₂(g)": 1}), ("2NO(g) + O₂(g) → 2NO₂(g)", {"NO(g)": 2}, {"NO₂(g)": 2}),
        ("2SO₂(g) + O₂(g) → 2SO₃(g)", {"SO₂(g)": 2}, {"SO₃(g)": 2}), ("C₂H₅OH(l) + 3O₂(g) → 2CO₂(g) + 3H₂O(l)", {"C₂H₅OH(l)": 1}, {"CO₂(g)": 2, "H₂O(l)": 3}),
        ("2C₆H₆(l) + 15O₂(g) → 12CO₂(g) + 6H₂O(l)", {"C₆H₆(l)": 2}, {"CO₂(g)": 12, "H₂O(l)": 6}), ("C₂H₄(g) + H₂(g) → C₂H₆(g)", {"C₂H₄(g)": 1}, {"C₂H₆(g)": 1}),
        ("CO(g) + H₂O(g) → CO₂(g) + H₂(g)", {"CO(g)": 1, "H₂O(g)": 1}, {"CO₂(g)": 1}), ("2CH₃OH(l) + 3O₂(g) → 2CO₂(g) + 4H₂O(l)", {"CH₃OH(l)": 2}, {"CO₂(g)": 2, "H₂O(l)": 4}),
        ("C₂H₂(g) + 2H₂(g) → C₂H₆(g)", {"C₂H₂(g)": 1}, {"C₂H₆(g)": 1}), ("4NH₃(g) + 5O₂(g) → 4NO(g) + 6H₂O(g)", {"NH₃(g)": 4}, {"NO(g)": 4, "H₂O(g)": 6})]
DNG = [("N₂(g) + 3H₂(g) → 2NH₃(g)", -2), ("2SO₂(g) + O₂(g) → 2SO₃(g)", -1), ("PCl₅(g) → PCl₃(g) + Cl₂(g)", 1), ("CaCO₃(s) → CaO(s) + CO₂(g)", 1),
       ("2H₂(g) + O₂(g) → 2H₂O(l)", -3), ("C(s) + O₂(g) → CO₂(g)", 0), ("N₂O₄(g) → 2NO₂(g)", 1), ("2NH₃(g) → N₂(g) + 3H₂(g)", 2), ("CH₄(g) + 2O₂(g) → CO₂(g) + 2H₂O(l)", -2),
       ("H₂(g) + I₂(g) → 2HI(g)", 0), ("2CO(g) + O₂(g) → 2CO₂(g)", -1), ("NH₄Cl(s) → NH₃(g) + HCl(g)", 2), ("2KClO₃(s) → 2KCl(s) + 3O₂(g)", 3), ("C₂H₄(g) + H₂(g) → C₂H₆(g)", -1)]


@family(Ch, C, "Thermodynamics", "Internal energy, enthalpy and free energy", "medium", n=1500)
def c11_thermo(r):
    t = r.int(1, 6)
    if t == 1:
        q, w = r.int(100, 2000, 50), r.int(50, 1500, 50)
        need(q != w)
        if r.chance():
            return Q(f"A system absorbs {q} J of heat and does {w} J of work on the surroundings. Find the change in the internal energy of the system.", q - w, "J",
                     [q + w, w - q, q], f"ΔU = q + w, with q = +{q} J and w = −{w} J. So ΔU = {q} − {w} = {nf(q - w)} J.")
        return Q(f"{w} J of work is done on a system and the system gives out {q} J of heat. Find the change in the internal energy of the system.", w - q, "J",
                 [q + w, q - w, -(q + w)], f"ΔU = q + w, with q = −{q} J and w = +{w} J. So ΔU = −{q} + {w} = {nf(w - q)} J.")
    if t == 2:
        Pe, V1, dV = r.pick([1, 2, 2.5, 4, 5]), r.int(1, 10), r.int(1, 12)
        w = -Pe * dV * 101.3
        return Q(f"A gas expands from {V1} L to {V1 + dV} L against a constant external pressure of {nf(Pe)} atm. Find the work done. (1 L atm = 101.3 J.)", w, "J",
                 [-w, -Pe * dV, w / 2], f"w = −P(ext)ΔV = −{nf(Pe)} × ({V1 + dV} − {V1}) L atm = −{nf(Pe * dV)} L atm = {nf(w)} J.")
    if t == 3:
        eq, dn = r.pick(DNG)
        T, dU = r.pick([298, 300, 400, 500]), r.int(-900, 900, 10) / 10
        need(dn != 0)
        dH = round(dU + dn * 8.314 * T / 1000, 2)
        return Q(f"For the reaction {eq}, ΔU = {nf(dU)} kJ at {T} K. Find ΔH for the reaction at this temperature. (R = 8.314 J/K mol.)", sig(dH, 5), "kJ",
                 [round(dU - dn * 8.314 * T / 1000, 2), dU, round(dU + dn * 8.314 * T, 1)],
                 f"Δn(g) = {signed(dn)}. ΔH = ΔU + Δn(g)RT = {nf(dU)} + ({signed(dn)}) × 8.314 × 10⁻³ × {T} ≈ {nf(sig(dH, 5))} kJ.")
    if t == 4:
        eq, reac, prod = r.pick(HESS)
        dH = round(sum(FORM[s] * c for s, c in prod.items()) - sum(FORM[s] * c for s, c in reac.items()), 1)
        data = "; ".join(f"{s} = {nf(FORM[s])}" for s in list(reac) + list(prod))
        slip = round(sum(FORM[s] for s in prod) - sum(FORM[s] for s in reac), 1)
        return Q(f"Calculate the standard enthalpy change of the reaction {eq} from the standard enthalpies of formation (in kJ/mol): {data}.", dH, "kJ",
                 [-dH, slip if slip != dH else dH / 2, round(sum(FORM[s] * c for s, c in prod.items()) + sum(FORM[s] * c for s, c in reac.items()), 1)],
                 f"ΔH° = ΣΔfH°(products) − ΣΔfH°(reactants) = [{' + '.join(f'{c} × ({nf(FORM[s])})' if c > 1 else f'({nf(FORM[s])})' for s, c in prod.items())}] − "
                 f"[{' + '.join(f'{c} × ({nf(FORM[s])})' if c > 1 else f'({nf(FORM[s])})' for s, c in reac.items())}] = {nf(dH)} kJ. (Elements in their standard states count as zero.)")
    dH, dS, T = r.int(-200, 200, 5), r.int(-300, 300, 10), r.pick([250, 298, 300, 400, 500, 600, 1000])
    need(dH and dS)
    if t == 5:
        dG = round(dH - T * dS / 1000, 2)
        return Q(f"For a reaction ΔH = {nf(dH)} kJ and ΔS = {nf(dS)} J/K. Find ΔG for the reaction at {T} K.", dG, "kJ", [round(dH + T * dS / 1000, 2), dH - T * dS, round(dH - dS / 1000, 2)],
                 f"ΔG = ΔH − TΔS = {nf(dH)} − {T} × ({nf(dS)} × 10⁻³) = {nf(dG)} kJ.")
    need(dH * dS > 0)
    Te = F(1000 * dH, dS)
    need(Te.denominator in (1, 2, 4, 5) and 100 <= Te <= 3000)
    return Q(f"For a reaction ΔH = {nf(dH)} kJ and ΔS = {nf(dS)} J/K. At what temperature is the reaction at equilibrium (ΔG = 0)?", Te, "K", [Te / 1000 * 100, Te + 273, Te * 2],
             f"At equilibrium ΔG = 0, so T = ΔH/ΔS = ({nf(dH)} × 1000)/({nf(dS)}) = {nf(Te)} K.")


@family(Ch, C, "Equilibrium", "Equilibrium constant", "medium", n=800)
def c11_equilibrium(r):
    t = r.int(1, 4)
    cs = [0.1, 0.2, 0.25, 0.4, 0.5, 1, 1.5, 2, 3, 4]
    if t == 1:
        a, b, c = r.pick(cs), r.pick(cs), r.pick(cs)
        eq, K, expr = r.pick([("H₂(g) + I₂(g) ⇌ 2HI(g)", lambda a, b, c: c * c / (a * b), "[HI]²/([H₂][I₂])"), ("N₂O₄(g) ⇌ 2NO₂(g)", lambda a, b, c: c * c / a, "[NO₂]²/[N₂O₄]"),
                              ("PCl₅(g) ⇌ PCl₃(g) + Cl₂(g)", lambda a, b, c: b * c / a, "[PCl₃][Cl₂]/[PCl₅]"), ("2SO₂(g) + O₂(g) ⇌ 2SO₃(g)", lambda a, b, c: c * c / (a * a * b), "[SO₃]²/([SO₂]²[O₂])")])
        names = {"H₂(g) + I₂(g) ⇌ 2HI(g)": ("H₂", "I₂", "HI"), "N₂O₄(g) ⇌ 2NO₂(g)": ("N₂O₄", None, "NO₂"), "PCl₅(g) ⇌ PCl₃(g) + Cl₂(g)": ("PCl₅", "PCl₃", "Cl₂"),
                 "2SO₂(g) + O₂(g) ⇌ 2SO₃(g)": ("SO₂", "O₂", "SO₃")}[eq]
        Kc = sig(K(a, b, c), 3)
        given = ", ".join(f"[{n}] = {nf(v)} mol/L" for n, v in zip(names, (a, b, c)) if n)
        return Q(f"At a certain temperature the equilibrium concentrations for the reaction {eq} are {given}. Find the equilibrium constant Kc.", Kc, "",
                 [sig(1 / K(a, b, c), 3), sig(K(a, b, c) * 2, 3), sig(K(a, b, c) / 2, 3)], f"Kc = {expr}. Putting in the values, Kc {eqs(Kc)} {nf(Kc)}.")
    K = r.pick([0.01, 0.02, 0.04, 0.05, 0.1, 0.2, 0.25, 0.5, 2, 4, 5, 10, 16, 20, 25, 50, 64, 100, 400])
    eq, rev, dbl, half = r.pick([("H₂(g) + I₂(g) ⇌ 2HI(g)", "2HI(g) ⇌ H₂(g) + I₂(g)", "2H₂(g) + 2I₂(g) ⇌ 4HI(g)", "½H₂(g) + ½I₂(g) ⇌ HI(g)"),
                                 ("N₂(g) + O₂(g) ⇌ 2NO(g)", "2NO(g) ⇌ N₂(g) + O₂(g)", "2N₂(g) + 2O₂(g) ⇌ 4NO(g)", "½N₂(g) + ½O₂(g) ⇌ NO(g)"),
                                 ("2SO₂(g) + O₂(g) ⇌ 2SO₃(g)", "2SO₃(g) ⇌ 2SO₂(g) + O₂(g)", "4SO₂(g) + 2O₂(g) ⇌ 4SO₃(g)", "SO₂(g) + ½O₂(g) ⇌ SO₃(g)"),
                                 ("N₂(g) + 3H₂(g) ⇌ 2NH₃(g)", "2NH₃(g) ⇌ N₂(g) + 3H₂(g)", "2N₂(g) + 6H₂(g) ⇌ 4NH₃(g)", "½N₂(g) + (3/2)H₂(g) ⇌ NH₃(g)")])
    if t == 2:
        v = sig(1 / K, 3)
        return Q(f"The equilibrium constant for {eq} is {nf(K)} at a certain temperature. Find the equilibrium constant for {rev} at the same temperature.", v, "",
                 [K, sig(K * K, 3), sig(math.sqrt(K), 3)], f"The reaction has been reversed, so K′ = 1/K = 1/{nf(K)} {eqs(v)} {nf(v)}.")
    if t == 3:
        v = sig(K * K, 3)
        return Q(f"The equilibrium constant for {eq} is {nf(K)} at a certain temperature. Find the equilibrium constant for {dbl} at the same temperature.", v, "",
                 [2 * K, sig(1 / K, 3), sig(math.sqrt(K), 3)], f"The equation has been multiplied by 2, so K′ = K² = ({nf(K)})² {eqs(v)} {nf(v)}.")
    need(math.isqrt(round(K * 10000)) ** 2 == round(K * 10000))
    v = sig(math.sqrt(K), 3)
    return Q(f"The equilibrium constant for {eq} is {nf(K)} at a certain temperature. Find the equilibrium constant for {half} at the same temperature.", v, "",
             [K / 2, sig(K * K, 3), sig(1 / K, 3)], f"The equation has been multiplied by ½, so K′ = √K = √{nf(K)} = {nf(v)}.")


@family(Ch, C, "Equilibrium", "pH, buffers and solubility product", "medium", n=600)
def c11_ph(r):
    t = r.int(1, 6)
    n = r.int(1, 5)
    if t == 1:
        acid = r.pick(["HCl", "HNO₃", "HBr", "HClO₄"])
        return Q(f"Find the pH of a 10{sup(-n)} M solution of {acid}.", n, "", [14 - n, n + 1, 2 * n if n != 14 - n else 1], f"{acid} is a strong acid, so [H⁺] = 10{sup(-n)} M and pH = −log[H⁺] = {n}.")
    if t == 2:
        base = r.pick(["NaOH", "KOH"])
        return Q(f"Find the pH of a 10{sup(-n)} M solution of {base} at 25 °C.", 14 - n, "", [n, 14 + n, 7], f"{base} is a strong base, so [OH⁻] = 10{sup(-n)} M and pOH = {n}. pH = 14 − {n} = {14 - n}.")
    if t == 3:
        pH = r.int(1, 13)
        return Q(f"The pH of a solution is {pH}. Find the concentration of hydrogen ions in it.", f"10{sup(-pH)} M", "", [f"10{sup(-(14 - pH))} M" if pH != 7 else "10⁻⁵ M", f"{pH} M", f"10{sup(pH)} M", f"10{sup(-pH - 1)} M"],
                 f"pH = −log[H⁺], so [H⁺] = 10{sup(-pH)} M.")
    if t == 4:
        # a real acid with its salt; a buffer works only while [salt]/[acid] lies between about 0.1 and 10
        acid, salt, pKa = r.pick([("acetic acid", "sodium acetate", 4.76), ("acetic acid", "potassium acetate", 4.74), ("formic acid", "sodium formate", 3.75),
                                  ("benzoic acid", "sodium benzoate", 4.2), ("lactic acid", "sodium lactate", 3.86), ("propanoic acid", "sodium propanoate", 4.87),
                                  ("hydrofluoric acid", "sodium fluoride", 3.17), ("hypochlorous acid", "sodium hypochlorite", 7.53),
                                  ("hydrocyanic acid", "sodium cyanide", 9.21), ("carbonic acid", "sodium hydrogencarbonate", 6.37)])
        ca, cs = r.pick([(0.1, 0.1), (0.2, 0.2), (0.5, 0.5), (0.05, 0.05), (0.1, 1), (0.01, 0.1), (0.02, 0.2), (0.05, 0.5), (1, 0.1), (0.1, 0.01), (0.2, 0.02), (0.5, 0.05)])
        ratio = round(cs / ca, 2)
        d = {1: 0, 10: 1, 0.1: -1}[ratio]
        ans = round(pKa + d, 2)
        if r.chance(0.7):
            text = f"A buffer solution is {nf(ca)} M in {acid} and {nf(cs)} M in {salt}. Find its pH. (pKa of {acid} = {nf(pKa)}.)"
            sol = f"pH = pKa + log([salt]/[acid]) = {nf(pKa)} + log({nf(cs)}/{nf(ca)}) = {nf(pKa)} + ({nf(d)}) = {nf(ans)}."
        else:
            text = f"A buffer solution contains {acid} (pKa = {nf(pKa)}) and {salt}. The ratio [salt]/[acid] in the buffer is {nf(ratio)}. Find the pH of the buffer."
            sol = f"pH = pKa + log([salt]/[acid]) = {nf(pKa)} + log {nf(ratio)} = {nf(pKa)} + ({nf(d)}) = {nf(ans)}."
        return Q(text, ans, "", [round(pKa - d, 2) if d else round(pKa + 1, 2), round(pKa + ratio, 2) if ratio != d else round(pKa + 3, 2), round(pKa / 2, 2), round(14 - pKa, 2)], sol)
    a, e = r.pick([1, 2, 3, 4, 5]), r.int(3, 7)
    s = a * 10.0 ** (-e)
    if t == 5:
        Ksp = a * a * 10.0 ** (-2 * e)
        salt = "a sparingly soluble salt " + r.pick(["AB", "MX", "AX", "MA"])
        return Q(f"The solubility of {salt} in water at a certain temperature is {nf(s)} mol/L. Find its solubility product.", Ksp, "", [s, Ksp * 4, 2 * s],
                 f"For a salt of the type AB, Ksp = s² = ({nf(s)})² = {nf(Ksp)}.")
    Ksp = 4 * a ** 3 * 10.0 ** (-3 * e)
    salt = "a sparingly soluble salt " + r.pick(["AB₂", "MX₂", "A₂B", "M₂X"])
    return Q(f"The solubility of {salt} in water at a certain temperature is {nf(s)} mol/L. Find its solubility product.", Ksp, "", [Ksp / 4, s * s, Ksp * 2],
             f"For a salt of the type AB₂ or A₂B, Ksp = 4s³ = 4 × ({nf(s)})³ = {nf(Ksp)}.")


# ----------------------------------------------------------------------------- redox
KNOWN = {"H": 1, "O": -2, "Na": 1, "K": 1, "Li": 1, "Ca": 2, "Mg": 2, "Ba": 2, "Al": 3, "F": -1, "Cl": -1}
SPECIES = [("KMnO4", 0, "Mn"), ("K2Cr2O7", 0, "Cr"), ("H2SO4", 0, "S"), ("HNO3", 0, "N"), ("NH3", 0, "N"), ("H2O2", 0, "O"), ("Na2S2O3", 0, "S"), ("MnO2", 0, "Mn"),
           ("Fe2O3", 0, "Fe"), ("CrO4", -2, "Cr"), ("SO3", -2, "S"), ("NO3", -1, "N"), ("ClO4", -1, "Cl"), ("PO4", -3, "P"), ("H3PO3", 0, "P"), ("Na2SO3", 0, "S"),
           ("KClO3", 0, "Cl"), ("NaOCl", 0, "Cl"), ("CO2", 0, "C"), ("CH4", 0, "C"), ("C2H6", 0, "C"), ("H2S", 0, "S"), ("SO2", 0, "S"), ("N2O", 0, "N"), ("NO2", 0, "N"),
           ("N2O5", 0, "N"), ("MnO4", -2, "Mn"), ("Cr2O3", 0, "Cr"), ("H3PO4", 0, "P"), ("HClO", 0, "Cl"), ("HClO2", 0, "Cl"), ("HClO3", 0, "Cl"), ("HClO4", 0, "Cl"),
           ("NH4", 1, "N"), ("N2H4", 0, "N"), ("NO", 0, "N"), ("SO3", 0, "S"), ("H2C2O4", 0, "C"), ("K2MnO4", 0, "Mn"), ("Na2O2", 0, "O"), ("OF2", 0, "O"), ("CaH2", 0, "H"),
           ("NaH", 0, "H"), ("KO2", 0, "O"), ("Fe3O4", 0, "Fe"), ("S4O6", -2, "S"), ("BaO2", 0, "O"), ("Mn2O7", 0, "Mn"), ("P4O10", 0, "P"), ("Cl2O7", 0, "Cl"),
           ("H4P2O7", 0, "P"), ("C6H12O6", 0, "C"), ("CH3OH", 0, "C"), ("HCHO", 0, "C"), ("HCOOH", 0, "C"), ("CCl4", 0, "C"), ("CHCl3", 0, "C"), ("H3PO2", 0, "P"),
           ("Cr2O7", -2, "Cr"), ("MnO4", -1, "Mn"), ("SO4", -2, "S"), ("CO3", -2, "C"), ("NO2", -1, "N"), ("ClO3", -1, "Cl"), ("S2O3", -2, "S"), ("C2O4", -2, "C"),
           ("NH2OH", 0, "N"), ("HN3", 0, "N"), ("Na2S4O6", 0, "S"), ("K2O", 0, "K"), ("Al2O3", 0, "Al"), ("CaO", 0, "Ca"), ("XeF4", 0, "Xe"), ("XeO3", 0, "Xe"), ("XeF6", 0, "Xe"),
           ("PCl5", 0, "P"), ("PCl3", 0, "P"), ("SF6", 0, "S"), ("IF7", 0, "I"), ("BrF5", 0, "Br"), ("SCl2", 0, "S"), ("H2SO3", 0, "S"), ("HNO2", 0, "N"), ("H2S2O7", 0, "S")]
ELNAME = {"Mn": "manganese", "Cr": "chromium", "S": "sulphur", "N": "nitrogen", "O": "oxygen", "Fe": "iron", "Cl": "chlorine", "P": "phosphorus", "C": "carbon",
          "H": "hydrogen", "K": "potassium", "Al": "aluminium", "Ca": "calcium", "Xe": "xenon", "I": "iodine", "Br": "bromine"}
TRANSFER = [("one MnO₄⁻ ion when it is reduced to Mn²⁺ in acidic solution", "gained", 5, "Mn goes from +7 to +2"), ("one MnO₄⁻ ion when it is reduced to MnO₂", "gained", 3, "Mn goes from +7 to +4"),
            ("one MnO₄⁻ ion when it is reduced to MnO₄²⁻", "gained", 1, "Mn goes from +7 to +6"), ("one Cr₂O₇²⁻ ion when it is reduced to Cr³⁺", "gained", 6, "each of the two Cr atoms goes from +6 to +3"),
            ("one C₂O₄²⁻ ion when it is oxidised to CO₂", "lost", 2, "each of the two C atoms goes from +3 to +4"), ("one molecule of H₂O₂ when it is oxidised to O₂", "lost", 2, "each of the two O atoms goes from −1 to 0"),
            ("one molecule of H₂O₂ when it is reduced to H₂O", "gained", 2, "each of the two O atoms goes from −1 to −2"), ("one NO₃⁻ ion when it is reduced to NO", "gained", 3, "N goes from +5 to +2"),
            ("one NO₃⁻ ion when it is reduced to NH₄⁺", "gained", 8, "N goes from +5 to −3"), ("one ClO₃⁻ ion when it is reduced to Cl⁻", "gained", 6, "Cl goes from +5 to −1"),
            ("one IO₃⁻ ion when it is reduced to iodine, I₂", "gained", 5, "I goes from +5 to 0"), ("one Sn²⁺ ion when it is oxidised to Sn⁴⁺", "lost", 2, "Sn goes from +2 to +4"),
            ("one SO₃²⁻ ion when it is oxidised to SO₄²⁻", "lost", 2, "S goes from +4 to +6"), ("one BrO₃⁻ ion when it is reduced to Br⁻", "gained", 6, "Br goes from +5 to −1"),
            ("one MnO₂ unit when it is reduced to Mn²⁺", "gained", 2, "Mn goes from +4 to +2"), ("one atom of aluminium when it is oxidised to Al³⁺", "lost", 3, "Al goes from 0 to +3"),
            ("one NO₂⁻ ion when it is oxidised to NO₃⁻", "lost", 2, "N goes from +3 to +5"), ("one H₂S molecule when it is oxidised to sulphur", "lost", 2, "S goes from −2 to 0"),
            ("one ClO⁻ ion when it is reduced to Cl⁻", "gained", 2, "Cl goes from +1 to −1"), ("one Fe²⁺ ion when it is oxidised to Fe³⁺", "lost", 1, "Fe goes from +2 to +3"),
            ("one SO₂ molecule when it is oxidised to SO₄²⁻", "lost", 2, "S goes from +4 to +6"), ("one NO₃⁻ ion when it is reduced to NO₂", "gained", 1, "N goes from +5 to +4"),
            ("one N₂H₄ molecule when it is oxidised to N₂", "lost", 4, "each of the two N atoms goes from −2 to 0"), ("one ClO₄⁻ ion when it is reduced to Cl⁻", "gained", 8, "Cl goes from +7 to −1")]


def ox_text(x):
    x = F(x)
    return "0" if x == 0 else ("+" if x > 0 else "−") + fr(abs(x))


def ox_number(f, q, el):
    at = cd.atoms(f)
    rest = sum(KNOWN[e] * c for e, c in at.items() if e != el)
    return F(q - rest, at[el])


def species(f, q):
    return show(f) + ("" if q == 0 else ("" if abs(q) == 1 else sup(abs(q))) + ("⁺" if q > 0 else "⁻"))


@family(Ch, C, "Redox Reactions", "Oxidation number and electron transfer", "medium", n=150)
def c11_redox(r):
    if r.chance(0.72):
        f, q, el = r.pick(SPECIES)
        x = ox_number(f, q, el)
        at = cd.atoms(f)
        others = " + ".join(f"{c} × ({ox_text(KNOWN[e])})" if c > 1 else f"({ox_text(KNOWN[e])})" for e, c in at.items() if e != el)
        cands = [x + 1, x - 1, x + 2, x - 2, -x if x else F(3), x + 3]
        ask = r.pick([f"Find the oxidation number of {ELNAME[el]} in {species(f, q)}.", f"What is the oxidation state of {ELNAME[el]} in {species(f, q)}?"])
        return Q(ask, ox_text(x), "", [ox_text(c) for c in cands],
                 f"Let the oxidation number of {el} be x. Then {'' if at[el] == 1 else str(at[el])}x + {others} = {ox_text(q) if q else '0'}, which gives x = {ox_text(x)}.")
    what, how, n, why = r.pick(TRANSFER)
    return Q(f"How many electrons are {how} by {what}?", n, "", [n + 1, n - 1 if n > 1 else 4, n * 2, n + 2], f"Here {why}, so {n} electron{'s are' if n > 1 else ' is'} {how}.")


# ----------------------------------------------------------------------------- organic chemistry
# (name, formula, rings, π bonds)
BONDS = [("ethene", "C2H4", 0, 1), ("ethyne", "C2H2", 0, 2), ("benzene", "C6H6", 1, 3), ("propene", "C3H6", 0, 1), ("buta-1,3-diene", "C4H6", 0, 2), ("ethane", "C2H6", 0, 0),
         ("propyne", "C3H4", 0, 2), ("hydrogen cyanide", "HCN", 0, 2), ("carbon dioxide", "CO2", 0, 2), ("ethanoic acid", "CH3COOH", 0, 1), ("propanone", "CH3COCH3", 0, 1),
         ("ethanal", "CH3CHO", 0, 1), ("methanal", "HCHO", 0, 1), ("but-1-ene", "C4H8", 0, 1), ("toluene", "C6H5CH3", 1, 3), ("ethanol", "C2H5OH", 0, 0),
         ("ethanenitrile", "CH3CN", 0, 2), ("cyclohexane", "C6H12", 1, 0), ("cyclohexene", "C6H10", 1, 1), ("but-2-yne", "C4H6", 0, 2), ("propane", "C3H8", 0, 0),
         ("phenol", "C6H5OH", 1, 3), ("benzaldehyde", "C6H5CHO", 1, 4), ("styrene", "C6H5CHCH2", 1, 4), ("naphthalene", "C10H8", 2, 5), ("propenal", "CH2CHCHO", 0, 2),
         ("urea", "NH2CONH2", 0, 1), ("methanoic acid", "HCOOH", 0, 1), ("but-1-en-3-yne", "C4H4", 0, 3), ("methane", "CH4", 0, 0), ("cyclopropane", "C3H6", 1, 0),
         ("pent-1-yne", "C5H8", 0, 2), ("aniline", "C6H5NH2", 1, 3), ("ethyl ethanoate", "CH3COOC2H5", 0, 1), ("propanoic acid", "C2H5COOH", 0, 1)]


def du(f):
    a = cd.atoms(f)
    return F(2 * a.get("C", 0) + 2 + a.get("N", 0) - a.get("H", 0) - a.get("Cl", 0) - a.get("Br", 0), 2)


for _n, _f, _rings, _pi in BONDS:
    assert du(_f) == _rings + _pi, _n


def hill(c, h, br, cl, n, o):
    return "".join(e + (str(k).translate(cd.SUBS) if k > 1 else "") for e, k in (("C", c), ("H", h), ("Br", br), ("Cl", cl), ("N", n), ("O", o)) if k)


@family(Ch, C, "Organic Chemistry - Some Basic Principles and Techniques", "Formulae, bonds and analysis of organic compounds", "medium", n=1000)
def c11_organic(r):
    t = r.int(1, 6)
    if t == 1:
        c, n, o, x, d = r.int(2, 10), r.pick([0, 0, 0, 1]), r.pick([0, 0, 1, 2, 3]), r.pick([0, 0, 0, 1, 2]), r.int(0, 5)
        h = 2 * c + 2 + n - x - 2 * d
        need(h >= 1 and x + n + o <= 4)
        cl = x if r.chance() else 0
        f = hill(c, h, x - cl, cl, n, o)
        return Q(f"Find the degree of unsaturation (number of rings plus π bonds) of a compound with the molecular formula {f}.", d, "", [d + 1, d - 1 if d else 3, d + 2],
                 f"Degree of unsaturation = (2C + 2 + N − H − X)/2 = (2 × {c} + 2{' + ' + str(n) if n else ''} − {h}{' − ' + str(x) if x else ''})/2 = {d}.")
    if t in (2, 3):
        name, f, rings, pb = r.pick(BONDS)
        sg = sum(cd.atoms(f).values()) - 1 + rings
        if t == 2:
            return Q(f"How many σ (sigma) bonds are there in a molecule of {name}, {show(f)}?", sg, "", [sg - 1, sg + pb if pb else sg + 2, sg + 1, sg - rings - 2],
                     f"Every pair of bonded atoms is joined by one σ bond. {name.capitalize()} has {sum(cd.atoms(f).values())} atoms{' and one ring' if rings == 1 else ' and two rings' if rings == 2 else ''}, "
                     f"which gives {sg} σ bonds.")
        return Q(f"How many π (pi) bonds are there in a molecule of {name}, {show(f)}?", pb, "", [pb + 1, pb + 2, pb - 1 if pb else 3, sg],
                 f"Each double bond has one π bond and each triple bond has two. Counting them in {name} gives {pb} π bond{'s' if pb != 1 else ''}.")
    m = r.pick([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 1])
    if t == 4:
        p = r.pick([12, 24, 30, 36, 40, 48, 54, 60, 72, 75, 80, 84, 90])
        mc = p * m * 44 / 1200
        return Q(f"On complete combustion, {nf(m)} g of an organic compound gave {nf(mc)} g of carbon dioxide. Find the percentage of carbon in the compound.", p, "%",
                 [p * 44 / 12 / 10, 100 - p, p / 2], f"Mass of carbon = (12/44) × {nf(mc)} = {nf(mc * 12 / 44)} g. Percentage of carbon = ({nf(mc * 12 / 44)}/{nf(m)}) × 100 = {p}%.")
    if t == 5:
        p = r.pick([2, 4, 5, 6, 8, 10, 12, 12.5, 15, 16, 20, 25])
        mw = p * m * 18 / 200
        return Q(f"On complete combustion, {nf(m)} g of an organic compound gave {nf(mw)} g of water. Find the percentage of hydrogen in the compound.", p, "%",
                 [p * 2, p / 2, p * 9], f"Mass of hydrogen = (2/18) × {nf(mw)} = {nf(mw * 2 / 18)} g. Percentage of hydrogen = ({nf(mw * 2 / 18)}/{nf(m)}) × 100 = {nf(p)}%.")
    M, V = r.pick([0.1, 0.2, 0.25, 0.5, 1]), r.pick([10, 20, 25, 40, 50])
    p = 1.4 * M * V / m
    need(2 <= p <= 60)
    return Q(f"In Kjeldahl's method, the ammonia obtained from {nf(m)} g of an organic compound neutralised {V} mL of {nf(M)} M HCl. Find the percentage of nitrogen in the compound.",
             sig(p, 4), "%", [sig(p / 1.4, 4), sig(p * 2, 4), sig(p / 2, 4)],
             f"Moles of NH₃ = moles of HCl = {nf(M)} × {V}/1000 = {nf(M * V / 1000)}. Mass of nitrogen = {nf(M * V / 1000)} × 14 = {nf(M * V * 14 / 1000)} g. "
             f"Percentage of nitrogen = ({nf(M * V * 14 / 1000)}/{nf(m)}) × 100 {eqs(sig(p, 4))} {nf(sig(p, 4))}%.")


HC = [("methane", 1, 4), ("ethane", 2, 6), ("propane", 3, 8), ("butane", 4, 10), ("pentane", 5, 12), ("hexane", 6, 14), ("octane", 8, 18), ("ethene", 2, 4), ("propene", 3, 6),
      ("but-1-ene", 4, 8), ("ethyne", 2, 2), ("propyne", 3, 4), ("benzene", 6, 6), ("toluene", 7, 8), ("cyclohexane", 6, 12), ("heptane", 7, 16), ("decane", 10, 22)]


@family(Ch, C, "Hydrocarbons", "Formulae and combustion of hydrocarbons", "medium", n=700)
def c11_hydrocarbons(r):
    t = r.int(1, 5)
    if t <= 2:
        n = r.int(2, 24)
        kind, h, gen = r.pick([("alkane", 2 * n + 2, "CnH(2n+2)"), ("alkene", 2 * n, "CnH2n"), ("alkyne", 2 * n - 2, "CnH(2n−2)")])
        art = "an" if kind[0] == "a" else "a"
        if t == 1:
            return Q(f"How many hydrogen atoms are there in a molecule of {art} {kind} that has {n} carbon atoms?", h, "", [h + 2, h - 2 if h > 2 else 8, 2 * n + 1, n],
                     f"The general formula of {art} {kind} is {gen}. For n = {n} the number of hydrogen atoms is {h}.")
        need(n <= 12)
        return Q(f"Find the molar mass of the open-chain {kind} that has {n} carbon atoms. (C = 12, H = 1.)", 12 * n + h, "g/mol", [12 * n + h + 2, 12 * n + h - 2, 14 * n + 4 if kind != 'alkane' else 14 * n],
                 f"The general formula of {art} {kind} is {gen}, so the formula is C{str(n).translate(cd.SUBS)}H{str(h).translate(cd.SUBS)}. Molar mass = 12 × {n} + {h} = {12 * n + h} g/mol.")
    name, c, h = r.pick(HC)
    f = f"C{str(c).translate(cd.SUBS) if c > 1 else ''}H{str(h).translate(cd.SUBS)}"
    o2 = F(4 * c + h, 4)
    if t == 3:
        k = r.pick([0.5, 1, 2, 3, 4, 5])
        v = o2 * F(int(k * 2), 2)
        return Q(f"How many moles of oxygen are needed for the complete combustion of {nf(k)} mol of {name}, {f}?", v, "mol", [c * k, v * 2, (c + F(h, 2)) * F(int(k * 2), 2)],
                 f"{f} + {nf(o2)}O₂ → {c}CO₂ + {nf(F(h, 2))}H₂O, so each mole of {name} needs {nf(o2)} mol of oxygen. For {nf(k)} mol, {nf(v)} mol is needed.")
    k = r.pick([0.1, 0.2, 0.25, 0.5, 1, 2])
    M = 12 * c + h
    if t == 4:
        return Q(f"What volume of carbon dioxide, measured at STP, is formed by the complete combustion of {nf(k * M)} g of {name}, {f}? (C = 12, H = 1; molar volume at STP = 22.4 L.)",
                 22.4 * k * c, "L", [22.4 * k, 22.4 * c, 22.4 * k * c / 2],
                 f"{nf(k * M)} g of {name} = {nf(k * M)}/{M} = {nf(k)} mol. Each mole gives {c} mol of CO₂, so volume = {nf(k)} × {c} × 22.4 = {nf(22.4 * k * c)} L.")
    return Q(f"What mass of water is formed by the complete combustion of {nf(k * M)} g of {name}, {f}? (C = 12, H = 1, O = 16.)", 9 * h * k, "g", [18 * k, 18 * h * k, 9 * k * c],
             f"{nf(k * M)} g of {name} = {nf(k)} mol. Each mole gives {nf(F(h, 2))} mol of water, so mass of water = {nf(k)} × {nf(F(h, 2))} × 18 = {nf(9 * h * k)} g.")
