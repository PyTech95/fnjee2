"""The engine behind the generated practice questions (see qgen/__init__.py)."""
from __future__ import annotations

import math
import random
import re
from fractions import Fraction

import bank_pack_check as chk

MINUS = "−"
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
NAMES = ["Ravi", "Asha", "Meena", "Imran", "Kavita", "Arjun", "Neha", "Rohit", "Sana", "Vikram", "Pooja", "Aman",
         "Divya", "Farhan", "Geeta", "Harish", "Isha", "Joseph", "Kiran", "Lata", "Manoj", "Nisha", "Priya", "Rahul",
         "Seema", "Tarun", "Usha", "Varun", "Zoya", "Gurpreet"]
UNIT_WORDS = {"°": "degrees", "%": "per cent", "₹": "rupees", "": ""}
FAMILIES: list = []


class Skip(Exception):
    """These numbers do not make a good question — draw again."""


def need(cond):
    if not cond:
        raise Skip()


# Everyday movers: the top speed (m/s), the greatest pick-up and the hardest braking (m/s²) a question may give
# them. "A scooter moving at 100 m/s" is correct arithmetic and at once looks machine-made.
MOVERS = {"car": (40, 4, 8), "bus": (25, 1.5, 5), "truck": (25, 1.5, 5), "train": (40, 1, 2.5), "motorcycle": (35, 5, 8),
          "scooter": (20, 2.5, 5), "bicycle": (12, 1.5, 3), "cyclist": (12, 1.5, 3), "runner": (9, 3, 3), "jogger": (4, 1.5, 2)}


def realistic(obj: str, speed=0, accel=0, brake=0, cruise=None):
    """Draw again unless the speed (m/s), acceleration and braking suit the mover. cruise: an average speed
    over a long journey, in km/h (kept to about seven-tenths of the top speed)."""
    top, a, b = MOVERS[obj.lower().removeprefix("a ").removeprefix("an ")]
    need(float(speed) <= top and float(accel) <= a and float(brake) <= b)
    if cruise is not None:
        need(float(cruise) <= top * 2.52)


def dp2(*xs):
    """Draw again unless every value has at most two decimal places."""
    for x in xs:
        need(abs(float(x) * 100 - round(float(x) * 100)) < 1e-6)


class Approx(float):
    """A value that was rounded for printing (the solution then says ≈ and an integer answer says 'nearest integer')."""


def sig(x, n=3):
    """x rounded to n significant figures; an Approx when the rounding changed it."""
    x = float(x)
    if x == 0 or math.isnan(x) or math.isinf(x):
        need(x == 0)
        return 0
    y = round(x, n - 1 - math.floor(math.log10(abs(x))))
    if math.isclose(y, x, rel_tol=1e-9):
        return int(round(y)) if abs(y - round(y)) < 1e-9 and abs(y) < 1e15 else y
    return Approx(y)


def eqs(v) -> str:
    return "≈" if isinstance(v, Approx) else "="


# ----------------------------------------------------------------------------- numbers as they are printed
def _plain(x: float, max_dp: int = 4):
    for d in range(0, max_dp + 1):
        k = x * 10 ** d
        if abs(k - round(k)) < 1e-7 * max(1.0, abs(k)):
            s = f"{round(k) / 10 ** d:.{d}f}"
            return "0" if float(s) == 0 else s
    return None


def sup(n) -> str:
    return str(n).translate(SUP)


def nf(x) -> str:
    """A number as printed: 12, 2.5, −0.75, 3 × 10⁸. Raises Skip when it has no short exact form."""
    if isinstance(x, Fraction):
        x = x.numerator if x.denominator == 1 else float(x)
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise TypeError(f"not a number: {x!r}")
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            raise Skip()
        x = float(f"{x:.10g}")                           # 0.000999999999 is 0.001
    ax = abs(x)
    if ax == 0 or 1e-3 <= ax < 1e6:
        s = _plain(float(x))
    else:
        e = math.floor(math.log10(ax))
        m = x / 10 ** e
        if abs(abs(m) - 10) < 1e-9:
            m, e = m / 10, e + 1
        s = _plain(m, 3)
        s = f"{s} × 10{sup(e)}" if s else None
    if s is None:
        raise Skip()
    return s.replace("-", MINUS)


def fr(x) -> str:
    """A fraction as printed: 3/8, 5, −1/2."""
    x = Fraction(x)
    s = str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    return s.replace("-", MINUS)


def withunit(s: str, unit: str) -> str:
    if not unit:
        return s
    if unit == "₹":
        return "₹" + s
    if unit == "units" and s == "1":
        return "1 unit"
    return s + unit if unit in ("°", "%") else f"{s} {unit}"


def pi(x) -> str:
    """A multiple of π as printed: π, 2π, π/2, 3π/4, −π/3."""
    x = Fraction(x)
    if x == 0:
        return "0"
    n, d = abs(x.numerator), x.denominator
    return (MINUS if x < 0 else "") + ("" if n == 1 else str(n)) + "π" + ("" if d == 1 else f"/{d}")


def ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def br(x) -> str:
    """A number, in brackets when it is negative: 3, (−3)."""
    s = nf(x)
    return f"({s})" if s.startswith(MINUS) else s


def tm(c, s, first=True) -> str:
    """A coefficient with its letter: 3k, −k, k (or '+ 3k' / '− k' inside an expression)."""
    a = "" if abs(c) == 1 else nf(abs(c))
    if first:
        return (MINUS if c < 0 else "") + a + s
    return ("− " if c < 0 else "+ ") + a + s


def ex(a, b, v="x") -> str:
    """ax + b as printed inside brackets: 3x − 10, x + 5, 2x."""
    return tm(a, v) if b == 0 else f"{tm(a, v)} {sgn(b)}"


def sgn(c, first=False) -> str:
    """'+ 3' / '− 3' (or '3' / '−3' at the start)."""
    a = nf(abs(c))
    if first:
        return (MINUS if c < 0 else "") + a
    return ("− " if c < 0 else "+ ") + a


def poly(cs, v="x") -> str:
    """[1, -5, 6] → 'x² − 5x + 6' (highest power first)."""
    out, deg = [], len(cs) - 1
    for i, c in enumerate(cs):
        p = deg - i
        if c == 0:
            continue
        sym = "" if p == 0 else v if p == 1 else v + sup(p)
        a = "" if (abs(c) == 1 and p > 0) else nf(abs(c))
        if not out:
            out.append((MINUS if c < 0 else "") + a + sym)
        else:
            out.append(("− " if c < 0 else "+ ") + a + sym)
    return " ".join(out) or "0"


def lin(a, b, x="x", y="y", c=None) -> str:
    """ax + by (= c): '2x − 3y = 7'."""
    parts = []
    for coef, s in ((a, x), (b, y)):
        if coef == 0:
            continue
        k = "" if abs(coef) == 1 else nf(abs(coef))
        parts.append(((MINUS if coef < 0 else "") if not parts else ("− " if coef < 0 else "+ ")) + k + s)
    s = " ".join(parts) or "0"
    return s if c is None else f"{s} = {nf(c)}"


# ----------------------------------------------------------------------------- random draws
class R:
    def __init__(self, seed: str):
        self._r = random.Random(seed)

    def pick(self, seq):
        seq = list(seq)
        return seq[int(self._r.random() * len(seq))]

    def int(self, a, b, step=1):
        return a + step * int(self._r.random() * ((b - a) // step + 1))

    def some(self, seq, k):
        seq = list(seq)
        out = []
        while seq and len(out) < k:
            out.append(seq.pop(int(self._r.random() * len(seq))))
        return out

    def mix(self, seq):
        return self.some(seq, len(list(seq)))

    def chance(self, p=0.5):
        return self._r.random() < p

    def name(self):
        return self.pick(NAMES)

    def names(self, k):
        return self.some(NAMES, k)


# ----------------------------------------------------------------------------- a question
class Q:
    """What a family returns. ans: a number (int / Fraction / float) or, for answers that are not one number
    ('20√3 m', '(2, −3)', '9 : 3 : 3 : 1'), the text itself. wrong: likely wrong answers of the same kind."""

    def __init__(self, text, ans, unit="", wrong=(), sol="", *, fig=None, alt="", check=None, frac=False,
                 only=None, noint=False, level=None, topic=None):
        if type(ans) is float:                           # 0.15 × 35 / 0.01 is 525, not 524.99999999
            ans = float(f"{ans:.10g}")
            ans = int(ans) if ans == int(ans) and abs(ans) < 1e15 else ans
        self.text, self.ans, self.unit, self.wrong, self.sol = text, ans, unit, list(wrong), sol
        self.fig, self.alt, self.check, self.frac = fig, alt, check, frac
        self.only, self.noint, self.level, self.topic = only, noint, level, topic

    @property
    def numeric(self):
        return not isinstance(self.ans, str)

    def show(self, v) -> str:
        if isinstance(v, str):
            return v
        return withunit(fr(v) if self.frac else nf(v), self.unit)


class Family:
    def __init__(self, fn, subject, cls, chapter, topic, level, n):
        self.fn, self.name = fn, fn.__name__
        self.subject, self.cls, self.chapter, self.topic, self.level, self.n = subject, str(cls), chapter, topic, level, n


def family(subject, cls, chapter, topic, level="medium", n=600):
    def deco(fn):
        FAMILIES.append(Family(fn, subject, cls, chapter, topic, level, n))
        return fn
    return deco


# ----------------------------------------------------------------------------- options
def _near(q: Q, rng: R) -> list:
    """More wrong answers when a family gives fewer than three: the right one changed the way a slip would."""
    a = q.ans
    out = []
    if q.frac:
        a = Fraction(a)
        cands = [a / 2, a * 2, 1 - a, a + Fraction(1, a.denominator), a - Fraction(1, a.denominator), a * Fraction(3, 2),
                 Fraction(a.denominator - a.numerator + 1, a.denominator + 1)]
        return [c for c in cands if 0 < c < 1 or not (0 < a < 1)]
    whole = float(a) == round(float(a))
    if whole:
        a = int(round(float(a)))
        step = max(1, 10 ** max(0, len(str(abs(a))) - 2))
        cands = [a + step, a - step, a * 2, a + 2 * step, a - 2 * step, a * 3, a + 5 * step]
        if a % 2 == 0:
            cands.insert(2, a // 2)
    else:
        a = float(a)
        cands = [a * 2, a / 2, a * 1.5, a * 10, a / 10, a * 3, a * 0.8, a * 1.2, a * 4]
    for c in rng.mix(cands):
        if (a > 0 and c <= 0) or (a >= 0 and c < 0):
            continue
        out.append(c)
    return out


def _like(w, a):
    """A wrong value written the way the right one is: no more decimal places / significant figures than it has."""
    a, w = float(a), float(w)
    if a == 0 or w == 0:
        return w
    if abs(a) >= 1e6 or abs(a) < 1e-3 or abs(w) >= 1e6 or abs(w) < 1e-3:
        return sig(w, 3) + 0
    txt = _plain(a) or ""
    dp = len(txt.split(".")[1]) if "." in txt else 0
    y = round(w, dp)
    return int(y) if dp == 0 else y


def options(q: Q, rng: R):
    """(four option texts, letter of the right one)."""
    right = q.show(q.ans)
    seen, wrong = {re.sub(r"\s+", " ", right.lower())}, []
    for w in list(q.wrong) + (_near(q, rng) if q.numeric else []):
        try:
            if q.numeric and not q.frac and not isinstance(w, str):
                w0, w = w, _like(w, q.ans)
                if w == 0 and float(w0) != 0:
                    continue                           # a wrong value that rounds away to nothing
            s = q.show(w)
        except Skip:
            continue
        k = re.sub(r"\s+", " ", s.lower())
        if k in seen:
            continue
        if q.numeric and chk.first_number(s) is not None and chk.first_number(right) is not None \
                and math.isclose(chk.first_number(s), chk.first_number(right), rel_tol=0.02, abs_tol=1e-12):
            continue                                   # too close to the right answer to be a fair wrong one
        seen.add(k)
        wrong.append((s, w))
        if len(wrong) == 3:
            break
    need(len(wrong) == 3)
    items = rng.mix([(right, q.ans, True)] + [(s, w, False) for s, w in wrong])   # the key falls on A–D equally often
    return [t[0] for t in items], "ABCD"[[t[2] for t in items].index(True)]


# ----------------------------------------------------------------------------- one record of the pack
WEIGHTS = {"NEET": [("mcq_single", 30)], "JEE Main": [("mcq_single", 22), ("integer", 8)],
           "JEE Advanced": [("mcq_single", 4), ("integer", 3), ("numerical", 4)],
           "Foundation": [("mcq_single", 34)], "Olympiad": [("mcq_single", 14)], "CUET": [("mcq_single", 12)],
           "Board": [("subjective", 6)]}


def targets(fam: Family) -> list:
    """[(exam, type, weight)] — the exams whose syllabus has this chapter for this class."""
    out = []
    for exam, kinds in WEIGHTS.items():
        group = "JEE" if exam.startswith("JEE") else exam
        if fam.chapter not in chk.CHAPTERS.get(f"{group}|{fam.subject}|{fam.cls}", []):
            continue
        if exam == "JEE Advanced" and fam.level != "hard":
            continue                                   # one-step practice questions are not JEE Advanced material
        out += [(exam, t, w) for t, w in kinds]
    return out


def _unit_hint(text: str, unit: str, extra: str = "") -> str:
    words = "" if unit in ("units", "square units", "cubic units") else UNIT_WORDS.get(unit, unit)
    inside = ", ".join(x for x in ((f"in {words}" if words else ""), extra) if x)
    if not inside:
        return text
    return f"{text[:-1]} ({inside})?" if text.endswith("?") else f"{text} (Answer {inside}.)"


_ONE = re.compile(r"(?<![\d.,/×])\b1 (units|ways|times|electrons|moles|turns)\b(?! (of|in|at|per)\b)")


def _tidy(text: str) -> str:
    """One space between words, and '1 unit' where a count of one was printed with a plural."""
    return _ONE.sub(lambda m: "1 " + m.group(1)[:-1], re.sub(r"\s+", " ", text).strip())


def record(fam: Family, q: Q, exam: str, qtype: str, rng: R) -> dict:
    text = _tidy(q.text)
    rec = {"exam": exam, "subject": fam.subject, "class": fam.cls, "chapter": fam.chapter, "topic": q.topic or fam.topic,
           "difficulty": q.level or fam.level, "type": qtype, "style": "direct", "question": text, "options": [],
           "answer": "", "solution": _tidy(q.sol), "family": fam.name}
    if q.numeric and qtype != "subjective":
        rec["check"] = "=" + (q.check or repr(float(q.ans)))
    if qtype == "mcq_single":
        rec["options"], rec["answer"] = options(q, rng)
    elif qtype == "integer":
        v = float(q.ans)
        need(q.numeric and not q.frac and not q.noint and v == round(v) and 0 <= v <= 99999)
        rec["question"] = _unit_hint(text, q.unit, "to the nearest integer" if isinstance(q.ans, Approx) else "")
        rec["answer"] = str(int(round(v)))
    elif qtype == "numerical":
        v = float(q.ans)
        need(q.numeric and not q.frac and v != round(v) and abs(v * 100 - round(v * 100)) < 1e-7 and abs(v) < 1e5)
        rec["question"] = _unit_hint(text, q.unit, "correct to two decimal places")
        rec["answer"] = f"{v:.2f}".rstrip("0").rstrip(".")
    else:
        del rec["difficulty"], rec["style"]
        rec["marks"] = 2 if fam.level == "easy" else 3
    if q.fig:
        rec["_svg"], rec["figure_alt"] = q.fig, q.alt
    return rec


_BAD_TEXT = re.compile(r"\bNone\b|\bnan\b|\binf\b|\d\.\d{5,}(?![\d…])|\+ −|− −|\+ \+|  |\.\.|\bTrue\b|\bFalse\b|\{[A-Za-z_]|Fraction\(| ,| \.|\( | \)")


def make(fam: Family, i: int):
    """The i-th question of a family as a pack record, or None when this draw gives nothing usable."""
    rng = R(f"{fam.name}|{i}")
    try:
        q = fam.fn(rng)
        if q is None:
            return None
        kinds = [(e, t, w) for e, t, w in targets(fam) if (q.only is None or t in q.only)]
        if not q.numeric or q.frac:
            kinds = [k for k in kinds if k[1] in ("mcq_single", "subjective")]
        need(kinds)
        total = sum(w for _, _, w in kinds)
        x = rng._r.random() * total
        for exam, qtype, w in kinds:
            x -= w
            if x < 0:
                break
        right = q.show(q.ans)
        rec = record(fam, q, exam, qtype, rng)
    except Skip:
        return None
    bare = right if not q.numeric else (fr(q.ans) if q.frac else nf(q.ans))
    for name in ("question", "solution"):
        if _BAD_TEXT.search(rec[name]):
            raise ValueError(f"{fam.name}: odd text in {name}: {rec[name]!r}")
    if bare not in rec["solution"]:
        raise ValueError(f"{fam.name}: the solution does not reach the answer {bare!r}: {rec['solution']!r}")
    if not (16 <= len(rec["question"]) <= 700) or rec["question"][-1] not in "?.)":
        raise ValueError(f"{fam.name}: question length / ending: {rec['question']!r}")
    return rec
