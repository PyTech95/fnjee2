"""Biology — the arithmetic of genetics, molecular biology, ecology, physiology and cell division (Classes 10, 11 and 12)."""
import itertools
import math

from .core import Fraction as F
from .core import Q, eqs, family, fr, need, nf, sig, sup

B = "Biology"
TRAITS = [("tall", "dwarf", "pea plants", "height"), ("round", "wrinkled", "pea seeds", "seed shape"), ("yellow", "green", "pea seeds", "seed colour"), ("violet", "white", "pea flowers", "flower colour"),
          ("axial", "terminal", "pea flowers", "flower position"), ("inflated", "constricted", "pea pods", "pod shape")]


def cross(g1, g2):
    """Offspring genotype counts for two genotypes like 'Aa' × 'aa' or 'AaBb' × 'AaBb'."""
    loci = len(g1) // 2
    out = {}
    for gam1 in itertools.product(*[g1[2 * i:2 * i + 2] for i in range(loci)]):
        for gam2 in itertools.product(*[g2[2 * i:2 * i + 2] for i in range(loci)]):
            geno = "".join("".join(sorted(a + b)) for a, b in zip(gam1, gam2))
            out[geno] = out.get(geno, 0) + 1
    return out


def phenotype(geno):
    return tuple(geno[2 * i].isupper() for i in range(len(geno) // 2))


# ----------------------------------------------------------------------------- genetics
@family(B, 12, "Principles of Inheritance and Variation", "Mendelian crosses and probability", "medium", n=1100)
def b12_mendel(r):
    t = r.int(1, 6)
    dom, rec, what, trait = r.pick(TRAITS)
    if t == 1:
        g1, g2, desc = r.pick([("Aa", "Aa", "two heterozygous plants are crossed"), ("Aa", "aa", "a heterozygous plant is crossed with a homozygous recessive plant (test cross)"),
                               ("AA", "aa", "a homozygous dominant plant is crossed with a homozygous recessive plant"), ("AA", "Aa", "a homozygous dominant plant is crossed with a heterozygous plant")])
        off = cross(g1, g2)
        N = r.int(1, 40) * 40
        ask = r.pick(["dom", "rec", "het"])
        k = sum(c for g, c in off.items() if (ask == "dom" and g[0].isupper()) or (ask == "rec" and g == "aa") or (ask == "het" and g == "Aa"))
        need(0 < k < 4 or r.chance(0.15))
        v = N * k // 4
        label = {"dom": f"show the dominant character ({dom})", "rec": f"show the recessive character ({rec})", "het": "are heterozygous"}[ask]
        return Q(f"In {what}, {dom} is dominant over {rec}. When {desc}, {N} offspring are obtained. How many of them are expected to {'be heterozygous' if ask == 'het' else label}?",
                 v, "", [N - v if N - v != v else N // 4, N // 4 if v != N // 4 else N // 2, N * 3 // 4 if v != N * 3 // 4 else N // 2, N],
                 f"The cross {g1} × {g2} gives offspring in the ratio " + " : ".join(f"{c} {g}" for g, c in sorted(off.items())) + f". So {k}/4 of the {N} offspring, i.e. {v}, {label}.")
    if t == 2:
        N = r.int(1, 30) * 160
        cls, num = r.pick([("show both dominant characters", 9), ("show the first dominant and the second recessive character", 3), ("show both recessive characters", 1),
                           ("show at least one dominant character", 15), ("are homozygous for both genes", 4), ("are heterozygous for both genes", 4), ("show the first recessive and the second dominant character", 3)])
        v = N * num // 16
        return Q(f"Two pea plants, each heterozygous for two independently assorting genes (AaBb), are crossed and {N} offspring are raised. How many of the offspring are expected to {cls}?",
                 v, "", [N // 16 if num != 1 else N * 3 // 16, N * 9 // 16 if num != 9 else N * 3 // 16, N // 4 if num != 4 else N // 2, N * 3 // 16 if num != 3 else N // 16],
                 f"A dihybrid cross gives the phenotypic ratio 9 : 3 : 3 : 1 out of 16. The required fraction is {num}/16, so the expected number is ({num}/16) × {N} = {v}.")
    if t == 3:
        genes = "ABCDE"
        k = r.int(2, 5)
        geno, het = "", 0
        for i in range(k):
            kind = r.pick(["Aa", "AA", "aa", "Aa"])
            het += kind == "Aa"
            geno += kind.replace("A", genes[i]).replace("a", genes[i].lower())
        need(het >= 1)
        return Q(f"How many different types of gametes can be produced by an organism of genotype {geno}, assuming independent assortment?", 2 ** het, "", [2 ** k if 2 ** k != 2 ** het else 2 ** (het + 1), 2 * het if 2 * het != 2 ** het else het + 1, k, 3 ** het],
                 f"Each heterozygous gene pair gives 2 kinds of gametes and a homozygous pair gives only 1. There are {het} heterozygous pair{'s' if het > 1 else ''}, so 2{sup(het)} = {2 ** het} types of gametes.")
    if t == 4:
        n = r.int(1, 5)
        kind, v, why = r.pick([("phenotypes", 2 ** n, f"2{sup(n)}"), ("genotypes", 3 ** n, f"3{sup(n)}")])
        return Q(f"A plant heterozygous for {n} independently assorting gene pair{'s' if n > 1 else ''} (each showing complete dominance) is self-pollinated. How many different {kind} are expected among the offspring?",
                 v, "", [2 ** n if kind == "genotypes" else 3 ** n, 4 ** n, 2 * n if 2 * n != v else n + 1], f"For n heterozygous gene pairs the number of {kind} in the next generation is {'2ⁿ' if kind == 'phenotypes' else '3ⁿ'} = {why} = {v}.")
    if t == 5:
        dis, kind = r.pick([("phenylketonuria", "an autosomal recessive"), ("sickle-cell anaemia", "an autosomal recessive"), ("cystic fibrosis", "an autosomal recessive"), ("thalassaemia", "an autosomal recessive"),
                            ("albinism", "an autosomal recessive")])
        ask, v, why = r.pick([("is affected", F(1, 4), "aa"), ("is a carrier", F(1, 2), "Aa"), ("neither has the disorder nor carries the gene", F(1, 4), "AA"), ("is not affected", F(3, 4), "AA or Aa")])
        return Q(f"{dis.capitalize()} is {kind} disorder. Both parents are carriers (heterozygous). What is the probability that a child of theirs {ask}?", v, "", [x for x in (F(1, 4), F(1, 2), F(3, 4), F(1), F(1, 8)) if x != v],
                 f"The cross Aa × Aa gives 1 AA : 2 Aa : 1 aa. The required genotype is {why}, so the probability is {fr(v)}.", frac=True)
    p1, p2, groups = r.pick([("Iᴬi", "Iᴮi", {"A": 1, "B": 1, "AB": 1, "O": 1}), ("IᴬIᴮ", "ii", {"A": 2, "B": 2}), ("Iᴬi", "Iᴬi", {"A": 3, "O": 1}), ("IᴬIᴮ", "IᴬIᴮ", {"A": 1, "B": 1, "AB": 2}),
                             ("Iᴬi", "ii", {"A": 2, "O": 2}), ("IᴬIᴮ", "Iᴬi", {"A": 2, "AB": 1, "B": 1}), ("Iᴮi", "Iᴮi", {"B": 3, "O": 1}), ("IᴬIᴮ", "Iᴮi", {"B": 2, "AB": 1, "A": 1})])
    g = r.pick(list(groups))
    v = F(groups[g], 4)
    return Q(f"A man of genotype {p1} marries a woman of genotype {p2} for the ABO blood group. What is the probability that their child has blood group {g}?", v, "",
             [x for x in (F(1, 4), F(1, 2), F(3, 4), F(1), F(0)) if x != v], f"The possible combinations give blood groups in the ratio " + " : ".join(f"{c} {k}" for k, c in groups.items()) + f" out of 4. Probability of group {g} = {fr(v)}.", frac=True)


@family(B, 12, "Molecular Basis of Inheritance", "DNA structure, replication and the genetic code", "medium", n=1300)
def b12_dna(r):
    t = r.int(1, 8)
    if t == 1:
        bp = r.pick([100, 200, 300, 400, 500, 600, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 10000, 20000, 50000])
        L = bp * 0.34
        return Q(f"A double-stranded DNA molecule has {bp} base pairs. Find its length, taking the distance between two successive base pairs as 0.34 nm.", L, "nm", [bp * 3.4, bp * 0.034, bp / 0.34 if bp / 0.34 != L else L * 2],
                 f"Length = number of base pairs × 0.34 nm = {bp} × 0.34 = {nf(L)} nm.")
    if t == 2:
        a = r.int(10, 40)
        base, v, why = r.pick([("guanine", 50 - a, "G = C and A + G = 50%"), ("cytosine", 50 - a, "G = C and A + C = 50%"), ("thymine", a, "A = T"), ("guanine and cytosine together", 100 - 2 * a, "A = T, so A + T is twice the adenine")])
        return Q(f"In a double-stranded DNA molecule, adenine makes up {a}% of the bases. What percentage of the bases is {base}?", v, "%", [a if v != a else 50 - a, 100 - a, 100 - 2 * a if v != 100 - 2 * a else 50 - a],
                 f"By Chargaff's rules {why}. So the percentage of {base} = {v}%.")
    if t == 3:
        at, gc = r.int(10, 400, 10), r.int(10, 400, 10)
        return Q(f"A fragment of double-stranded DNA has {at} adenine–thymine pairs and {gc} guanine–cytosine pairs. How many hydrogen bonds hold its two strands together?", 2 * at + 3 * gc, "",
                 [3 * at + 2 * gc if at != gc else 5 * at + 1, 2 * (at + gc), 3 * (at + gc)], f"Each A–T pair has 2 hydrogen bonds and each G–C pair has 3: 2 × {at} + 3 × {gc} = {2 * at + 3 * gc}.")
    if t == 4:
        bp = r.int(2, 80) * 100
        if r.chance():
            return Q(f"How many complete turns are there in a B-DNA double helix that is {bp} base pairs long?", bp // 10, "", [bp // 34 if bp // 34 != bp // 10 else bp // 20, bp * 10, bp // 100],
                     f"One turn of B-DNA has 10 base pairs, so the number of turns = {bp}/10 = {bp // 10}.")
        bp = r.int(1, 60) * 200
        return Q(f"About how many nucleosomes are needed to pack a stretch of DNA {bp} base pairs long, if each nucleosome is associated with 200 base pairs?", bp // 200, "", [bp // 100, bp // 20, bp // 400 if bp >= 800 else 8],
                 f"Number of nucleosomes = {bp}/200 = {bp // 200}.")
    if t == 5:
        n = r.int(2, 8)
        ask = r.int(1, 3)
        if ask == 1:
            return Q(f"A single DNA molecule replicates {n} times. How many DNA molecules are there at the end?", 2 ** n, "", [2 * n, n * n if n * n != 2 ** n else 2 ** n + 2, 2 ** (n + 1)],
                     f"The number doubles at each replication: 2{sup(n)} = {2 ** n}.")
        if ask == 2:
            return Q(f"E. coli with DNA containing only ¹⁵N are allowed to grow in a medium containing ¹⁴N for {n} generations. Out of all the DNA molecules then present, how many still contain a ¹⁵N strand?",
                     2, "", [1, 2 ** n, 2 ** n - 2 if 2 ** n - 2 != 2 else 4, 0],
                     f"Replication is semi-conservative. The two original ¹⁵N strands are never destroyed, so exactly 2 of the {2 ** n} molecules are hybrid, each with one ¹⁵N strand.")
        v = F(2, 2 ** n)
        return Q(f"E. coli with DNA containing only ¹⁵N are allowed to grow in a medium containing ¹⁴N for {n} generations. What fraction of the DNA molecules is then hybrid (¹⁵N–¹⁴N)?",
                 v, "", [1 - v if 1 - v != v else F(1, 4), F(1, 2 ** n), F(1, n) if F(1, n) != v else F(1, n + 1)],
                 f"After {n} generations there are 2{sup(n)} = {2 ** n} molecules, of which 2 are hybrid. Fraction = 2/{2 ** n} = {fr(v)}.", frac=True)
    if t == 6:
        aa = r.int(10, 400)
        stop = r.chance()
        nt = 3 * aa + (3 if stop else 0)
        return Q(f"The coding part of an mRNA is {nt} nucleotides long{', including the stop codon' if stop else ''}. How many amino acids are there in the polypeptide it codes for?", aa, "",
                 [nt, aa + 1 if stop else aa - 1, nt // 2 if nt % 2 == 0 else aa * 2], f"Each codon has 3 nucleotides: {nt}/3 = {nt // 3} codons{', one of which is the stop codon and codes for no amino acid' if stop else ''}. Number of amino acids = {aa}.")
    if t == 7:
        k, bases = r.int(1, 5), 4
        return Q(f"If the genetic code were made up of codons of {k} nucleotide{'s' if k > 1 else ''} each, how many different codons would be possible with the four bases?", bases ** k, "",
                 [4 * k if 4 * k != 4 ** k else 4 * k + 4, k ** 4 if k ** 4 != 4 ** k else 4 ** k + 4, 4 ** (k + 1)], f"Each of the {k} position{'s' if k > 1 else ''} can be filled by any of 4 bases: 4{sup(k)} = {4 ** k}.")
    bp_m, e = r.pick([(3.3, 9), (4.6, 6), (6.6, 9), (1.2, 8), (2.4, 9), (5, 6), (1, 7), (2, 8), (9.2, 6)])
    L = sig(bp_m * 10 ** e * 0.34e-9, 3)
    return Q(f"A DNA molecule has {nf(bp_m)} × 10{sup(e)} base pairs. Find its length in metres, taking the distance between successive base pairs as 0.34 × 10⁻⁹ m.", L, "m",
             [float(L) * 10, float(L) / 10, float(L) * 2], f"Length = {nf(bp_m)} × 10{sup(e)} × 0.34 × 10⁻⁹ {eqs(L)} {nf(L)} m.")


@family(B, 12, "Evolution", "Hardy–Weinberg principle", "medium", n=420)
def b12_hardy(r):
    q = r.pick([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
    p = round(1 - q, 1)
    t = r.int(1, 4)
    if t == 1:
        return Q(f"In a population in Hardy–Weinberg equilibrium, the frequency of the recessive allele is {nf(q)}. Find the frequency of heterozygous individuals.", round(2 * p * q, 2), "",
                 [round(p * q, 2), round(q * q, 2), round(p * p, 2) if round(p * p, 2) != round(2 * p * q, 2) else 0.5], f"p = 1 − {nf(q)} = {nf(p)}. Frequency of heterozygotes = 2pq = 2 × {nf(p)} × {nf(q)} = {nf(round(2 * p * q, 2))}.")
    if t == 2:
        return Q(f"In a population in Hardy–Weinberg equilibrium, {nf(round(q * q * 100, 2))}% of the individuals show the recessive character. Find the frequency of the dominant allele.", p, "",
                 [q, round(q * q, 2), round(1 - q * q, 2)], f"q² = {nf(round(q * q, 2))}, so q = {nf(q)} and p = 1 − q = {nf(p)}.")
    if t == 3:
        N = r.pick([100, 200, 400, 500, 1000, 2000, 5000, 10000])
        v = 2 * p * q * N
        return Q(f"A population of {N} individuals is in Hardy–Weinberg equilibrium, and the frequency of the recessive allele is {nf(q)}. How many individuals are expected to be heterozygous?",
                 round(v), "", [round(q * q * N), round(p * p * N) if round(p * p * N) != round(v) else round(v / 2), round(p * q * N)],
                 f"p = {nf(p)}. Frequency of heterozygotes = 2pq = {nf(round(2 * p * q, 2))}. Expected number = {nf(round(2 * p * q, 2))} × {N} = {round(v)}.")
    return Q(f"In a population in Hardy–Weinberg equilibrium, the frequency of the dominant allele is {nf(p)}. Find the frequency of individuals that are homozygous recessive.", round(q * q, 2), "",
             [round(p * p, 2) if round(p * p, 2) != round(q * q, 2) else 0.5, q, round(2 * p * q, 2)], f"q = 1 − {nf(p)} = {nf(q)}. Frequency of homozygous recessive individuals = q² = {nf(round(q * q, 2))}.")


# ----------------------------------------------------------------------------- ecology
@family(B, 12, "Organisms and Populations", "Population density and growth", "medium", n=900)
def b12_population(r):
    t = r.int(1, 5)
    N = r.pick([20, 40, 50, 80, 100, 200, 250, 400, 500, 1000])
    org = r.pick(["lotus plants in a pond", "fruit flies in a laboratory culture", "deer in a forest", "fish in a lake", "rabbits in a field", "bacteria-feeding protozoa in a culture"])
    if t == 1:
        b = r.pick([2, 4, 5, 8, 10, 16, 20, 25, 40, 50])
        need(b < N)
        return Q(f"There were {N} {org} last year, and {b} new individuals were added by reproduction during the year. Find the birth rate per individual per year.", F(b, N), "",
                 [F(N, b) / 100, F(b, N + b), F(b, N) * 10 if F(b, N) * 10 < 1 else F(b, N) / 10], f"Birth rate = number of births/initial population = {b}/{N} = {nf(F(b, N))} per individual per year.")
    if t == 2:
        d = r.pick([2, 4, 5, 8, 10, 16, 20, 25, 40])
        need(d < N)
        return Q(f"Out of {N} {org}, {d} died during a week. Find the death rate per individual per week.", F(d, N), "", [F(d, N - d), F(N - d, N), F(d, N) / 10],
                 f"Death rate = number of deaths/initial population = {d}/{N} = {nf(F(d, N))} per individual per week.")
    if t == 3:
        Bn, I, D, E = r.int(5, 120), r.int(0, 60), r.int(5, 100), r.int(0, 50)
        N2 = N * r.pick([2, 5, 10, 20])
        need(N2 + Bn + I - D - E > 0 and Bn + I != D + E)
        return Q(f"A population has {N2} individuals. In one year there are {Bn} births, {D} deaths, {I} immigrants and {E} emigrants. Find the size of the population at the end of the year.",
                 N2 + Bn + I - D - E, "", [N2 + Bn - D, N2 + Bn + I + D + E, N2 - Bn - I + D + E], f"N(t + 1) = N(t) + (B + I) − (D + E) = {N2} + ({Bn} + {I}) − ({D} + {E}) = {N2 + Bn + I - D - E}.")
    if t == 4:
        rr, N3, K = r.pick([0.1, 0.2, 0.25, 0.4, 0.5]), r.pick([100, 200, 250, 400, 500]), r.pick([1000, 2000, 5000])
        if r.chance():
            return Q(f"A population of {N3} individuals grows exponentially with an intrinsic rate of natural increase r = {nf(rr)} per year. Find the rate of growth of the population, dN/dt.",
                     rr * N3, "individuals per year", [N3 / rr / 100, rr * N3 * 2, rr * N3 / 2], f"For exponential growth dN/dt = rN = {nf(rr)} × {N3} = {nf(rr * N3)} individuals per year.")
        v = rr * N3 * (K - N3) / K
        return Q(f"A population of {N3} individuals grows logistically in a habitat whose carrying capacity is {K}. If r = {nf(rr)} per year, find dN/dt.", v, "individuals per year",
                 [rr * N3, rr * N3 * N3 / K, v / 2], f"dN/dt = rN(K − N)/K = {nf(rr)} × {N3} × ({K} − {N3})/{K} = {nf(v)} individuals per year.")
    n, N0 = r.int(2, 10), r.pick([1, 2, 5, 10, 50, 100])
    tm = r.pick([20, 30, 40, 60])
    return Q(f"A bacterial population doubles every {tm} minutes. Starting with {N0} cell{'s' if N0 > 1 else ''}, how many cells will there be after {tm * n} minutes, if nothing limits growth?",
             N0 * 2 ** n, "", [N0 * 2 * n, N0 * 2 ** (n - 1), N0 * 2 ** (n + 1)], f"{tm * n} minutes is {n} doubling times, so the number of cells = {N0} × 2{sup(n)} = {N0 * 2 ** n}.")


@family(B, 12, "Ecosystem", "Energy flow and productivity", "easy", n=700)
def b12_ecosystem(r):
    t = r.int(1, 4)
    levels = ["producers", "primary consumers (herbivores)", "secondary consumers", "tertiary consumers"]
    if t == 1:
        E0, k = r.pick([1000, 2000, 5000, 10000, 20000, 25000, 40000, 50000, 80000, 100000, 500000]), r.int(1, 3)
        v = F(E0, 10 ** k)
        return Q(f"In a food chain the {levels[0]} have {E0} J of energy. According to the ten per cent law, how much energy is available to the {levels[k]}?", v, "J",
                 [F(E0, 10 ** (k - 1)) if k > 1 else F(E0, 100), F(E0, 10 ** (k + 1)), F(E0 * k, 10)], f"Only 10% of the energy passes to each next trophic level. After {k} transfer{'s' if k > 1 else ''}: {E0} × (1/10){sup(k) if k > 1 else ''} = {nf(v)} J.")
    if t == 2:
        E, k = r.pick([1, 2, 5, 10, 20, 25, 50, 100, 200]), r.int(1, 3)
        return Q(f"The {levels[k]} of a food chain receive {E} kJ of energy. How much energy must have been present at the level of the {levels[0]}, according to the ten per cent law?",
                 E * 10 ** k, "kJ", [E * 10 ** (k - 1) if k > 1 else E * 100, E * 10 ** (k + 1), E * 10 * k if E * 10 * k != E * 10 ** k else E * 5],
                 f"Each transfer passes on only one-tenth, so going back {k} level{'s' if k > 1 else ''} multiplies the energy by 10{sup(k) if k > 1 else ''}: {E} × {10 ** k} = {E * 10 ** k} kJ.")
    if t == 3:
        gpp, resp = r.int(200, 9000, 100), r.int(100, 4000, 50)
        need(resp < gpp)
        if r.chance():
            return Q(f"The gross primary productivity of an ecosystem is {gpp} kcal/m²/yr and the producers use {resp} kcal/m²/yr in respiration. Find the net primary productivity.",
                     gpp - resp, "kcal/m²/yr", [gpp + resp, resp, gpp], f"NPP = GPP − R = {gpp} − {resp} = {gpp - resp} kcal/m²/yr.")
        return Q(f"The net primary productivity of an ecosystem is {gpp - resp} kcal/m²/yr and the producers use {resp} kcal/m²/yr in respiration. Find the gross primary productivity.",
                 gpp, "kcal/m²/yr", [gpp - 2 * resp if gpp > 2 * resp else resp, gpp - resp, gpp + resp], f"GPP = NPP + R = {gpp - resp} + {resp} = {gpp} kcal/m²/yr.")
    S = r.pick([10 ** 6, 2 * 10 ** 6, 5 * 10 ** 5, 10 ** 5, 4 * 10 ** 6, 10 ** 7])
    k = r.int(0, 2)
    v = F(S, 100 * 10 ** k)
    return Q(f"Sunlight supplying {nf(S)} J of energy falls on the plants of an ecosystem, and the plants capture 1% of it. How much energy reaches the {levels[k]}?" if k else
             f"Sunlight supplying {nf(S)} J of energy falls on the plants of an ecosystem. If the plants capture 1% of it, how much energy is fixed by the producers?", v, "J",
             [F(S, 10 * 10 ** k), F(S, 1000 * 10 ** k), F(S, 100) if k else F(S, 10 ** 4)],
             f"Producers fix 1% of {nf(S)} J = {nf(F(S, 100))} J." + (f" Each later level receives 10% of the one before, so the {levels[k]} get {nf(v)} J." if k else ""))


@family(B, 12, "Biotechnology: Principles and Processes", "PCR and restriction digestion", "medium", n=500)
def b12_biotech(r):
    t = r.int(1, 4)
    n = r.int(2, 30)
    if t == 1:
        k = r.pick([1, 1, 2, 5, 10])
        need(n <= 20)
        return Q(f"A polymerase chain reaction is started with {k} molecule{'s' if k > 1 else ''} of double-stranded template DNA. How many copies of the target DNA are there after {n} cycles, assuming every cycle doubles the DNA?",
                 k * 2 ** n, "", [k * 2 * n, k * 2 ** (n - 1), k * 2 ** (n + 1)], f"The amount doubles in each cycle: {k if k > 1 else ''}{' × ' if k > 1 else ''}2{sup(n)} = {k * 2 ** n}.")
    if t == 2:
        s = r.int(1, 12)
        circ = r.chance()
        return Q(f"A {'circular plasmid' if circ else 'linear DNA molecule'} has {s} recognition site{'s' if s > 1 else ''} for a restriction enzyme. How many fragments are produced when it is digested completely with this enzyme?",
                 s if circ else s + 1, "", [s + 1 if circ else s, s + 2, 2 * s if 2 * s != (s if circ else s + 1) else s + 3],
                 f"{'A circular molecule cut at n sites gives n fragments' if circ else 'A linear molecule cut at n sites gives n + 1 fragments'}: here {s if circ else s + 1}.")
    if t == 3:
        L = r.pick([3000, 4000, 4500, 5000, 6000, 8000, 9000, 10000, 12000])
        cuts = sorted(r.some(range(500, L, 500), r.int(2, 3)))
        frags = [b - a for a, b in zip([0] + cuts, cuts + [L])]
        ask = r.chance()
        v = max(frags) if ask else min(frags)
        need(frags.count(v) == 1)
        return Q(f"A linear DNA molecule {L} base pairs long is cut by a restriction enzyme at positions {', '.join(str(c) for c in cuts[:-1])} and {cuts[-1]} base pairs from one end. "
                 f"What is the size of the {'largest' if ask else 'smallest'} fragment produced?", v, "base pairs", [x for x in sorted(set(frags)) if x != v] + [L - cuts[0]],
                 f"The fragments are {', '.join(str(x) for x in frags)} base pairs long. The {'largest' if ask else 'smallest'} is {v} base pairs.")
    need(n <= 12)
    return Q(f"How many cycles of PCR are needed to obtain {2 ** n} copies of a DNA segment starting from a single double-stranded molecule, assuming the DNA doubles in every cycle?", n, "",
             [n + 1, n - 1, 2 * n], f"2ⁿ = {2 ** n} gives n = {n} cycles.")


# ----------------------------------------------------------------------------- reproduction and cell division
@family(B, 12, "Sexual Reproduction in Flowering Plants", "Meiotic divisions and ploidy", "medium", n=600)
def b12_flower(r):
    t = r.int(1, 4)
    N = r.int(1, 60) * 4
    if t == 1:
        return Q(f"How many meiotic divisions are needed to produce {N} pollen grains in a flowering plant?", N // 4, "", [N, N // 2, N * 4],
                 f"Each microspore mother cell gives 4 pollen grains by one meiotic division, so {N}/4 = {N // 4} divisions are needed.")
    if t == 2:
        return Q(f"How many meiotic divisions are needed to produce {N} seeds in a flowering plant?", N + N // 4, "", [N, N // 4, 2 * N],
                 f"{N} seeds need {N} egg cells, i.e. {N} megaspore mother cells ({N} meiotic divisions), and {N} pollen grains from {N // 4} microspore mother cells ({N // 4} meiotic divisions). Total = {N + N // 4}.", level="hard")
    if t == 3:
        twon = r.pick([8, 12, 14, 16, 20, 24, 28, 32, 40, 48])
        cell, v, why = r.pick([("an endosperm cell", twon * 3 // 2, "The endosperm is triploid (3n)"), ("a pollen grain", twon // 2, "The pollen grain is haploid (n)"), ("the egg cell", twon // 2, "The egg is haploid (n)"),
                               ("the zygote", twon, "The zygote is diploid (2n)"), ("a cell of the nucellus", twon, "The nucellus is diploid (2n) parent tissue"), ("a megaspore", twon // 2, "A megaspore is haploid (n)"),
                               ("the primary endosperm nucleus", twon * 3 // 2, "It is formed by the fusion of three haploid nuclei, so it is triploid (3n)"), ("a synergid", twon // 2, "The synergids are haploid (n)")])
        return Q(f"The leaf cells of a flowering plant have {twon} chromosomes. How many chromosomes are there in {cell}?", v, "", [x for x in (twon // 2, twon, twon * 3 // 2, twon * 2) if x != v],
                 f"{why}. With 2n = {twon}, n = {twon // 2}, so the number of chromosomes is {v}.")
    return Q(f"How many male gametes are produced in all by {N} pollen grains of a flowering plant?", 2 * N, "", [N, 4 * N, N // 2], f"Each pollen grain gives rise to 2 male gametes, so {N} pollen grains give 2 × {N} = {2 * N}.")


@family(B, 12, "Human Reproduction", "Gamete formation", "easy", n=450)
def b12_gametes(r):
    t = r.int(1, 4)
    N = r.int(1, 100) * 4
    if t == 1:
        cell, k, why = r.pick([("primary spermatocytes", 4, "Each primary spermatocyte completes meiosis to give 4 spermatids, which become 4 sperms"), ("secondary spermatocytes", 2, "Each secondary spermatocyte divides once to give 2 spermatids, which become 2 sperms"),
                               ("spermatids", 1, "Each spermatid changes into one sperm without dividing")])
        return Q(f"How many sperms are formed from {N} {cell}?", N * k, "", [x for x in (N, 2 * N, 4 * N, N // 2) if x != N * k], f"{why}. So {N} {cell} give {N * k} sperms.")
    if t == 2:
        return Q(f"How many ova are formed from {N} primary oocytes?", N, "", [4 * N, 2 * N, N // 2], f"Each primary oocyte gives only one ovum; the other products of meiosis are polar bodies. So {N} primary oocytes give {N} ova.")
    if t == 3:
        return Q(f"How many primary spermatocytes are needed to produce {N} sperms?", N // 4, "", [N, N // 2, 4 * N], f"One primary spermatocyte gives 4 sperms, so {N}/4 = {N // 4} are needed.")
    stage, v, why = r.pick([("a human sperm", 23, "A sperm is haploid"), ("a human ovum", 23, "An ovum is haploid"), ("a human zygote", 46, "The zygote is diploid"), ("a primary spermatocyte of a man", 46, "A primary spermatocyte is diploid"),
                            ("a secondary oocyte of a woman", 23, "A secondary oocyte is haploid, formed after the first meiotic division"), ("a spermatid", 23, "A spermatid is haploid"),
                            ("a spermatogonium", 46, "A spermatogonium is diploid"), ("the first polar body", 23, "The first polar body is haploid")])
    return Q(f"How many chromosomes are there in {stage}?", v, "", [x for x in (23, 46, 92, 44, 22) if x != v], f"{why}. Human body cells have 46 chromosomes, so the number here is {v}.")


@family(B, 11, "Cell Cycle and Cell Division", "Cells, chromosomes and DNA content during division", "medium", n=900)
def b11_division(r):
    t = r.int(1, 6)
    n = r.int(2, 12)
    if t == 1:
        return Q(f"A single cell divides by mitosis {n} times in succession, and all the cells formed keep dividing. How many cells are there at the end?", 2 ** n, "", [2 * n, n * n if n * n != 2 ** n else 2 ** n + 2, 2 ** (n - 1)],
                 f"The number of cells doubles at each division: 2{sup(n)} = {2 ** n}.")
    if t == 2:
        N = 2 ** r.int(2, 10)
        if r.chance():
            return Q(f"How many mitotic divisions in all must take place for a single cell to give rise to {N} cells?", N - 1, "", [N, N // 2, int(math.log2(N))],
                     f"Each division adds one cell to the total, so going from 1 cell to {N} cells needs {N} − 1 = {N - 1} divisions.")
        return Q(f"How many generations of mitosis are needed for a single cell to give rise to {N} cells?", int(math.log2(N)), "", [N - 1, N // 2, int(math.log2(N)) + 1],
                 f"After n generations there are 2ⁿ cells. 2ⁿ = {N} gives n = {int(math.log2(N))}.")
    twon = r.pick([4, 8, 12, 14, 16, 18, 20, 24, 32, 38, 40, 46, 48, 64, 78])
    if t == 3:
        what, v, why = r.pick([("chromosomes are there in each daughter cell formed by mitosis", twon, "Mitosis is an equational division, so each daughter cell has the same number as the parent"),
                               ("chromosomes are there in each cell formed at the end of meiosis", twon // 2, "Meiosis halves the chromosome number"),
                               ("chromatids are there in a cell at metaphase of mitosis", 2 * twon, "At metaphase each chromosome consists of two chromatids"),
                               ("bivalents are formed during prophase I of meiosis", twon // 2, "Homologous chromosomes pair, so the number of bivalents is half the number of chromosomes"),
                               ("chromosomes are there in a cell at anaphase of mitosis", 2 * twon, "At anaphase the sister chromatids separate and each counts as a chromosome"),
                               ("chromosomes are there in each cell at the end of meiosis I", twon // 2, "Meiosis I is the reductional division")])
        return Q(f"A cell has {twon} chromosomes (2n = {twon}). How many {what}?", v, "", [x for x in (twon // 2, twon, 2 * twon, 4 * twon, twon // 4) if x != v and x == int(x)][:4],
                 f"{why}. With 2n = {twon} the number is {v}.")
    if t == 4:
        c = r.pick([2, 4, 6, 8, 10, 12, 16, 20, 30, 40])
        stage, mult, why = r.pick([("in G₂ phase", 2, "DNA is replicated in S phase, so the amount doubles"), ("in each daughter cell after mitosis", 1, "The replicated DNA is shared equally between two cells"),
                                   ("in each cell at the end of meiosis I", 1, "The replicated DNA (double the G₁ amount) is shared between two cells"), ("in each cell at the end of meiosis II", F(1, 2), "The DNA is halved again in meiosis II"),
                                   ("at metaphase of mitosis", 2, "The DNA replicated in S phase has not yet been divided")])
        return Q(f"A cell has {c} pg of DNA in its nucleus in G₁ phase. How much DNA is there {stage}?", c * mult, "pg", [x for x in (c * 2, c, F(c, 2), c * 4) if x != c * mult],
                 f"{why}. Starting from {c} pg in G₁, the amount is {nf(c * mult)} pg.")
    if t == 5:
        tm, k = r.pick([20, 30, 40, 60, 90]), r.int(2, 9)
        org = "A bacterium" if tm <= 60 else "A yeast cell"
        return Q(f"{org} divides once every {tm} minutes. Starting with one cell, how many cells will there be after {tm * k} minutes?", 2 ** k, "", [2 * k, 2 ** (k + 1), 2 ** (k - 1)],
                 f"{tm * k} minutes is {k} division times, so the number of cells = 2{sup(k)} = {2 ** k}.")
    m = r.int(2, 50)
    return Q(f"How many cells are formed when {m} cells each undergo one complete meiotic division?", 4 * m, "", [2 * m, m, 8 * m], f"Each cell gives 4 cells by meiosis, so {m} cells give 4 × {m} = {4 * m}.")


# ----------------------------------------------------------------------------- plant physiology
@family(B, 11, "Photosynthesis in Higher Plants", "ATP and NADPH requirements of the Calvin cycle", "medium", n=260)
def b11_photo(r):
    t = r.int(1, 4)
    n = r.int(1, 24)
    if t == 1:
        what, per, unit = r.pick([("ATP", 3, "molecules of ATP"), ("NADPH", 2, "molecules of NADPH")])
        return Q(f"How many {unit} are used in the Calvin cycle to fix {n} molecule{'s' if n > 1 else ''} of CO₂?", per * n, "", [(5 - per) * n, n, 6 * n if 6 * n != per * n else 5 * n],
                 f"Fixing one CO₂ in the Calvin cycle uses 3 ATP and 2 NADPH. For {n} CO₂: {per} × {n} = {per * n} {unit}.")
    if t == 2:
        g = r.int(1, 12)
        what, per = r.pick([("ATP", 18), ("NADPH", 12), ("turns of the Calvin cycle", 6), ("CO₂ molecules", 6)])
        return Q(f"How many {'molecules of ' + what if what in ('ATP', 'NADPH') else what} are needed to synthesise {g} molecule{'s' if g > 1 else ''} of glucose through the Calvin cycle?", per * g, "",
                 [x * g for x in (18, 12, 6, 30, 3) if x != per][:4], f"One glucose needs 6 turns of the cycle, i.e. 6 CO₂, 18 ATP and 12 NADPH. For {g} glucose: {per} × {g} = {per * g}.")
    if t == 3:
        g = r.int(1, 12)
        return Q(f"How many molecules of ATP are needed to synthesise {g} molecule{'s' if g > 1 else ''} of glucose in a C₄ plant?", 30 * g, "", [18 * g, 12 * g, 36 * g],
                 f"A C₄ plant uses 5 ATP for each CO₂ fixed (3 in the Calvin cycle and 2 for regenerating PEP), i.e. 30 ATP per glucose. For {g} glucose: {30 * g}.")
    return Q(f"How many molecules of 3-phosphoglyceric acid (PGA) are formed when {n} molecule{'s' if n > 1 else ''} of CO₂ {'are' if n > 1 else 'is'} fixed by RuBisCO?", 2 * n, "", [n, 3 * n, 6 * n],
             f"Each CO₂ combines with one RuBP (5 C) to give 2 molecules of PGA (3 C). So {n} CO₂ give {2 * n} PGA.")


@family(B, 11, "Respiration in Plants", "ATP yield and respiratory quotient", "medium", n=420)
def b11_respiration(r):
    t = r.int(1, 4)
    if t == 1:
        a, b = r.int(1, 12), r.int(0, 6)
        return Q(f"How many ATP molecules are formed by the oxidation of {a} NADH and {b} FADH₂ in the electron transport system, taking 3 ATP per NADH and 2 ATP per FADH₂?" if b else
                 f"How many ATP molecules are formed by the oxidation of {a} NADH in the electron transport system, taking 3 ATP per NADH?", 3 * a + 2 * b, "", [2 * a + 3 * b if b else 2 * a, 3 * (a + b) if b else 3 * a + 2, a + b + 3 * a],
                 f"ATP formed = 3 × {a}" + (f" + 2 × {b}" if b else "") + f" = {3 * a + 2 * b}.")
    if t == 2:
        g = r.int(1, 20)
        what, per, why = r.pick([("the net gain of ATP in glycolysis", 2, "Glycolysis gives a net gain of 2 ATP per glucose"), ("the number of NADH formed in the Krebs cycle", 6, "Each glucose gives 2 acetyl CoA, and each turn of the Krebs cycle forms 3 NADH"),
                                 ("the number of FADH₂ formed in the Krebs cycle", 2, "Each glucose gives 2 turns of the Krebs cycle, with 1 FADH₂ per turn"), ("the number of CO₂ molecules released in complete aerobic respiration", 6, "C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O"),
                                 ("the number of pyruvic acid molecules formed in glycolysis", 2, "One glucose is split into 2 molecules of pyruvic acid"), ("the number of turns of the Krebs cycle needed", 2, "Each glucose gives 2 acetyl CoA, each needing one turn")])
        return Q(f"{g} molecule{'s' if g > 1 else ''} of glucose {'are' if g > 1 else 'is'} respired. Find {what}.", per * g, "", [x * g for x in (2, 6, 4, 3, 8) if x != per][:4], f"{why}. For {g} glucose: {per} × {g} = {per * g}.")
    if t == 3:
        co2, o2, sub = r.pick([(6, 6, "glucose"), (102, 145, "tripalmitin"), (57, 80, "triolein"), (18, 26, "stearic acid"), (4, 3, "malic acid"), (4, 5, "succinic acid"), (2, 0.5, "oxalic acid"), (12, 12, "sucrose"), (16, 23, "palmitic acid")])
        rq = sig(co2 / o2, 2)
        return Q(f"During the complete oxidation of {sub}, {nf(co2)} volumes of CO₂ are given out for every {nf(o2)} volumes of O₂ used. Find the respiratory quotient.", rq, "",
                 [sig(o2 / co2, 2) if co2 != o2 else 0.7, sig(co2 / o2 + 0.3, 2), sig(co2 / o2 * 2, 2)], f"RQ = volume of CO₂ evolved/volume of O₂ consumed = {nf(co2)}/{nf(o2)} {eqs(rq)} {nf(rq)}.")
    g = r.int(1, 12)
    return Q(f"How many molecules of oxygen are used in the complete aerobic respiration of {g} molecule{'s' if g > 1 else ''} of glucose?", 6 * g, "", [g, 12 * g, 3 * g],
             f"C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O, so each glucose needs 6 O₂. For {g} glucose: {6 * g}.")


# ----------------------------------------------------------------------------- human physiology
@family(B, 11, "Body Fluids and Circulation", "Cardiac output and the cardiac cycle", "easy", n=600)
def b11_heart(r):
    t = r.int(1, 4)
    sv, hr = r.pick([50, 60, 65, 70, 75, 80, 90, 100]), r.pick([60, 64, 68, 70, 72, 75, 80, 90, 100, 120])
    co = sv * hr
    if t == 1:
        return Q(f"The stroke volume of a person's heart is {sv} mL and the heart beats {hr} times a minute. Find the cardiac output.", co, "mL/min", [co // 2, sv + hr, co * 2],
                 f"Cardiac output = stroke volume × heart rate = {sv} × {hr} = {co} mL/min.")
    if t == 2:
        return Q(f"The cardiac output of a person is {co} mL/min and the heart rate is {hr} beats per minute. Find the stroke volume.", sv, "mL", [sv + 10, co // 100, sv - 10],
                 f"Stroke volume = cardiac output/heart rate = {co}/{hr} = {sv} mL.")
    if t == 3:
        hr2 = r.pick([50, 60, 75, 100, 120, 150, 80, 48, 40])
        return Q(f"A person's heart beats {hr2} times a minute. Find the duration of one cardiac cycle.", F(60, hr2), "s", [F(hr2, 60), F(60, hr2) * 2, F(60, hr2) / 2],
                 f"Duration of one cardiac cycle = 60 s/{hr2} = {nf(F(60, hr2))} s.")
    hrs = r.pick([1, 2, 6, 12, 24])
    return Q(f"A person's heart beats {hr} times a minute. How many times does it beat in {hrs} hour{'s' if hrs > 1 else ''}?", hr * 60 * hrs, "", [hr * hrs, hr * 60, hr * 3600 * hrs],
             f"Number of beats = {hr} × 60 × {hrs} = {hr * 60 * hrs}.")


@family(B, 11, "Breathing and Exchange of Gases", "Respiratory volumes and capacities", "easy", n=800)
def b11_lungs(r):
    tv, irv, erv, rv = r.pick([400, 450, 500, 550, 600]), r.int(2500, 3300, 100), r.int(1000, 1300, 50), r.int(1000, 1300, 50)
    data = f"tidal volume = {tv} mL, inspiratory reserve volume = {irv} mL, expiratory reserve volume = {erv} mL and residual volume = {rv} mL"
    name, v, how = r.pick([("inspiratory capacity", tv + irv, f"TV + IRV = {tv} + {irv}"), ("expiratory capacity", tv + erv, f"TV + ERV = {tv} + {erv}"), ("functional residual capacity", erv + rv, f"ERV + RV = {erv} + {rv}"),
                           ("vital capacity", tv + irv + erv, f"TV + IRV + ERV = {tv} + {irv} + {erv}"), ("total lung capacity", tv + irv + erv + rv, f"TV + IRV + ERV + RV = {tv} + {irv} + {erv} + {rv}")])
    if r.chance(0.18):
        rate = r.int(12, 18)
        return Q(f"A person breathes {rate} times a minute with a tidal volume of {tv} mL. How much air does the person breathe in per minute?", tv * rate, "mL", [tv + rate, tv * rate // 2, tv * 60],
                 f"Volume of air breathed per minute = tidal volume × breathing rate = {tv} × {rate} = {tv * rate} mL.")
    return Q(f"For a person, {data}. Find the {name}.", v, "mL", [x for x in (tv + irv, tv + erv, erv + rv, tv + irv + erv, tv + irv + erv + rv, irv + erv) if x != v][:4], f"{name.capitalize()} = {how} = {v} mL.")


@family(B, 11, "Excretory Products and their Elimination", "Glomerular filtration", "easy", n=330)
def b11_kidney(r):
    t = r.int(1, 3)
    gfr = r.pick([100, 110, 120, 125, 130])
    if t == 1:
        hrs = r.pick([1, 2, 6, 12, 24])
        v = F(gfr * 60 * hrs, 1000)
        return Q(f"The glomerular filtration rate of a person is {gfr} mL per minute. How much filtrate is formed in {hrs} hour{'s' if hrs > 1 else ''}?", v, "L", [v * 1000 / 60, v / hrs if hrs > 1 else v * 2, v * 10],
                 f"Filtrate formed = {gfr} mL/min × 60 × {hrs} = {gfr * 60 * hrs} mL = {nf(v)} L.")
    if t == 2:
        filt, urine = r.pick([150, 160, 170, 180, 200]), r.pick([1, 1.2, 1.5, 1.6, 1.8, 2])
        pc = sig(100 * (filt - urine) / filt, 3)
        return Q(f"The kidneys of a person form {filt} L of filtrate in a day, but only {nf(urine)} L of urine is passed. What percentage of the filtrate is reabsorbed?", pc, "%",
                 [sig(100 * urine / filt, 3), 90, sig(100 * (filt - urine) / filt - 5, 3)], f"Volume reabsorbed = {filt} − {nf(urine)} = {nf(filt - urine)} L. Percentage reabsorbed = ({nf(filt - urine)}/{filt}) × 100 {eqs(pc)} {nf(pc)}%.")
    flow = r.pick([1000, 1100, 1200, 1250, 1300])
    out = r.pick([5000, 5500, 6000, 5200, 6500])
    pc = sig(100 * flow / out, 3)
    return Q(f"The kidneys receive {flow} mL of blood per minute when the cardiac output is {out} mL per minute. What percentage of the cardiac output goes to the kidneys?", pc, "%",
             [sig(100 * out / flow / 10, 3), sig(float(pc) / 2, 3), sig(float(pc) * 2, 3)], f"Percentage = ({flow}/{out}) × 100 {eqs(pc)} {nf(pc)}%.")


@family(B, 11, "Biomolecules", "Counting in proteins and nucleic acids", "easy", n=450)
def b11_biomolecules(r):
    t = r.int(1, 4)
    n = r.int(2, 600)
    if t == 1:
        return Q(f"A polypeptide chain is made up of {n} amino acids. How many peptide bonds does it contain?", n - 1, "", [n, n + 1, 2 * n], f"{n} amino acids in a chain are joined by {n} − 1 = {n - 1} peptide bonds.")
    if t == 2:
        n2 = r.int(5, 60) * 10
        return Q(f"A protein is made up of {n2} amino acid residues. Taking the average mass of an amino acid residue as 110 Da, estimate the molecular mass of the protein.", 110 * n2, "Da",
                 [100 * n2, 110 * (n2 - 1), 128 * n2], f"Molecular mass ≈ number of residues × 110 = {n2} × 110 = {110 * n2} Da.")
    if t == 3:
        nt = r.int(2, 80) * 10
        return Q(f"A single strand of DNA is {nt} nucleotides long. How many phosphodiester bonds join its nucleotides?", nt - 1, "", [nt, nt + 1, 2 * nt],
                 f"Each phosphodiester bond joins two neighbouring nucleotides, so {nt} nucleotides are joined by {nt - 1} bonds.")
    k = r.int(2, 30)
    return Q(f"How many molecules of water are released when {k} glucose molecules are joined by glycosidic bonds into a straight chain?", k - 1, "", [k, k + 1, 2 * k],
             f"One molecule of water is released for each glycosidic bond formed. {k} glucose units need {k - 1} bonds, so {k - 1} molecules of water are released.")


# ----------------------------------------------------------------------------- class 10
@family(B, 10, "Heredity", "Mendel's experiments", "easy", n=650)
def b10_heredity(r):
    t = r.int(1, 4)
    dom, rec, what, trait = r.pick(TRAITS)
    N = r.int(1, 50) * 40
    if t == 1:
        ask = r.chance()
        v = N * 3 // 4 if ask else N // 4
        return Q(f"Mendel crossed pure {dom} and pure {rec} {what.split()[0]} plants and allowed the F₁ plants to self-pollinate. Out of {N} F₂ plants, how many are expected to be {dom if ask else rec}?",
                 v, "", [N // 4 if ask else N * 3 // 4, N // 2, N], f"In F₂ the ratio of {dom} to {rec} is 3 : 1. Expected number of {dom if ask else rec} plants = ({'3' if ask else '1'}/4) × {N} = {v}.")
    if t == 2:
        N2 = r.int(1, 30) * 160
        cls, num = r.pick([("round and yellow", 9), ("round and green", 3), ("wrinkled and yellow", 3), ("wrinkled and green", 1)])
        return Q(f"In a dihybrid cross between pea plants with round yellow seeds and plants with wrinkled green seeds, {N2} seeds are obtained in the F₂ generation. "
                 f"How many of them are expected to be {cls}?", N2 * num // 16, "", [N2 * x // 16 for x in (9, 3, 1, 4) if x != num], f"The F₂ ratio is 9 : 3 : 3 : 1. Expected number of {cls} seeds = ({num}/16) × {N2} = {N2 * num // 16}.")
    if t == 3:
        v = N // 2
        return Q(f"In the F₂ generation of a monohybrid cross between pure {dom} and pure {rec} pea plants, {N} plants are obtained. How many of them are expected to be hybrid (heterozygous)?",
                 v, "", [N // 4, N * 3 // 4, N], f"The F₂ genotypes are in the ratio 1 : 2 : 1, so half the plants are heterozygous: {N}/2 = {v}.")
    k = r.int(2, 6)
    ask = r.pick(["all girls", "all boys"])
    return Q(f"A couple has {k} children. Assuming that a boy and a girl are equally likely at each birth, what is the probability that the children are {ask}?", F(1, 2 ** k), "",
             [F(1, 2), F(1, k) if F(1, k) != F(1, 2 ** k) else F(1, k + 1), F(1, 2 ** (k - 1))], f"The probability of a {'girl' if 'girl' in ask else 'boy'} at each birth is 1/2, so for {k} births it is (1/2){sup(k)} = {fr(F(1, 2 ** k))}.", frac=True)


@family(B, 10, "Our Environment", "Flow of energy in a food chain", "easy", n=450)
def b10_environment(r):
    chain = r.pick([["grass", "grasshopper", "frog", "snake"], ["grass", "deer", "tiger"], ["plants", "insects", "small fish", "large fish"], ["grass", "rabbit", "fox"],
                    ["wheat", "rat", "snake", "hawk"], ["phytoplankton", "zooplankton", "small fish", "bird"], ["grass", "goat", "man"]])
    k = r.int(1, len(chain) - 1)
    if r.chance():
        E0 = r.pick([1000, 2000, 5000, 8000, 10000, 20000, 40000, 50000, 100000])
        v = F(E0, 10 ** k)
        return Q(f"In the food chain {' → '.join(chain)}, the {chain[0]} {'has' if chain[0] in ('grass', 'wheat') else 'have'} {E0} J of energy. How much energy is available to the {chain[k]}, according to the ten per cent law?",
                 v, "J", [F(E0, 10 ** (k + 1)), F(E0, 10 ** (k - 1)) if k > 1 else F(E0, 100), F(E0 * k, 10) if F(E0 * k, 10) != v else v * 5],
                 f"Only 10% of the energy is passed on at each step. After {k} step{'s' if k > 1 else ''}, energy = {E0} × (1/10){sup(k) if k > 1 else ''} = {nf(v)} J.")
    E = r.pick([1, 2, 4, 5, 10, 20, 50, 100])
    return Q(f"In the food chain {' → '.join(chain)}, the {chain[k]} {'gets' if chain[k] in ('tiger', 'fox', 'man', 'hawk', 'snake', 'frog', 'bird', 'rat', 'deer', 'goat', 'rabbit', 'grasshopper') else 'get'} {E} kJ of energy. "
             f"How much energy was present in the {chain[0]}, according to the ten per cent law?", E * 10 ** k, "kJ", [E * 10 ** (k + 1), E * 10 ** (k - 1) if k > 1 else E * 100, E * 10 * k if E * 10 * k != E * 10 ** k else E * 5],
             f"Going back {k} step{'s' if k > 1 else ''} multiplies the energy by 10 each time: {E} × {10 ** k} = {E * 10 ** k} kJ.")
