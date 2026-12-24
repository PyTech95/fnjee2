"""Atomic masses, formula arithmetic and small tables shared by the chemistry families."""
import re

AM = {"H": 1, "He": 4, "Li": 7, "Be": 9, "B": 11, "C": 12, "N": 14, "O": 16, "F": 19, "Ne": 20, "Na": 23, "Mg": 24, "Al": 27, "Si": 28, "P": 31,
      "S": 32, "Cl": 35.5, "Ar": 40, "K": 39, "Ca": 40, "Cr": 52, "Mn": 55, "Fe": 56, "Co": 59, "Ni": 59, "Cu": 63.5, "Zn": 65, "Br": 80, "Ag": 108,
      "I": 127, "Ba": 137, "Pt": 195, "Au": 197, "Pb": 207, "Xe": 131}
SUBS = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
NAMES = {"H": "hydrogen", "C": "carbon", "N": "nitrogen", "O": "oxygen", "Na": "sodium", "Mg": "magnesium", "Al": "aluminium", "S": "sulphur", "Cl": "chlorine",
         "K": "potassium", "Ca": "calcium", "Fe": "iron", "Cu": "copper", "Zn": "zinc", "Mn": "manganese", "Ag": "silver", "P": "phosphorus", "Br": "bromine"}
ELEMENTS = [(1, "H", "hydrogen", 1), (2, "He", "helium", 4), (3, "Li", "lithium", 7), (4, "Be", "beryllium", 9), (5, "B", "boron", 11), (6, "C", "carbon", 12),
            (7, "N", "nitrogen", 14), (8, "O", "oxygen", 16), (9, "F", "fluorine", 19), (10, "Ne", "neon", 20), (11, "Na", "sodium", 23), (12, "Mg", "magnesium", 24),
            (13, "Al", "aluminium", 27), (14, "Si", "silicon", 28), (15, "P", "phosphorus", 31), (16, "S", "sulphur", 32), (17, "Cl", "chlorine", 35),
            (18, "Ar", "argon", 40), (19, "K", "potassium", 39), (20, "Ca", "calcium", 40), (21, "Sc", "scandium", 45), (22, "Ti", "titanium", 48),
            (23, "V", "vanadium", 51), (24, "Cr", "chromium", 52), (25, "Mn", "manganese", 55), (26, "Fe", "iron", 56), (27, "Co", "cobalt", 59),
            (28, "Ni", "nickel", 59), (29, "Cu", "copper", 63), (30, "Zn", "zinc", 65), (31, "Ga", "gallium", 70), (32, "Ge", "germanium", 73),
            (33, "As", "arsenic", 75), (34, "Se", "selenium", 79), (35, "Br", "bromine", 80), (36, "Kr", "krypton", 84)]
GASES = [("carbon dioxide", "CO2"), ("ammonia", "NH3"), ("methane", "CH4"), ("oxygen", "O2"), ("nitrogen", "N2"), ("sulphur dioxide", "SO2"), ("hydrogen", "H2"),
         ("ethane", "C2H6"), ("carbon monoxide", "CO"), ("hydrogen sulphide", "H2S"), ("nitrogen dioxide", "NO2"), ("chlorine", "Cl2"), ("ethene", "C2H4"),
         ("propane", "C3H8")]
MOLECULAR = GASES + [("water", "H2O"), ("glucose", "C6H12O6"), ("ethanol", "C2H5OH"), ("urea", "NH2CONH2"), ("benzene", "C6H6"), ("acetic acid", "CH3COOH"),
                     ("sucrose", "C12H22O11"), ("sulphuric acid", "H2SO4"), ("nitric acid", "HNO3"), ("hydrogen peroxide", "H2O2")]
IONIC = [("sodium hydroxide", "NaOH"), ("calcium carbonate", "CaCO3"), ("sodium chloride", "NaCl"), ("sodium carbonate", "Na2CO3"), ("magnesium oxide", "MgO"),
         ("calcium oxide", "CaO"), ("potassium hydroxide", "KOH"), ("calcium hydroxide", "Ca(OH)2"), ("sodium sulphate", "Na2SO4"), ("potassium chloride", "KCl"),
         ("magnesium chloride", "MgCl2"), ("aluminium oxide", "Al2O3"), ("ferric oxide", "Fe2O3"), ("potassium permanganate", "KMnO4"), ("copper sulphate", "CuSO4"),
         ("silver nitrate", "AgNO3"), ("ammonium chloride", "NH4Cl"), ("sodium bicarbonate", "NaHCO3"), ("magnesium sulphate", "MgSO4"), ("zinc oxide", "ZnO"),
         ("calcium chloride", "CaCl2"), ("potassium nitrate", "KNO3"), ("sodium nitrate", "NaNO3")]
COMPOUNDS = MOLECULAR + IONIC


def atoms(formula: str) -> dict:
    """{'C': 6, 'H': 12, 'O': 6} for 'C6H12O6'; handles 'Ca(OH)2' and 'CuSO4.5H2O'."""
    total = {}
    for part in formula.split("."):
        m = re.match(r"(\d+)(.*)", part)
        mult, body = (int(m.group(1)), m.group(2)) if m else (1, part)
        stack = [{}]
        for el, n, op, cl, n2 in re.findall(r"([A-Z][a-z]?)(\d*)|(\()|(\))(\d*)", body):
            if el:
                stack[-1][el] = stack[-1].get(el, 0) + int(n or 1)
            elif op:
                stack.append({})
            else:
                top = stack.pop()
                for e, c in top.items():
                    stack[-1][e] = stack[-1].get(e, 0) + c * int(n2 or 1)
        for e, c in stack[0].items():
            total[e] = total.get(e, 0) + c * mult
    return total


def mass(formula: str):
    v = sum(AM[e] * c for e, c in atoms(formula).items())
    return int(v) if v == int(v) else v


def show(formula: str) -> str:
    out = []
    for part in formula.split("."):
        m = re.match(r"(\d+)(.*)", part)
        out.append((m.group(1) + m.group(2).translate(SUBS)) if m else part.translate(SUBS))
    return "·".join(out)


def masses_hint(formula: str) -> str:
    els = list(atoms(formula))
    return "(Atomic masses: " + ", ".join(f"{e} = {AM[e]:g}" for e in els) + ".)"


def config(Z: int) -> dict:
    """{'1s': 2, '2s': 2, …} for the ground state (Z ≤ 36), with the chromium and copper exceptions."""
    order = [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6), ("4s", 2), ("3d", 10), ("4p", 6)]
    out, left = {}, Z
    for name, cap in order:
        k = min(cap, left)
        if k:
            out[name] = k
        left -= k
    if Z == 24:
        out["4s"], out["3d"] = 1, 5
    if Z == 29:
        out["4s"], out["3d"] = 1, 10
    return out


def unpaired(cfg: dict) -> int:
    cap = {"s": 2, "p": 6, "d": 10, "f": 14}
    return sum(e if e <= cap[k[-1]] // 2 else cap[k[-1]] - e for k, e in cfg.items())


def config_text(cfg: dict) -> str:
    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    order = ["1s", "2s", "2p", "3s", "3p", "3d", "4s", "4p"]
    return " ".join(f"{k}{str(cfg[k]).translate(sup)}" for k in order if k in cfg)


def check_balanced(reactants, products):
    def side(items):
        tot = {}
        for _, f, c, *_ in items:
            for e, n in atoms(f).items():
                tot[e] = tot.get(e, 0) + n * c
        return tot
    assert side(reactants) == side(products), (reactants, products)


def rx(eq, reactants, products):
    check_balanced(reactants, products)
    return eq, reactants, products


# (equation, reactants [(name, formula, coefficient, is a gas)], products)
REACTIONS = [
    rx("2H₂ + O₂ → 2H₂O", [("hydrogen", "H2", 2, True), ("oxygen", "O2", 1, True)], [("water", "H2O", 2, False)]),
    rx("N₂ + 3H₂ → 2NH₃", [("nitrogen", "N2", 1, True), ("hydrogen", "H2", 3, True)], [("ammonia", "NH3", 2, True)]),
    rx("CaCO₃ → CaO + CO₂", [("calcium carbonate", "CaCO3", 1, False)], [("calcium oxide", "CaO", 1, False), ("carbon dioxide", "CO2", 1, True)]),
    rx("CH₄ + 2O₂ → CO₂ + 2H₂O", [("methane", "CH4", 1, True), ("oxygen", "O2", 2, True)], [("carbon dioxide", "CO2", 1, True), ("water", "H2O", 2, False)]),
    rx("2Mg + O₂ → 2MgO", [("magnesium", "Mg", 2, False), ("oxygen", "O2", 1, True)], [("magnesium oxide", "MgO", 2, False)]),
    rx("C + O₂ → CO₂", [("carbon", "C", 1, False), ("oxygen", "O2", 1, True)], [("carbon dioxide", "CO2", 1, True)]),
    rx("Zn + 2HCl → ZnCl₂ + H₂", [("zinc", "Zn", 1, False), ("hydrogen chloride", "HCl", 2, False)], [("zinc chloride", "ZnCl2", 1, False), ("hydrogen", "H2", 1, True)]),
    rx("2KClO₃ → 2KCl + 3O₂", [("potassium chlorate", "KClO3", 2, False)], [("potassium chloride", "KCl", 2, False), ("oxygen", "O2", 3, True)]),
    rx("2Na + 2H₂O → 2NaOH + H₂", [("sodium", "Na", 2, False), ("water", "H2O", 2, False)], [("sodium hydroxide", "NaOH", 2, False), ("hydrogen", "H2", 1, True)]),
    rx("Fe₂O₃ + 3CO → 2Fe + 3CO₂", [("ferric oxide", "Fe2O3", 1, False), ("carbon monoxide", "CO", 3, True)], [("iron", "Fe", 2, False), ("carbon dioxide", "CO2", 3, True)]),
    rx("2SO₂ + O₂ → 2SO₃", [("sulphur dioxide", "SO2", 2, True), ("oxygen", "O2", 1, True)], [("sulphur trioxide", "SO3", 2, True)]),
    rx("C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O", [("ethanol", "C2H5OH", 1, False), ("oxygen", "O2", 3, True)], [("carbon dioxide", "CO2", 2, True), ("water", "H2O", 3, False)]),
    rx("NaOH + HCl → NaCl + H₂O", [("sodium hydroxide", "NaOH", 1, False), ("hydrogen chloride", "HCl", 1, False)], [("sodium chloride", "NaCl", 1, False), ("water", "H2O", 1, False)]),
    rx("CaO + H₂O → Ca(OH)₂", [("calcium oxide", "CaO", 1, False), ("water", "H2O", 1, False)], [("calcium hydroxide", "Ca(OH)2", 1, False)]),
    rx("2Al + 3Cl₂ → 2AlCl₃", [("aluminium", "Al", 2, False), ("chlorine", "Cl2", 3, True)], [("aluminium chloride", "AlCl3", 2, False)]),
    rx("C₃H₈ + 5O₂ → 3CO₂ + 4H₂O", [("propane", "C3H8", 1, True), ("oxygen", "O2", 5, True)], [("carbon dioxide", "CO2", 3, True), ("water", "H2O", 4, False)]),
    rx("2NaHCO₃ → Na₂CO₃ + H₂O + CO₂", [("sodium bicarbonate", "NaHCO3", 2, False)], [("sodium carbonate", "Na2CO3", 1, False), ("water", "H2O", 1, False), ("carbon dioxide", "CO2", 1, True)]),
    rx("MnO₂ + 4HCl → MnCl₂ + Cl₂ + 2H₂O", [("manganese dioxide", "MnO2", 1, False), ("hydrogen chloride", "HCl", 4, False)], [("manganese chloride", "MnCl2", 1, False), ("chlorine", "Cl2", 1, True), ("water", "H2O", 2, False)]),
    rx("2H₂O₂ → 2H₂O + O₂", [("hydrogen peroxide", "H2O2", 2, False)], [("water", "H2O", 2, False), ("oxygen", "O2", 1, True)]),
    rx("4Fe + 3O₂ → 2Fe₂O₃", [("iron", "Fe", 4, False), ("oxygen", "O2", 3, True)], [("ferric oxide", "Fe2O3", 2, False)]),
    rx("2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O", [("ethane", "C2H6", 2, True), ("oxygen", "O2", 7, True)], [("carbon dioxide", "CO2", 4, True), ("water", "H2O", 6, False)]),
    rx("Mg + 2HCl → MgCl₂ + H₂", [("magnesium", "Mg", 1, False), ("hydrogen chloride", "HCl", 2, False)], [("magnesium chloride", "MgCl2", 1, False), ("hydrogen", "H2", 1, True)]),
]
