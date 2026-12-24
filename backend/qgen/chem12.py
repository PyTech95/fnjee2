"""Chemistry, Class 12 — solutions, electrochemistry, kinetics, d-block, coordination compounds, organic and biomolecule arithmetic."""
import math

from .chem11 import SOLUTES, ox_number, ox_text, species
from .chemdata import mass, show
from .core import Fraction as F
from .core import Q, dp2, eqs, family, fr, need, nf, sig, sup

Ch, C = "Chemistry", 12


# ----------------------------------------------------------------------------- solutions
@family(Ch, C, "Solutions", "Concentration terms", "easy", n=1300)
def c12_conc(r):
    t = r.int(1, 4)
    name, f = r.pick(SOLUTES)
    if t == 1:
        k, w = r.pick([0.05, 0.1, 0.2, 0.25, 0.5, 1, 2]), r.pick([100, 200, 250, 400, 500, 1000, 2000])
        m = F(int(k * 100), 100) / F(w, 1000)
        return Q(f"{nf(k * mass(f))} g of {name}, {show(f)}, is dissolved in {w} g of water. Find the molality of the solution. (Molar mass of {show(f)} = {nf(mass(f))} g/mol.)",
                 m, "mol/kg", [k, m / 10, m * 2], f"Moles of solute = {nf(k * mass(f))}/{nf(mass(f))} = {nf(k)}. Molality = {nf(k)}/{nf(w / 1000)} kg = {nf(m)} mol/kg.")
    if t == 2:
        k, j = r.pick([0.5, 1, 2, 3, 4, 5]), r.int(2, 50)
        x = F(int(k * 2), 2) / (F(int(k * 2), 2) + j)
        need(x.denominator in (2, 4, 5, 8, 10, 20, 25, 40, 50, 100))
        solute, fs = r.pick([("glucose", "C6H12O6"), ("urea", "NH2CONH2"), ("sucrose", "C12H22O11"), ("ethanol", "C2H5OH"), ("ethylene glycol", "C2H6O2")])
        return Q(f"A solution is made by dissolving {nf(k * mass(fs))} g of {solute} (molar mass {nf(mass(fs))} g/mol) in {18 * j} g of water. Find the mole fraction of {solute}.",
                 x, "", [1 - x, F(int(k * 2), 2 * j) if F(int(k * 2), 2 * j) != x else x * 2, x / 2],
                 f"Moles of {solute} = {nf(k * mass(fs))}/{nf(mass(fs))} = {nf(k)}; moles of water = {18 * j}/18 = {j}. Mole fraction = {nf(k)}/({nf(k)} + {j}) = {nf(x)}.")
    if t == 3:
        a, b = r.pick([0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20]), r.pick([0.5, 1, 2, 2.5, 4, 5, 10])
        what = r.pick(["fluoride ions", "dissolved oxygen", "chlorine", "lead ions", "nitrate ions", "arsenic"])
        return Q(f"A {nf(b)} kg sample of water is found to contain {nf(a)} mg of {what}. Express the concentration of {what} in parts per million (ppm).", a / b, "ppm",
                 [a * b, a / b * 1000, a / b / 10], f"ppm = (mass of solute/mass of solution) × 10⁶ = ({nf(a)} × 10⁻⁶ kg/{nf(b)} kg) × 10⁶ = {nf(a / b)} ppm.")
    acid, fa, pc, d = r.pick([("sulphuric acid", "H2SO4", 98, 1.84), ("nitric acid", "HNO3", 63, 1.4), ("hydrochloric acid", "HCl", 36.5, 1.2), ("sulphuric acid", "H2SO4", 49, 1.4),
                              ("nitric acid", "HNO3", 70, 1.42), ("hydrochloric acid", "HCl", 38, 1.19), ("acetic acid", "CH3COOH", 60, 1.05), ("sulphuric acid", "H2SO4", 24.5, 1.2),
                              ("phosphoric acid", "H3PO4", 49, 1.3), ("phosphoric acid", "H3PO4", 85, 1.7), ("sulphuric acid", "H2SO4", 93, 1.83), ("nitric acid", "HNO3", 31.5, 1.2),
                              ("sodium hydroxide solution", "NaOH", 40, 1.43), ("sodium hydroxide solution", "NaOH", 20, 1.22), ("hydrochloric acid", "HCl", 20, 1.1)])
    M = sig(10 * pc * d / mass(fa), 3)
    return Q(f"A sample of {acid} contains {nf(pc)}% {show(fa)} by mass and has a density of {nf(d)} g/mL. Find its molarity. (Molar mass of {show(fa)} = {nf(mass(fa))} g/mol.)",
             M, "M", [sig(10 * pc / mass(fa), 3), sig(pc * d / mass(fa), 3), sig(10 * pc * d / mass(fa) * 2, 3)],
             f"1 L of the solution weighs {nf(1000 * d)} g and contains {nf(10 * pc * d)} g of {show(fa)}. Molarity = {nf(10 * pc * d)}/{nf(mass(fa))} {eqs(M)} {nf(M)} M.")


SALTS = [("NaCl", 2), ("KCl", 2), ("CaCl₂", 3), ("Na₂SO₄", 3), ("K₂SO₄", 3), ("AlCl₃", 4), ("K₄[Fe(CN)₆]", 5), ("MgSO₄", 2), ("BaCl₂", 3), ("K₃[Fe(CN)₆]", 4), ("Al₂(SO₄)₃", 5),
         ("KNO₃", 2), ("MgCl₂", 3), ("Ca(NO₃)₂", 3), ("FeCl₃", 4)]


@family(Ch, C, "Solutions", "Colligative properties", "medium", n=1500)
def c12_colligative(r):
    t = r.int(1, 8)
    if t <= 2:
        solvent, Kb, Kf = r.pick([("water", 0.52, 1.86), ("benzene", 2.53, 5.12), ("acetic acid", 3.07, 3.9), ("chloroform", 3.63, 4.7), ("ethanol", 1.2, 1.99)])
        k, w = r.pick([0.05, 0.1, 0.2, 0.25, 0.5, 1]), r.pick([100, 200, 250, 500, 1000])
        m = k / (w / 1000)
        K, word, sym = (Kb, "elevation in the boiling point", "ΔTb = Kb × m") if t == 1 else (Kf, "depression in the freezing point", "ΔTf = Kf × m")
        d = sig(K * m, 3)
        return Q(f"{nf(k)} mol of a non-volatile, non-electrolyte solute is dissolved in {w} g of {solvent}. Find the {word}. "
                 f"({'Kb' if t == 1 else 'Kf'} for {solvent} = {nf(K)} K kg/mol.)", d, "K", [sig(K * k, 3), sig(K * m * 2, 3), sig(K * m / 2, 3)],
                 f"Molality = {nf(k)}/{nf(w / 1000)} = {nf(m)} mol/kg. {sym} = {nf(K)} × {nf(m)} {eqs(d)} {nf(d)} K.")
    if t == 3:
        M2, w2, w1 = r.pick([62, 93, 124, 186, 372, 60, 31, 46.5, 155, 248, 310]), r.pick([1, 2, 2.5, 3.1, 4, 5, 6.2, 9.3, 10, 12.4, 18.6]), r.pick([50, 100, 200, 250, 500, 1000])
        dT = 1.86 * w2 * 1000 / (M2 * w1)
        need(abs(dT * 1000 - round(dT * 1000)) < 1e-7 and 0.05 <= dT <= 5)
        return Q(f"{nf(w2)} g of a non-volatile solute dissolved in {w1} g of water lowers the freezing point by {nf(dT)} K. Find the molar mass of the solute. "
                 "(Kf for water = 1.86 K kg/mol.)", M2, "g/mol", [M2 * 2, M2 / 2, M2 + 18],
                 f"M = (Kf × w₂ × 1000)/(ΔTf × w₁) = (1.86 × {nf(w2)} × 1000)/({nf(dT)} × {w1}) = {nf(M2)} g/mol.")
    if t == 4:
        p0, k, j = r.pick([20, 23.8, 25, 30, 31.8, 40, 50, 55, 60, 80, 100, 120, 760]), r.pick([1, 2, 3, 4, 5]), r.pick([9, 18, 19, 20, 24, 45, 46, 48, 95, 96, 99])
        p = F(int(p0 * 10), 10) * F(j, j + k)
        need(p.denominator in (1, 2, 4, 5, 10, 20, 25, 50))
        return Q(f"The vapour pressure of pure water at a certain temperature is {nf(p0)} mm Hg. Find the vapour pressure of a solution containing {k} mol of a "
                 f"non-volatile solute in {j} mol of water at this temperature.", p, "mm Hg", [F(int(p0 * 10), 10) * F(k, j + k), F(int(p0 * 10), 10) - k, p / 2],
                 f"By Raoult's law p = p° × x(water) = {nf(p0)} × {j}/({j} + {k}) = {nf(p)} mm Hg.")
    if t == 5:
        xa, pa, pb = r.pick([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8]), r.int(100, 800, 20), r.int(50, 600, 10)
        need(pa != pb)
        p = xa * pa + (1 - xa) * pb
        A, B = r.pick([("benzene", "toluene"), ("hexane", "heptane"), ("chloroform", "dichloromethane"), ("liquid A", "liquid B"), ("ethanol", "methanol")])
        return Q(f"At a certain temperature the vapour pressures of pure {A} and pure {B} are {pa} mm Hg and {pb} mm Hg. Find the total vapour pressure of an ideal "
                 f"solution in which the mole fraction of {A} is {nf(xa)}.", p, "mm Hg", [xa * pb + (1 - xa) * pa, (pa + pb) / 2 if xa != 0.5 else pa + pb, xa * pa],
                 f"p = x(A)p°(A) + x(B)p°(B) = {nf(xa)} × {pa} + {nf(1 - xa)} × {pb} = {nf(p)} mm Hg.")
    if t == 6:
        Cm, T = r.pick([0.01, 0.02, 0.05, 0.1, 0.2, 0.25, 0.5, 1]), r.pick([273, 290, 298, 300, 310, 320])
        pi_ = sig(Cm * 0.0821 * T, 3)
        return Q(f"Find the osmotic pressure of a {nf(Cm)} M solution of a non-electrolyte at {T} K. (R = 0.0821 L atm/K mol.)", pi_, "atm",
                 [sig(Cm * 8.314 * T / 100, 3), sig(Cm * 0.0821 * T * 2, 3), sig(Cm * 0.0821 * (T - 273 or 27), 3)], f"π = CRT = {nf(Cm)} × 0.0821 × {T} {eqs(pi_)} {nf(pi_)} atm.")
    if t == 7:
        salt, i = r.pick(SALTS)
        m = r.pick([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
        d = sig(i * 1.86 * m, 3)
        if r.chance(0.3):
            return Q(f"What is the van't Hoff factor of {salt} in a dilute aqueous solution, assuming complete dissociation?", i, "", [i + 1, i - 1, 1, i + 2],
                     f"One formula unit of {salt} gives {i} ions in solution, so i = {i}.")
        return Q(f"Find the depression in the freezing point of a {nf(m)} molal aqueous solution of {salt}, assuming complete dissociation. (Kf for water = 1.86 K kg/mol.)",
                 d, "K", [sig(1.86 * m, 3), sig((i + 1) * 1.86 * m, 3), sig(i * 1.86 * m / 2, 3)],
                 f"{salt} gives {i} ions, so i = {i}. ΔTf = i × Kf × m = {i} × 1.86 × {nf(m)} {eqs(d)} {nf(d)} K.")
    n, a = r.pick([2, 3, 4]), r.pick([0.1, 0.2, 0.25, 0.4, 0.5, 0.6, 0.75, 0.8, 0.9])
    i = 1 + (n - 1) * a
    kind = {2: "an electrolyte AB", 3: "an electrolyte AB₂", 4: "an electrolyte AB₃"}[n]
    if r.chance():
        return Q(f"The van't Hoff factor of {kind} in a certain solution is {nf(i)}. Find its degree of dissociation.", a, "", [i - 1 if n != 2 else a / 2, a + 0.1 if a < 0.9 else 0.45, (i - 1) / n],
                 f"α = (i − 1)/(n − 1) = ({nf(i)} − 1)/({n} − 1) = {nf(a)}.")
    return Q(f"{kind.capitalize()} is {nf(a * 100)}% dissociated in a certain solution. Find its van't Hoff factor.", i, "", [1 + a, n * a, i + 1],
             f"i = 1 + (n − 1)α = 1 + ({n} − 1) × {nf(a)} = {nf(i)}.")


# ----------------------------------------------------------------------------- electrochemistry
ELECTRODES = [("Zn", 2, -0.76), ("Cu", 2, 0.34), ("Ag", 1, 0.80), ("Fe", 2, -0.44), ("Ni", 2, -0.25), ("Mg", 2, -2.37), ("Al", 3, -1.66), ("Pb", 2, -0.13), ("Sn", 2, -0.14),
              ("Cd", 2, -0.40), ("Cr", 3, -0.74), ("Au", 3, 1.40), ("Co", 2, -0.28), ("Mn", 2, -1.18)]


def ion_(m, z):
    return m + ("" if z == 1 else sup(z)) + "⁺"


@family(Ch, C, "Electrochemistry", "Cell potential, Nernst equation and free energy", "medium", n=600)
def c12_cell(r):
    (a, za, Ea), (c, zc, Ec) = r.some(ELECTRODES, 2)
    if Ea > Ec:
        (a, za, Ea), (c, zc, Ec) = (c, zc, Ec), (a, za, Ea)
    E0 = round(Ec - Ea, 2)
    n = za * zc // math.gcd(za, zc)
    cell = f"{a} | {ion_(a, za)} || {ion_(c, zc)} | {c}"
    data = f"(E°({ion_(a, za)}/{a}) = {nf(Ea)} V; E°({ion_(c, zc)}/{c}) = {'+' if Ec > 0 else ''}{nf(Ec)} V.)"
    t = r.int(1, 3)
    if t == 1:
        return Q(f"Calculate the standard emf of the cell {cell}. {data}", E0, "V", [round(Ec + Ea, 2), round(Ea - Ec, 2), round(E0 / 2, 2)],
                 f"E°(cell) = E°(cathode) − E°(anode) = {nf(Ec)} − ({nf(Ea)}) = {nf(E0)} V.")
    if t == 2:
        dG = sig(-n * 96500 * E0 / 1000, 4)
        return Q(f"The standard emf of the cell {cell} is {nf(E0)} V. Find the standard Gibbs energy change of the cell reaction. (F = 96500 C/mol.)", dG, "kJ",
                 [sig(-96500 * E0 / 1000, 4) if n > 1 else sig(-2 * 96500 * E0 / 1000, 4), -float(dG), sig(-n * 96500 * E0 / 100, 4)],
                 f"{n} mol of electrons {'is' if n == 1 else 'are'} transferred in the cell reaction. ΔG° = −nFE° = −{n} × 96500 × {nf(E0)} J {eqs(dG)} {nf(dG)} kJ.")
    ka, kc = r.int(0, 3), r.int(0, 3)
    logQ = -ka * (n // za) + kc * (n // zc)
    need(ka != kc or ka)
    E = round(E0 - 0.059 * logQ / n, 4)
    need(logQ != 0 and abs(E * 1000 - round(E * 1000)) < 1e-6)
    ca, cc = f"10{sup(-ka)} M" if ka else "1 M", f"10{sup(-kc)} M" if kc else "1 M"
    return Q(f"For the cell {cell}, E° = {nf(E0)} V. Find the emf of the cell at 298 K when [{ion_(a, za)}] = {ca} and [{ion_(c, zc)}] = {cc}. (Take 2.303RT/F = 0.059 V.)",
             E, "V", [round(E0 + 0.059 * logQ / n, 4), round(E0 - 0.059 * logQ, 4), E0],
             f"E = E° − (0.059/{n}) log Q, where log Q = {nf(logQ)}. So E = {nf(E0)} − (0.059/{n}) × ({nf(logQ)}) = {nf(E)} V.")


METALS = [("copper", "Cu", 63.5, 2, "copper sulphate"), ("silver", "Ag", 108, 1, "silver nitrate"), ("aluminium", "Al", 27, 3, "molten aluminium oxide"),
          ("zinc", "Zn", 65, 2, "zinc sulphate"), ("nickel", "Ni", 59, 2, "nickel sulphate"), ("gold", "Au", 197, 3, "gold(III) chloride"),
          ("magnesium", "Mg", 24, 2, "molten magnesium chloride"), ("sodium", "Na", 23, 1, "molten sodium chloride"), ("calcium", "Ca", 40, 2, "molten calcium chloride"),
          ("iron", "Fe", 56, 2, "iron(II) sulphate"), ("chromium", "Cr", 52, 3, "chromium(III) sulphate")]
CHARGE = [(9.65, 100), (9.65, 200), (9.65, 500), (9.65, 1000), (9.65, 2000), (1.93, 500), (1.93, 1000), (1.93, 5000), (0.965, 1000), (0.965, 2000), (4.825, 2000), (4.825, 1000),
          (19.3, 500), (19.3, 1000), (2, 965), (5, 965), (10, 965), (2.5, 1930), (5, 1930), (1, 9650), (0.5, 9650), (2, 4825), (4, 4825), (3.86, 2500), (3.86, 5000)]
REDN = [("1 mol of Al³⁺ to Al", 3), ("1 mol of Cu²⁺ to Cu", 2), ("1 mol of MnO₄⁻ to Mn²⁺", 5), ("1 mol of Cr₂O₇²⁻ to Cr³⁺", 6), ("1 mol of Ag⁺ to Ag", 1), ("1 mol of Ca²⁺ to Ca", 2),
        ("1 mol of Fe³⁺ to Fe²⁺", 1), ("1 mol of Fe³⁺ to Fe", 3), ("1 mol of Zn²⁺ to Zn", 2), ("1 mol of H₂O to H₂", 2), ("1 mol of MnO₄⁻ to MnO₂", 3), ("1 mol of Sn⁴⁺ to Sn²⁺", 2),
        ("1 mol of Au³⁺ to Au", 3), ("1 mol of NO₃⁻ to NO", 3), ("1 mol of Na⁺ to Na", 1), ("1 mol of Mg²⁺ to Mg", 2)]
KOHL = [("CH₃COOH", "CH₃COONa", 91.0, "HCl", 426.2, "NaCl", 126.5), ("NH₄OH", "NH₄Cl", 149.7, "NaOH", 248.1, "NaCl", 126.5), ("HCOOH", "HCOONa", 104.9, "HCl", 426.2, "NaCl", 126.5),
        ("C₆H₅COOH", "C₆H₅COONa", 82.4, "HCl", 426.2, "NaCl", 126.5), ("CH₃COOH", "CH₃COOK", 114.4, "HCl", 426.2, "KCl", 149.9), ("NH₄OH", "NH₄NO₃", 145.0, "KOH", 271.5, "KNO₃", 145.0)]


@family(Ch, C, "Electrochemistry", "Electrolysis and conductance", "medium", n=1400)
def c12_faraday(r):
    t = r.int(1, 6)
    if t == 1:
        metal, sym, M, z, salt = r.pick(METALS)
        I, tm_ = r.pick(CHARGE)
        m = sig(I * tm_ / 96500 * M / z, 4)
        return Q(f"A current of {nf(I)} A is passed through {salt} for {tm_} s. Find the mass of {metal} deposited at the cathode. ({sym} = {nf(M)}; F = 96500 C/mol.)",
                 m, "g", [sig(I * tm_ / 96500 * M, 4) if z > 1 else sig(I * tm_ / 96500 * M / 2, 4), sig(I * tm_ / 96500 * M / z * 2, 4), sig(I * tm_ / 96500, 4)],
                 f"Charge passed = {nf(I)} × {tm_} = {nf(I * tm_)} C = {nf(I * tm_ / 96500)} F. Mass deposited = {nf(I * tm_ / 96500)} × {nf(M)}/{z} {eqs(m)} {nf(m)} g.")
    if t == 2:
        metal, sym, M, z, salt = r.pick(METALS)
        k = r.pick([0.1, 0.2, 0.25, 0.5, 1, 2])
        return Q(f"How many faradays of electricity are needed to deposit {nf(k * M)} g of {metal} from {salt}? ({sym} = {nf(M)}.)", k * z, "F", [k, k * z * 2, k / z if z > 1 else k * 3],
                 f"{nf(k * M)} g of {metal} = {nf(k)} mol. Each mole needs {z} F, so {nf(k)} × {z} = {nf(k * z)} F is needed.")
    if t == 3:
        kap, c = r.pick([1.06, 1.29, 1.41, 2.48, 2.76, 0.141, 0.248, 1.2, 2.5, 4, 5.5, 7.9, 0.5, 0.8]), r.pick([0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1])
        L = sig(kap * 1e-3 * 1000 / c, 4)
        return Q(f"The conductivity of a {nf(c)} M solution of an electrolyte is {nf(kap)} × 10⁻³ S/cm. Find its molar conductivity.", L, "S cm²/mol",
                 [sig(kap * 1e-3 / c, 4), sig(kap * 1000 / c, 4), sig(kap * c * 1000, 4)], f"Λm = (κ × 1000)/c = ({nf(kap)} × 10⁻³ × 1000)/{nf(c)} {eqs(L)} {nf(L)} S cm²/mol.")
    if t == 4:
        weak, s1, a, s2, b, s3, c = r.pick(KOHL)
        v = round(a + b - c, 1)
        return Q(f"The limiting molar conductivities of {s1}, {s2} and {s3} are {nf(a)}, {nf(b)} and {nf(c)} S cm²/mol respectively. Find the limiting molar conductivity of {weak}.",
                 v, "S cm²/mol", [round(a + b + c, 1), round(a - b + c, 1), round(b + c - a, 1)],
                 f"By Kohlrausch's law Λ°({weak}) = Λ°({s1}) + Λ°({s2}) − Λ°({s3}) = {nf(a)} + {nf(b)} − {nf(c)} = {nf(v)} S cm²/mol.")
    if t == 5:
        L0, a = r.pick([390.5, 271.3, 404.5, 382, 400, 250, 300, 350]), r.pick([0.01, 0.02, 0.04, 0.05, 0.08, 0.1, 0.12, 0.2, 0.25])
        Lm = round(L0 * a, 3)
        return Q(f"The molar conductivity of a weak electrolyte at a certain concentration is {nf(Lm)} S cm²/mol and its limiting molar conductivity is {nf(L0)} S cm²/mol. "
                 "Find its degree of dissociation at this concentration.", a, "", [1 - a, a * 10 if a <= 0.05 else a / 10, a / 2], f"α = Λm/Λ°m = {nf(Lm)}/{nf(L0)} = {nf(a)}.")
    what, z = r.pick(REDN)
    k = r.pick([1, 1, 2, 0.5, 0.1, 0.2])
    what2 = what if k == 1 else what.replace("1 mol", f"{nf(k)} mol")
    return Q(f"How much charge is required to reduce {what2}? (F = 96500 C/mol.)", k * z * 96500, "C", [k * 96500, k * z * 96500 * 2, k * (z + 1) * 96500],
             f"Each mole needs {z} mol of electrons. Charge = {nf(k)} × {z} × 96500 = {nf(k * z * 96500)} C.")


# ----------------------------------------------------------------------------- chemical kinetics
RXNS = [("N₂ + 3H₂ → 2NH₃", [("N₂", 1), ("H₂", 3)], [("NH₃", 2)]), ("2N₂O₅ → 4NO₂ + O₂", [("N₂O₅", 2)], [("NO₂", 4), ("O₂", 1)]), ("2NO + O₂ → 2NO₂", [("NO", 2), ("O₂", 1)], [("NO₂", 2)]),
        ("4NH₃ + 5O₂ → 4NO + 6H₂O", [("NH₃", 4), ("O₂", 5)], [("NO", 4), ("H₂O", 6)]), ("2HI → H₂ + I₂", [("HI", 2)], [("H₂", 1), ("I₂", 1)]),
        ("2SO₂ + O₂ → 2SO₃", [("SO₂", 2), ("O₂", 1)], [("SO₃", 2)]), ("2H₂O₂ → 2H₂O + O₂", [("H₂O₂", 2)], [("H₂O", 2), ("O₂", 1)]), ("2NOCl → 2NO + Cl₂", [("NOCl", 2)], [("NO", 2), ("Cl₂", 1)]),
        ("2O₃ → 3O₂", [("O₃", 2)], [("O₂", 3)]), ("5Br⁻ + BrO₃⁻ + 6H⁺ → 3Br₂ + 3H₂O", [("Br⁻", 5), ("BrO₃⁻", 1)], [("Br₂", 3)])]
EXP = {0: "", 1: "", 2: "²", 3: "³"}


@family(Ch, C, "Chemical Kinetics", "Rate of reaction and rate law", "medium", n=1200)
def c12_rate(r):
    t = r.int(1, 5)
    if t == 1:
        x, y = r.int(0, 2), r.int(0, 2)
        need(x + y >= 1)
        fa, fb = r.pick([(2, "doubled"), (3, "trebled"), (4, "made four times"), (F(1, 2), "halved")]), r.pick([(2, "doubled"), (3, "trebled"), (4, "made four times"), (F(1, 2), "halved")])
        law = "rate = k" + (f"[A]{EXP[x]}" if x else "") + (f"[B]{EXP[y]}" if y else "")
        v = F(fa[0]) ** x * F(fb[0]) ** y
        return Q(f"The rate law of a reaction is {law}. By what factor does the rate change when the concentration of A is {fa[1]} and that of B is {fb[1]}?",
                 fr(v), "", [fr(F(fa[0]) * F(fb[0])) if F(fa[0]) * F(fb[0]) != v else fr(v * 2), fr(F(fa[0]) ** y * F(fb[0]) ** x) if x != y else fr(v * 4), fr(v + 1), fr(v * 3)],
                 f"New rate/old rate = ({fr(fa[0])}){EXP[x] if x > 1 else ''}{'' if x else '⁰'} × ({fr(fb[0])}){EXP[y] if y > 1 else ''}{'' if y else '⁰'} = {fr(v)}. " + ("The rate does not change (factor 1)." if v == 1 else f"The rate becomes {fr(v)} times."))
    if t == 2:
        x, y = r.pick([F(1, 2), 1, F(3, 2), 2, 0]), r.pick([F(1, 2), 1, F(3, 2), 2, F(-1)])
        need(x + y > 0)
        px = "" if x == 0 else "[A]" if x == 1 else f"[A]^{'(' + fr(x) + ')' if x.denominator > 1 else fr(x)}" if isinstance(x, F) and x.denominator > 1 else f"[A]{EXP[int(x)]}"
        py = "[B]" if y == 1 else f"[B]^({fr(y)})" if F(y).denominator > 1 or y < 0 else f"[B]{EXP[int(y)]}"
        return Q(f"The rate law of a reaction is rate = k{px}{py}. Find the overall order of the reaction.", fr(F(x) + F(y)), "",
                 [fr(F(x) + F(y) + 1), fr(F(x) * F(y)) if F(x) * F(y) != F(x) + F(y) else fr(F(x) + F(y) + 2), fr(abs(F(x) - F(y))) if abs(F(x) - F(y)) != F(x) + F(y) else "0", fr(F(x) + F(y) + F(1, 2))],
                 f"Overall order = sum of the powers of the concentration terms = {fr(x)} + ({fr(y)}) = {fr(F(x) + F(y))}.")
    if t == 3:
        c1, dc, tm_ = r.pick([0.2, 0.4, 0.5, 0.8, 1, 1.2, 2]), r.pick([0.05, 0.1, 0.2, 0.25, 0.4]), r.pick([5, 10, 20, 25, 40, 50, 100, 200])
        need(dc < c1)
        rate = dc / tm_
        return Q(f"In a reaction the concentration of a reactant falls from {nf(c1)} mol/L to {nf(c1 - dc)} mol/L in {tm_} s. Find the average rate of the reaction over this interval.",
                 rate, "mol/L s", [c1 / tm_, rate * 10, (c1 - dc) / tm_], f"Average rate = −Δ[R]/Δt = ({nf(c1)} − {nf(c1 - dc)})/{tm_} = {nf(rate)} mol/L s.")
    if t == 4:
        eq, reac, prod = r.pick(RXNS)
        (s1, c1), (s2, c2) = r.some(reac + prod, 2)
        rt = r.pick([1, 1.2, 1.5, 2, 2.4, 3, 3.6, 4, 4.8, 6]) * 1e-4 * r.pick([1, 10, 100])
        v = rt * c2 / c1
        w1 = "disappearance" if (s1, c1) in reac else "formation"
        w2 = "disappearance" if (s2, c2) in reac else "formation"
        return Q(f"For the reaction {eq}, the rate of {w1} of {s1} is {nf(rt)} mol/L s. Find the rate of {w2} of {s2}.", sig(v, 3), "mol/L s",
                 [sig(rt * c1 / c2, 3) if c1 != c2 else sig(v * 2, 3), sig(rt, 3) if c1 != c2 else sig(v / 2, 3), sig(v * 3, 3)],
                 f"The rates are in the ratio of the coefficients in the equation: rate for {s2} = {nf(rt)} × {c2}/{c1} = {nf(sig(v, 3))} mol/L s.")
    kk, c = r.pick([0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 2, 5]), r.pick([0.1, 0.2, 0.25, 0.4, 0.5, 1, 2])
    order = r.pick([1, 2])
    rate = kk * c ** order
    unit = "per second" if order == 1 else "L/mol s"
    return Q(f"A reaction is of {'first' if order == 1 else 'second'} order in a reactant A, with a rate constant of {nf(kk)} {unit}. Find the rate of the reaction when [A] = {nf(c)} mol/L.",
             rate, "mol/L s", [kk * c ** (3 - order), kk / c, rate * 2], f"rate = k[A]{EXP[order]} = {nf(kk)} × ({nf(c)}){EXP[order]} = {nf(rate)} mol/L s.")


@family(Ch, C, "Chemical Kinetics", "Half-life and the effect of temperature", "medium", n=900)
def c12_halflife(r):
    t = r.int(1, 5)
    T, unit = r.pick([10, 20, 30, 50, 100, 200, 500, 1000, 15, 25, 40, 60]), r.pick(["s", "min", "h"])
    if t == 1:
        k = sig(0.693 / T, 3)
        if r.chance():
            return Q(f"The rate constant of a first-order reaction is {nf(k)} per {unit}. Find its half-life.", T, unit, [T * 2, T / 2, T * 0.693],
                     f"t½ = 0.693/k = 0.693/({nf(k)}) = {T} {unit}.")
        return Q(f"The half-life of a first-order reaction is {T} {unit}. Find its rate constant.", k, f"per {unit}", [float(k) * 2, sig(1 / T, 3), sig(T / 0.693 / 1000, 3)],
                 f"k = 0.693/t½ = 0.693/{T} {eqs(k)} {nf(k)} per {unit}.")
    if t == 2:
        pc, n = r.pick([(75, 2), (87.5, 3), (93.75, 4), (50, 1), (96.875, 5)])
        return Q(f"The half-life of a first-order reaction is {T} {unit}. How long does it take for {nf(pc)}% of the reactant to be used up?", T * n, unit, [T * pc / 50, T * (n + 1), T * n / 2],
                 f"After {n} half-{'life' if n == 1 else 'lives'} the fraction left is (1/2){sup(n)} = {fr(F(1, 2 ** n))}, i.e. {nf(pc)}% has reacted. Time = {n} × {T} = {T * n} {unit}.")
    if t == 3:
        c0, n = r.pick([0.4, 0.8, 1, 1.6, 2, 3.2, 4, 0.16, 0.32, 0.64]), r.int(1, 5)
        left = c0 / 2 ** n
        return Q(f"A first-order reaction has a half-life of {T} {unit}. If the initial concentration of the reactant is {nf(c0)} M, find its concentration after {T * n} {unit}.",
                 left, "M", [c0 / (2 * n) if n > 1 else c0 / 4, c0 - left, left / 2], f"{T * n} {unit} is {n} half-{'life' if n == 1 else 'lives'}, so the concentration = {nf(c0)}/2{sup(n)} = {nf(left)} M.")
    if t == 4:
        c0, k = r.pick([0.1, 0.2, 0.4, 0.5, 1, 2]), r.pick([0.001, 0.002, 0.005, 0.01, 0.02, 0.05])
        if r.chance():
            return Q(f"A zero-order reaction has a rate constant of {nf(k)} mol/L s. Find its half-life when the initial concentration of the reactant is {nf(c0)} mol/L.",
                     c0 / (2 * k), "s", [c0 / k, 0.693 / k, c0 / (4 * k)], f"For a zero-order reaction t½ = [A]₀/2k = {nf(c0)}/(2 × {nf(k)}) = {nf(c0 / (2 * k))} s.")
        return Q(f"A zero-order reaction has a rate constant of {nf(k)} mol/L s. How long does it take for the reaction to go to completion if the initial concentration "
                 f"of the reactant is {nf(c0)} mol/L?", c0 / k, "s", [c0 / (2 * k), c0 * k * 1e4, 2 * c0 / k], f"For a zero-order reaction the time for completion = [A]₀/k = {nf(c0)}/{nf(k)} = {nf(c0 / k)} s.")
    g, t1, steps = r.pick([2, 2, 3]), r.pick([10, 20, 25, 27, 30, 35]), r.int(2, 6)
    return Q(f"The rate of a reaction becomes {g} times for every 10 °C rise in temperature. By what factor does the rate increase when the temperature is raised from "
             f"{t1} °C to {t1 + 10 * steps} °C?", g ** steps, "", [g * steps, g ** (steps - 1), g ** (steps + 1)],
             f"The temperature rises by {10 * steps} °C, i.e. {steps} steps of 10 °C. The rate becomes {g}{sup(steps)} = {g ** steps} times.")


# ----------------------------------------------------------------------------- d- and f-block, coordination compounds
DIONS = [("Sc", 21, 3), ("Ti", 22, 3), ("Ti", 22, 4), ("Ti", 22, 2), ("V", 23, 3), ("V", 23, 2), ("Cr", 24, 3), ("Cr", 24, 2), ("Mn", 25, 2), ("Mn", 25, 3), ("Mn", 25, 4), ("Fe", 26, 2),
         ("Fe", 26, 3), ("Co", 27, 2), ("Co", 27, 3), ("Ni", 28, 2), ("Cu", 29, 2), ("Cu", 29, 1), ("Zn", 30, 2), ("V", 23, 4)]
LN = [("Ce", 58), ("Pr", 59), ("Nd", 60), ("Pm", 61), ("Sm", 62), ("Eu", 63), ("Gd", 64), ("Tb", 65), ("Dy", 66), ("Ho", 67), ("Er", 68), ("Tm", 69), ("Yb", 70), ("Lu", 71)]


@family(Ch, C, "The d- and f-Block Elements", "Electronic configuration and magnetic moment of ions", "medium", n=150)
def c12_dblock(r):
    t = r.int(1, 4)
    if t == 4:
        sym, Z = r.pick(LN)
        f = Z - 57
        un = f if f <= 7 else 14 - f
        if r.chance():
            return Q(f"How many 4f electrons are there in the {sym}³⁺ ion? (Atomic number of {sym} = {Z}.)", f, "", [f + 1, f - 1 if f > 1 else 3, f + 2, 14 - f if 14 - f != f else 0],
                     f"{sym}³⁺ has {Z} − 3 = {Z - 3} electrons: the xenon core of 54 and {f} electrons in the 4f subshell.")
        return Q(f"How many unpaired electrons are there in the {sym}³⁺ ion? (Atomic number of {sym} = {Z}.)", un, "", [f if f != un else un + 1, un + 2, 7 if un != 7 else 0, abs(un - 1) if un != 1 else 3],
                 f"{sym}³⁺ has the configuration [Xe] 4f{sup(f)}. With seven 4f orbitals this leaves {un} unpaired electron{'' if un == 1 else 's'}.")
    sym, Z, q = r.pick(DIONS)
    d = Z - 18 - q
    un = d if d <= 5 else 10 - d
    name = sym + ("" if q == 1 else sup(q)) + "⁺"
    if t == 1:
        return Q(f"How many unpaired electrons are there in the {name} ion? (Atomic number of {sym} = {Z}.)", un, "", [d if d != un else un + 1, un + 2, 5 - un if 5 - un != un else 6, un + 1 if d == un else abs(un - 1)],
                 f"{name} has the configuration [Ar] 3d{sup(d)}. With five 3d orbitals this leaves {un} unpaired electron{'' if un == 1 else 's'}.")
    if t == 2:
        return Q(f"How many 3d electrons are there in the {name} ion? (Atomic number of {sym} = {Z}.)", d, "", [d + 2, d + q, d - 1 if d else 2, d + 1],
                 f"{sym} is [Ar] 3d{sup(Z - 20) if Z not in (24, 29) else sup(Z - 19)} 4s{'²' if Z not in (24, 29) else '¹'}. The 4s electrons are lost first, so {name} is [Ar] 3d{sup(d)}: it has {d} electrons in the 3d subshell.")
    mu = sig(math.sqrt(un * (un + 2)), 3)
    return Q(f"Calculate the spin-only magnetic moment of the {name} ion. (Atomic number of {sym} = {Z}.)", f"{nf(mu)} BM" if un else "0 BM", "",
             [f"{nf(sig(math.sqrt(k * (k + 2)), 3))} BM" if k else "0 BM" for k in (0, 1, 2, 3, 4, 5) if k != un],
             f"{name} is [Ar] 3d{sup(d)} with n = {un} unpaired electron{'' if un == 1 else 's'}. μ = √[n(n + 2)] = √{un * (un + 2)} {'≈' if un else '='} {nf(mu) if un else '0'} BM.")


# (formula, metal, Z, [(ligand charge, how many, denticity)], charge on the complex ion, ions per formula unit or None, AgCl per mole or None, unpaired electrons or None)
COMPLEX = [("K₄[Fe(CN)₆]", "Fe", 26, [(-1, 6, 1)], -4, 5, None, 0), ("K₃[Fe(CN)₆]", "Fe", 26, [(-1, 6, 1)], -3, 4, None, 1), ("[Co(NH₃)₆]Cl₃", "Co", 27, [(0, 6, 1)], 3, 4, 3, 0),
           ("[Cu(NH₃)₄]SO₄", "Cu", 29, [(0, 4, 1)], 2, 2, None, 1), ("[Ni(CO)₄]", "Ni", 28, [(0, 4, 1)], 0, None, None, 0), ("[Fe(CO)₅]", "Fe", 26, [(0, 5, 1)], 0, None, None, 0),
           ("[Pt(NH₃)₂Cl₂]", "Pt", 78, [(0, 2, 1), (-1, 2, 1)], 0, None, 0, None), ("[Co(en)₃]Cl₃", "Co", 27, [(0, 3, 2)], 3, 4, 3, 0), ("K₂[PtCl₆]", "Pt", 78, [(-1, 6, 1)], -2, 3, None, None),
           ("[Cr(H₂O)₆]Cl₃", "Cr", 24, [(0, 6, 1)], 3, 4, 3, 3), ("[Ag(NH₃)₂]Cl", "Ag", 47, [(0, 2, 1)], 1, 2, 1, 0), ("K[Ag(CN)₂]", "Ag", 47, [(-1, 2, 1)], -1, 2, None, 0),
           ("[Co(en)₂Cl₂]Cl", "Co", 27, [(0, 2, 2), (-1, 2, 1)], 1, 2, 1, 0), ("K₃[Cr(C₂O₄)₃]", "Cr", 24, [(-2, 3, 2)], -3, 4, None, 3), ("[Zn(NH₃)₄]SO₄", "Zn", 30, [(0, 4, 1)], 2, 2, None, 0),
           ("K₂[NiCl₄]", "Ni", 28, [(-1, 4, 1)], -2, 3, None, 2), ("[Co(NH₃)₅Cl]Cl₂", "Co", 27, [(0, 5, 1), (-1, 1, 1)], 2, 3, 2, 0), ("[Pt(NH₃)₄]Cl₂", "Pt", 78, [(0, 4, 1)], 2, 3, 2, None),
           ("[Fe(H₂O)₆]SO₄", "Fe", 26, [(0, 6, 1)], 2, 2, None, 4), ("K₂[Ni(CN)₄]", "Ni", 28, [(-1, 4, 1)], -2, 3, None, 0), ("[Mn(H₂O)₆]SO₄", "Mn", 25, [(0, 6, 1)], 2, 2, None, 5),
           ("K₃[CoF₆]", "Co", 27, [(-1, 6, 1)], -3, 4, None, 4), ("[Cr(NH₃)₆]Cl₃", "Cr", 24, [(0, 6, 1)], 3, 4, 3, 3), ("[Co(NH₃)₄Cl₂]Cl", "Co", 27, [(0, 4, 1), (-1, 2, 1)], 1, 2, 1, 0),
           ("K₃[FeF₆]", "Fe", 26, [(-1, 6, 1)], -3, 4, None, 5), ("Na₃[Co(NO₂)₆]", "Co", 27, [(-1, 6, 1)], -3, 4, None, 0), ("[Co(NH₃)₃Cl₃]", "Co", 27, [(0, 3, 1), (-1, 3, 1)], 0, None, 0, 0),
           ("K₄[Mn(CN)₆]", "Mn", 25, [(-1, 6, 1)], -4, 5, None, 1), ("K₃[Mn(CN)₆]", "Mn", 25, [(-1, 6, 1)], -3, 4, None, 2), ("[Cr(H₂O)₅Cl]Cl₂", "Cr", 24, [(0, 5, 1), (-1, 1, 1)], 2, 3, 2, 3),
           ("[Cr(H₂O)₄Cl₂]Cl", "Cr", 24, [(0, 4, 1), (-1, 2, 1)], 1, 2, 1, 3), ("[Ni(NH₃)₆]Cl₂", "Ni", 28, [(0, 6, 1)], 2, 3, 2, 2), ("[Cu(H₂O)₄]SO₄", "Cu", 29, [(0, 4, 1)], 2, 2, None, 1),
           ("K₂[Zn(OH)₄]", "Zn", 30, [(-1, 4, 1)], -2, 3, None, 0), ("K₂[HgI₄]", "Hg", 80, [(-1, 4, 1)], -2, 3, None, 0), ("[Fe(H₂O)₆]Cl₃", "Fe", 26, [(0, 6, 1)], 3, 4, 3, 5),
           ("K₂[CoCl₄]", "Co", 27, [(-1, 4, 1)], -2, 3, None, 3), ("[Co(NH₃)₅(SO₄)]Br", "Co", 27, [(0, 5, 1), (-2, 1, 1)], 1, 2, None, 0), ("[Pt(NH₃)₆]Cl₄", "Pt", 78, [(0, 6, 1)], 4, 5, 4, None),
           ("[Co(NH₃)₅Br]SO₄", "Co", 27, [(0, 5, 1), (-1, 1, 1)], 2, 2, None, 0), ("K[Au(CN)₂]", "Au", 79, [(-1, 2, 1)], -1, 2, None, 0), ("[Ni(en)₃]Cl₂", "Ni", 28, [(0, 3, 2)], 2, 3, 2, 2)]


@family(Ch, C, "Coordination Compounds", "Oxidation state, coordination number and magnetic behaviour", "medium", n=260)
def c12_coord(r):
    f, metal, Z, ligs, q, ions, agcl, un = r.pick(COMPLEX)
    ox = q - sum(c * n for c, n, _ in ligs)
    cn = sum(n * d for _, n, d in ligs)
    t = r.int(1, 7)
    if t == 1:
        return Q(f"Find the oxidation state of the central metal atom in {f}.", ox_text(ox), "", [ox_text(ox + 1), ox_text(ox - 1) if ox > 0 else "+4", ox_text(ox + 2), ox_text(ox + 3)],
                 f"Let the oxidation state of {metal} be x. The complex ion carries a charge of {ox_text(q) if q else '0'} and the ligands contribute "
                 f"{ox_text(sum(c * n for c, n, _ in ligs)) if sum(c * n for c, n, _ in ligs) else '0'}, so x = {ox_text(ox)}.")
    if t == 2:
        return Q(f"What is the coordination number of the central metal atom in {f}?", cn, "", [cn + 2, cn - 2 if cn > 2 else 3, cn // 2 if cn > 2 else 1, sum(n for _, n, _ in ligs) + 1],
                 f"The number of donor atoms attached to {metal} is {cn}{' (each bidentate ligand supplies two)' if any(d == 2 for _, _, d in ligs) else ''}, so the coordination number is {cn}.")
    if t == 3:
        need(Z <= 30)
        ean = Z - ox + 2 * cn
        return Q(f"Find the effective atomic number (EAN) of the central metal atom in {f}. (Atomic number of {metal} = {Z}.)", ean, "", [ean + ox, ean - 2, Z + 2 * cn if ox else ean + 2, ean + 1],
                 f"Oxidation state of {metal} = {ox_text(ox)} and coordination number = {cn}. EAN = Z − oxidation state + 2 × coordination number = {Z} − ({ox_text(ox)}) + {2 * cn} = {ean}.")
    if t == 4:
        need(ions is not None)
        return Q(f"How many ions are produced in solution by one formula unit of {f}?", ions, "", [ions + 1, ions - 1, ions + 2, 1 if ions != 1 else 6],
                 f"Only the ions outside the square brackets separate in solution; the complex ion stays intact. So {f} gives {ions} ions.")
    if t == 5:
        need(agcl is not None)
        return Q(f"How many moles of AgCl are precipitated when excess silver nitrate solution is added to 1 mol of {f}?", agcl, "", [agcl + 1, agcl + 2, 4 if agcl != 4 else 6, agcl + 3],
                 f"Only the chloride ions outside the coordination sphere are precipitated. {f} has {agcl} such chloride ion{'s' if agcl != 1 else ''}, so {agcl} mol of AgCl is formed.")
    need(un is not None)
    if t == 6:
        return Q(f"How many unpaired electrons are there in the complex {f}?", un, "", [un + 1, un + 2, 5 if un != 5 else 3, un + 3],
                 f"{metal} is in the {ox_text(ox)} oxidation state here. Taking the field strength of the ligands into account, the complex has {un} unpaired electron{'s' if un != 1 else ''}.")
    mu = sig(math.sqrt(un * (un + 2)), 3)
    return Q(f"Find the spin-only magnetic moment of the complex {f}.", f"{nf(mu)} BM" if un else "0 BM", "",
             [f"{nf(sig(math.sqrt(k * (k + 2)), 3))} BM" if k else "0 BM" for k in (0, 1, 2, 3, 4, 5) if k != un],
             f"The complex has n = {un} unpaired electron{'s' if un != 1 else ''}. μ = √[n(n + 2)] = √{un * (un + 2)} {'≈' if un else '='} {nf(mu) if un else '0'} BM.")


PBLOCK = [("H3PO4", "P"), ("H3PO3", "P"), ("H3PO2", "P"), ("H4P2O7", "P"), ("H2SO4", "S"), ("H2SO3", "S"), ("H2S2O7", "S"), ("HClO4", "Cl"), ("HClO3", "Cl"), ("HClO2", "Cl"),
          ("HClO", "Cl"), ("HNO3", "N"), ("HNO2", "N"), ("XeF2", "Xe"), ("XeF4", "Xe"), ("XeF6", "Xe"), ("XeO3", "Xe"), ("XeOF4", "Xe"), ("PCl5", "P"), ("PCl3", "P"), ("SF6", "S"),
          ("SF4", "S"), ("IF7", "I"), ("BrF3", "Br"), ("N2O", "N"), ("NO", "N"), ("N2O3", "N"), ("NO2", "N"), ("N2O5", "N"), ("SO2", "S"), ("SO3", "S"), ("P4O6", "P"),
          ("P4O10", "P"), ("Cl2O7", "Cl"), ("I2O5", "I"), ("NH3", "N"), ("N2H4", "N"), ("H2S", "S"), ("IF5", "I"), ("BrF5", "Br"), ("XeO2F2", "Xe"), ("POCl3", "P"), ("SO2Cl2", "S")]
PNAME = {"P": "phosphorus", "S": "sulphur", "Cl": "chlorine", "N": "nitrogen", "Xe": "xenon", "I": "iodine", "Br": "bromine"}
PFACT = [("How many P–OH groups (ionisable hydrogen atoms) are there in a molecule of H₃PO₄?", 3, "All three hydrogen atoms of H₃PO₄ are attached to oxygen, so it is tribasic"),
         ("What is the basicity of phosphorous acid, H₃PO₃?", 2, "In H₃PO₃ two hydrogen atoms are attached to oxygen and one directly to phosphorus, so it is dibasic"),
         ("What is the basicity of hypophosphorous acid, H₃PO₂?", 1, "In H₃PO₂ only one hydrogen atom is attached to oxygen; the other two are attached directly to phosphorus, so it is monobasic"),
         ("How many lone pairs of electrons are there on the xenon atom in XeF₂?", 3, "Xenon has 8 valence electrons; two are used in bonding with fluorine, leaving 3 lone pairs"),
         ("How many lone pairs of electrons are there on the xenon atom in XeF₄?", 2, "Xenon has 8 valence electrons; four are used in bonding with fluorine, leaving 2 lone pairs"),
         ("How many lone pairs of electrons are there on the xenon atom in XeF₆?", 1, "Xenon has 8 valence electrons; six are used in bonding with fluorine, leaving 1 lone pair"),
         ("How many P–O–P bridges are there in a molecule of P₄O₁₀?", 6, "The four phosphorus atoms lie at the corners of a tetrahedron and each of its six edges carries a P–O–P bridge"),
         ("How many P–H bonds are there in a molecule of H₃PO₂?", 2, "In H₃PO₂ two hydrogen atoms are bonded directly to phosphorus"),
         ("How many P–H bonds are there in a molecule of H₃PO₃?", 1, "In H₃PO₃ one hydrogen atom is bonded directly to phosphorus"),
         ("How many S–S bonds are there in a ring molecule of rhombic sulphur, S₈?", 8, "The eight sulphur atoms form a puckered ring, each joined to two neighbours, giving 8 S–S bonds"),
         ("How many P–P bonds are there in a molecule of white phosphorus, P₄?", 6, "The four phosphorus atoms lie at the corners of a tetrahedron, which has 6 edges"),
         ("How many lone pairs of electrons are there on the central atom in ClF₃?", 2, "Chlorine has 7 valence electrons; three are used in bonding with fluorine, leaving 2 lone pairs"),
         ("How many lone pairs of electrons are there on the central atom in SF₄?", 1, "Sulphur has 6 valence electrons; four are used in bonding with fluorine, leaving 1 lone pair"),
         ("How many lone pairs of electrons are there on the central atom in BrF₅?", 1, "Bromine has 7 valence electrons; five are used in bonding with fluorine, leaving 1 lone pair")]


@family(Ch, C, "The p-Block Elements", "Oxidation states and structures of p-block compounds", "medium", n=120)
def c12_pblock(r):
    if r.chance(0.7):
        f, el = r.pick(PBLOCK)
        x = ox_number(f, 0, el)
        ask = r.pick([f"Find the oxidation state of {PNAME[el]} in {species(f, 0)}.", f"What is the oxidation number of {PNAME[el]} in {species(f, 0)}?"])
        return Q(ask, ox_text(x), "", [ox_text(c) for c in (x + 1, x - 1, x + 2, x - 2, x + 3)],
                 f"Taking hydrogen as +1, oxygen as −2 and the halogens bonded to {el} as −1, the sum of the oxidation numbers must be zero. This gives {el} = {ox_text(x)}.")
    q, n, why = r.pick(PFACT)
    return Q(q, n, "", [n + 1, n - 1 if n > 1 else 4, n + 2, n * 2], f"{why}. The answer is {n}.")


# ----------------------------------------------------------------------------- organic chapters: yields
ORG = {
    "Haloalkanes and Haloarenes": [
        ("ethanol", "C2H5OH", "chloroethane", "C2H5Cl", 1, "is treated with thionyl chloride"), ("ethene", "C2H4", "bromoethane", "C2H5Br", 1, "reacts with hydrogen bromide"),
        ("benzene", "C6H6", "chlorobenzene", "C6H5Cl", 1, "is chlorinated in the presence of anhydrous FeCl₃"), ("bromoethane", "C2H5Br", "ethanol", "C2H5OH", 1, "is boiled with aqueous potassium hydroxide"),
        ("chloromethane", "CH3Cl", "ethane", "C2H6", F(1, 2), "is treated with sodium in dry ether (Wurtz reaction)"), ("propene", "C3H6", "2-bromopropane", "C3H7Br", 1, "reacts with hydrogen bromide"),
        ("methane", "CH4", "tetrachloromethane", "CCl4", 1, "is chlorinated completely"), ("2-bromopropane", "C3H7Br", "propene", "C3H6", 1, "is heated with alcoholic potassium hydroxide"),
        ("bromobenzene", "C6H5Br", "biphenyl", "C12H10", F(1, 2), "is treated with sodium in dry ether (Fittig reaction)"), ("butan-1-ol", "C4H9OH", "1-bromobutane", "C4H9Br", 1, "is heated with hydrobromic acid"),
        ("benzene", "C6H6", "bromobenzene", "C6H5Br", 1, "is brominated in the presence of FeBr₃"), ("chloroethane", "C2H5Cl", "butane", "C4H10", F(1, 2), "is treated with sodium in dry ether (Wurtz reaction)")],
    "Alcohols, Phenols and Ethers": [
        ("ethene", "C2H4", "ethanol", "C2H5OH", 1, "is hydrated in the presence of an acid"), ("ethanol", "C2H5OH", "ethene", "C2H4", 1, "is dehydrated with concentrated sulphuric acid at 443 K"),
        ("ethanol", "C2H5OH", "ethoxyethane", "C4H10O", F(1, 2), "is heated with concentrated sulphuric acid at 413 K"), ("phenol", "C6H5OH", "2,4,6-tribromophenol", "C6H2Br3OH", 1, "is treated with bromine water"),
        ("glucose", "C6H12O6", "ethanol", "C2H5OH", 2, "is fermented by yeast"), ("propene", "C3H6", "propan-2-ol", "C3H7OH", 1, "is hydrated in the presence of an acid"),
        ("chlorobenzene", "C6H5Cl", "phenol", "C6H5OH", 1, "is converted into phenol by Dow's process"), ("phenol", "C6H5OH", "2,4,6-trinitrophenol", "C6H2(NO2)3OH", 1, "is nitrated with concentrated nitric acid"),
        ("sodium ethoxide", "C2H5ONa", "ethoxyethane", "C4H10O", 1, "reacts with bromoethane (Williamson synthesis)"), ("methanol", "CH3OH", "methoxymethane", "C2H6O", F(1, 2), "is dehydrated with concentrated sulphuric acid at 413 K"),
        ("ethanal", "CH3CHO", "ethanol", "C2H5OH", 1, "is reduced with sodium borohydride"), ("cumene", "C9H12", "phenol", "C6H5OH", 1, "is oxidised by air and the product is treated with dilute acid")],
    "Aldehydes, Ketones and Carboxylic Acids": [
        ("ethanol", "C2H5OH", "ethanal", "CH3CHO", 1, "is oxidised with PCC"), ("ethanal", "CH3CHO", "ethanoic acid", "CH3COOH", 1, "is oxidised"),
        ("ethanoic acid", "CH3COOH", "ethyl ethanoate", "CH3COOC2H5", 1, "is esterified with excess ethanol"), ("propan-2-ol", "C3H7OH", "propanone", "CH3COCH3", 1, "is oxidised"),
        ("toluene", "C6H5CH3", "benzoic acid", "C6H5COOH", 1, "is oxidised with alkaline potassium permanganate"), ("ethanoyl chloride", "CH3COCl", "ethanal", "CH3CHO", 1, "is reduced with hydrogen over Pd/BaSO₄ (Rosenmund reduction)"),
        ("benzene", "C6H6", "acetophenone", "C6H5COCH3", 1, "is acylated with ethanoyl chloride and anhydrous AlCl₃"), ("ethanenitrile", "CH3CN", "ethanoic acid", "CH3COOH", 1, "is hydrolysed completely"),
        ("benzaldehyde", "C6H5CHO", "benzoic acid", "C6H5COOH", 1, "is oxidised"), ("ethyne", "C2H2", "ethanal", "CH3CHO", 1, "is hydrated in the presence of Hg²⁺ and dilute sulphuric acid"),
        ("propanone", "CH3COCH3", "propan-2-ol", "C3H7OH", 1, "is reduced with sodium borohydride"), ("ethanoic acid", "CH3COOH", "ethanoic anhydride", "C4H6O3", F(1, 2), "is heated with P₂O₅")],
    "Amines": [
        ("nitrobenzene", "C6H5NO2", "aniline", "C6H5NH2", 1, "is reduced with tin and hydrochloric acid"), ("ethanamide", "CH3CONH2", "methanamine", "CH3NH2", 1, "undergoes the Hoffmann bromamide reaction"),
        ("aniline", "C6H5NH2", "benzenediazonium chloride", "C6H5N2Cl", 1, "is diazotised with nitrous acid at 273–278 K"), ("ethanenitrile", "CH3CN", "ethanamine", "C2H5NH2", 1, "is reduced with LiAlH₄"),
        ("aniline", "C6H5NH2", "acetanilide", "C6H5NHCOCH3", 1, "is acetylated with ethanoic anhydride"), ("aniline", "C6H5NH2", "2,4,6-tribromoaniline", "C6H2Br3NH2", 1, "is treated with bromine water"),
        ("chloroethane", "C2H5Cl", "ethanamine", "C2H5NH2", 1, "is heated with excess alcoholic ammonia"), ("benzamide", "C6H5CONH2", "aniline", "C6H5NH2", 1, "undergoes the Hoffmann bromamide reaction"),
        ("nitroethane", "C2H5NO2", "ethanamine", "C2H5NH2", 1, "is reduced"), ("propanamide", "C2H5CONH2", "ethanamine", "C2H5NH2", 1, "undergoes the Hoffmann bromamide reaction"),
        ("benzenediazonium chloride", "C6H5N2Cl", "chlorobenzene", "C6H5Cl", 1, "is warmed with Cu₂Cl₂ and HCl (Sandmeyer reaction)"), ("benzonitrile", "C6H5CN", "benzylamine", "C6H5CH2NH2", 1, "is reduced with LiAlH₄")]}


def organic(chapter, fname):
    def fn(r):
        a, fa, p, fp, ratio, how = r.pick(ORG[chapter])
        Ma, Mp = F(int(mass(fa) * 2), 2), F(int(mass(fp) * 2), 2)
        k, t = r.pick([F(1, 20), F(1, 10), F(1, 5), F(1, 4), F(1, 2), 1, 2]), r.int(1, 4)
        ma, theo = k * Ma, k * F(ratio) * Mp
        note = f"(Molar masses: {show(fa)} = {nf(Ma)}, {show(fp)} = {nf(Mp)} g/mol.)"
        rel = f"{'2 mol' if F(ratio) == F(1, 2) else '1 mol'} of {a} gives {'1 mol' if F(ratio) <= 1 else '2 mol'} of {p}"
        if t == 1:
            return Q(f"{a.capitalize()} {how} to give {p}. What is the greatest mass of {p} that can be obtained from {nf(ma)} g of {a}? {note}", theo, "g",
                     [k * Mp if F(ratio) != 1 else theo / 2, ma, theo * 2], f"{nf(ma)} g of {a} = {nf(k)} mol, and {rel}. Mass of {p} = {nf(k * F(ratio))} × {nf(Mp)} = {nf(theo)} g.")
        y = r.pick([40, 50, 60, 70, 75, 80, 90])
        actual = theo * y / 100
        if t == 2:
            dp2(actual)
            return Q(f"{a.capitalize()} {how} to give {p}. In an experiment {nf(ma)} g of {a} gave {nf(actual)} g of {p}. Find the percentage yield. {note}", y, "%",
                     [100 - y, F(actual * 100, ma) if F(actual * 100, ma) != y else y + 5, y / 2],
                     f"Theoretical yield = {nf(k * F(ratio))} mol × {nf(Mp)} g/mol = {nf(theo)} g. Percentage yield = ({nf(actual)}/{nf(theo)}) × 100 = {y}%.")
        if t == 3:
            dp2(actual)
            return Q(f"{a.capitalize()} {how} to give {p}. What mass of {p} is obtained from {nf(ma)} g of {a} if the yield is {y}%? {note}", actual, "g", [theo, theo * (100 - y) / 100, actual / 2],
                     f"Theoretical yield = {nf(k * F(ratio))} mol × {nf(Mp)} g/mol = {nf(theo)} g. With a {y}% yield, mass obtained = {nf(theo)} × {nf(F(y, 100))} = {nf(actual)} g.")
        return Q(f"{a.capitalize()} {how} to give {p}. What mass of {a} is needed to prepare {nf(theo)} g of {p}, assuming complete conversion? {note}", ma, "g", [theo, ma * 2, ma / 2],
                 f"{nf(theo)} g of {p} = {nf(k * F(ratio))} mol, and {rel}. So {nf(k)} mol of {a} is needed, i.e. {nf(k)} × {nf(Ma)} = {nf(ma)} g.")
    fn.__name__ = fname
    return family(Ch, C, chapter, "Yield of organic reactions", "medium", n=600)(fn)


c12_yield_halo = organic("Haloalkanes and Haloarenes", "c12_yield_halo")
c12_yield_alcohol = organic("Alcohols, Phenols and Ethers", "c12_yield_alcohol")
c12_yield_carbonyl = organic("Aldehydes, Ketones and Carboxylic Acids", "c12_yield_carbonyl")
c12_yield_amine = organic("Amines", "c12_yield_amine")


@family(Ch, C, "Biomolecules", "Counting in carbohydrates, proteins and nucleic acids", "easy", n=330)
def c12_biomolecules(r):
    t = r.int(1, 5)
    n = r.int(2, 60)
    if t == 1:
        return Q(f"How many peptide bonds are there in a straight-chain polypeptide made up of {n} amino acid units?", n - 1, "", [n, n + 1, 2 * n, n - 2 if n > 2 else 4],
                 f"Each peptide bond joins two neighbouring amino acids, so {n} amino acids are held together by {n} − 1 = {n - 1} peptide bonds.")
    if t == 2:
        return Q(f"How many molecules of water are eliminated when {n} amino acid molecules join to form a straight-chain polypeptide?", n - 1, "", [n, n + 1, 2 * n, n - 2 if n > 2 else 4],
                 f"One molecule of water is lost for every peptide bond formed. {n} amino acids form {n - 1} peptide bonds, so {n - 1} molecules of water are eliminated.")
    if t == 3:
        k = r.int(2, 12)
        M = 180 * k - 18 * (k - 1)
        return Q(f"{k} glucose units (C₆H₁₂O₆, molar mass 180 g/mol) join through glycosidic linkages to form a straight-chain carbohydrate. Find the molar mass of the product.",
                 M, "g/mol", [180 * k, 180 * k - 18 * k, M + 36], f"{k - 1} molecule{'s' if k > 2 else ''} of water {'are' if k > 2 else 'is'} lost in forming {k - 1} glycosidic linkage{'s' if k > 2 else ''}. "
                 f"Molar mass = {k} × 180 − {k - 1} × 18 = {M} g/mol.")
    if t == 4:
        k = r.int(2, 6)
        return Q(f"A monosaccharide has {k} chiral carbon atoms and no plane of symmetry. What is the greatest number of optical isomers it can have?", 2 ** k, "", [2 * k, k * k if k * k != 2 ** k else 12, 2 ** (k - 1), 2 ** (k + 1)],
                 f"A compound with n different chiral centres can have 2ⁿ optical isomers: 2{sup(k)} = {2 ** k}.")
    a = r.int(10, 40)
    base, other = r.pick([("adenine", "guanine"), ("thymine", "cytosine"), ("guanine", "adenine"), ("cytosine", "thymine")])
    return Q(f"In a sample of double-stranded DNA, {a}% of the bases are {base}. What percentage of the bases are {other}?", 50 - a, "%", [a, 100 - a, 100 - 2 * a],
             f"Adenine pairs with thymine and guanine with cytosine, so A = T and G = C. The two pairs together make 100%, so the percentage of {other} = 50 − {a} = {50 - a}%.")
