"""FNJEE question bank, version 2 (written Dec 2026 to replace the imported bank whose pictures
and answer keys were unreliable). Every question is plain text + formulas — no pictures — with an
answer and a worked solution.

Each data module has EXAM, SUBJECT (or None when rows carry their own), CODE and QS: a list of rows.

  MCQ        (class, chapter, topic, difficulty, text, [four options], "A".."D", solution[, "=expr"])
  Integer    (class, chapter, topic, difficulty, text, "answer", solution[, "=expr"])
  Subjective (class, chapter, marks, text, model_answer)            (module.SUBJECTIVE = True)

  Modules with SUBJECT = None put the subject first in every row.

difficulty: "e" easy, "m" medium, "h" hard. Formulas use $...$ (KaTeX).
"=expr" is an arithmetic check: build() evaluates it and compares it with the number in the keyed
option (or with the integer answer), so a wrong key or a slip in the numbers fails the build.

Options are written with the key wherever it was natural to write it; build() then puts the four
options in a fixed pseudo-random order (derived from the question id, so it never changes between
runs) to spread the correct letters evenly. Solutions therefore never refer to an option by letter.
"""
from __future__ import annotations

import hashlib
import importlib
import math
import re
from datetime import datetime, timezone

MODULES = ["neet_physics", "neet_chemistry", "neet_biology", "jee_physics", "jee_chemistry", "jee_maths",
           "foundation", "board"]
SERIES = "fnjee-v2"
SOURCE = "FNJEE question bank 2026"
ID_PREFIX = "fb2-"
_DIFF = {"e": "easy", "m": "medium", "h": "hard"}
_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
_MATH = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
# "none of these", "all of the above", "both of these" must stay the last option.
_STAYS_LAST = re.compile(r"^\s*(none|all|both|neither|any)\s+(of\b|the\s+above|these\b)", re.I)
_LETTER_REF = re.compile(r"\boptions?\s*\(?[A-D]\)?(?![a-z])|\(\s*[A-D]\s*\)\s+is\s+(correct|wrong|right)|\bboth\s+\(?[A-D]\)?\s+and\s+\(?[A-D]\)?(?![a-z])")


def first_number(text: str):
    """The first number written in an option: '2.5 m/s²', '−3.4 eV', '1 × 10⁻⁵ T', '$2\\times10^{-4}$ m', '1/8'."""
    s = str(text).replace("−", "-").replace("–", "-").replace(",", "").replace("\\,", "")
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*(?:×|\\times|x)\s*10\s*(?:\^\s*\{?\s*(-?\d+)\s*\}?|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+))", s)
    if m:
        exp = m.group(2) if m.group(2) is not None else m.group(3).translate(_SUP)
        return float(m.group(1)) * 10 ** int(exp)
    m = re.search(r"(-?)\s*\\d?frac\{(-?\d+(?:\.\d+)?)\}\{(\d+(?:\.\d+)?)\}", s)
    if m:
        return (-1 if m.group(1) else 1) * float(m.group(2)) / float(m.group(3))
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)", s)
    if m:
        return float(m.group(1)) / float(m.group(2))
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group(0)) if m else None


def _check(expr: str, shown, where: str):
    want = eval(expr[1:], {"__builtins__": {}}, _MATH)  # noqa: S307 - our own constant strings
    got = first_number(shown)
    if got is None or not math.isclose(float(want), got, rel_tol=0.011, abs_tol=1e-9):
        raise ValueError(f"{where}: check {expr} = {want}, but the keyed answer shows {shown!r}")


def _h(*parts) -> str:
    return hashlib.sha1(":".join(str(p) for p in parts).encode()).hexdigest()


def _shuffled(code: str, i: int, opts: list, ans: str):
    """Options in a fixed pseudo-random order + the new letter of the correct one.

    Every run of four questions in a module gets its keys on A, B, C and D once each (in an order
    that depends on the module), so the letters are spread evenly without an obvious pattern."""
    correct = "ABCD".index(ans)
    n = 3 if _STAYS_LAST.match(opts[3]) else 4            # a pinned "none of these" keeps its place
    others = sorted((j for j in range(n) if j != correct), key=lambda j: _h(code, i, j))
    if correct < n:
        block = sorted(range(4), key=lambda j: _h(code, "block", (i - 1) // 4, j))
        others.insert(block[(i - 1) % 4] % n, correct)
    order = others + list(range(n, 4))
    return [opts[j] for j in order], "ABCD"[order.index(correct)]


def _doc(mod, i: int, row: tuple) -> dict:
    name = mod.__name__.split(".")[-1]
    where = f"{name} #{i}"
    if getattr(mod, "SUBJECT", None) is None:
        subject, row = row[0], row[1:]
    else:
        subject = mod.SUBJECT
    qid = f"{ID_PREFIX}{mod.CODE}-{i:03d}"
    base = {"id": qid, "subject": subject, "exam": mod.EXAM, "language": "English", "status": "approved",
            "source": SOURCE, "series": SERIES, "tags": [], "hint": "", "image_url": None}

    if getattr(mod, "SUBJECTIVE", False):
        cls, chapter, marks, text, answer = row
        if len(answer.strip()) < 40:
            raise ValueError(f"{where}: model answer is too short")
        topic = f"{'Long' if marks >= 5 else 'Short'} answer ({marks} marks)"
        return {**base, "type": "subjective", "student_class": cls, "chapter": chapter, "topic": topic,
                "difficulty": "medium", "marks": float(marks), "negative_marks": 0.0, "text": text.strip(),
                "options": [], "correct": [], "explanation": answer.strip()}

    cls, chapter, topic, diff, text = row[:5]
    base.update({"student_class": cls, "chapter": chapter, "topic": topic, "difficulty": _DIFF[diff],
                 "marks": 4.0, "negative_marks": 1.0, "text": text.strip()})

    if isinstance(row[5], str):                       # integer-answer question
        answer, expl = row[5], row[6]
        check = row[7] if len(row) == 8 else None
        if not re.fullmatch(r"-?\d+", answer):
            raise ValueError(f"{where}: integer answer expected, got {answer!r}")
        if check:
            _check(check, answer, where)
        return {**base, "type": "integer", "options": [], "correct": [answer], "explanation": expl.strip(),
                "numerical_validation": {"integerOnly": True, "allowDecimal": False,
                                         "allowNegative": answer.startswith("-"), "maxDecimalPlaces": 0,
                                         "maxLength": 8}}

    opts, ans, expl = row[5], row[6], row[7]
    check = row[8] if len(row) == 9 else None
    if not isinstance(opts, list) or len(opts) != 4 or len({o.strip() for o in opts}) != 4:
        raise ValueError(f"{where}: needs four different options")
    if ans not in ("A", "B", "C", "D"):
        raise ValueError(f"{where}: answer must be A-D")
    if check:
        _check(check, opts["ABCD".index(ans)], where)
    if any(_STAYS_LAST.match(o) for o in opts[:3]):
        raise ValueError(f"{where}: 'none/all/both of these' must be the last option")
    for piece in [expl, *opts]:
        if _LETTER_REF.search(piece):
            raise ValueError(f"{where}: refers to an option by letter: {piece[:60]!r}")
    opts, ans = _shuffled(mod.CODE, i, [o.strip() for o in opts], ans)
    return {**base, "type": "mcq_single", "options": opts, "correct": [ans], "explanation": expl.strip()}


def build(modules=None) -> list:
    """All questions as database documents (without created_at). Raises ValueError on any faulty row."""
    import taxonomy
    out, seen_text = [], {}
    for name in (modules or MODULES):
        mod = importlib.import_module(f"bank_v2.{name}")
        for i, row in enumerate(mod.QS, start=1):
            doc = _doc(mod, i, row)
            where = f"{name} #{i}"
            cls, subject = doc["student_class"], doc["subject"]
            if subject not in taxonomy.SUBJECTS:
                raise ValueError(f"{where}: unknown subject {subject!r}")
            if cls in taxonomy.CLASSES:
                if doc["chapter"] not in taxonomy.SYLLABUS[subject][cls]:
                    raise ValueError(f"{where}: {doc['chapter']!r} is not a Class {cls} {subject} chapter")
            elif cls not in ("9", "10"):
                raise ValueError(f"{where}: class must be 9, 10, 11 or 12")
            for field in [doc["text"], doc["explanation"], *doc["options"]]:
                if not field.strip():
                    raise ValueError(f"{where}: empty text")
                if field.count("$") % 2:
                    raise ValueError(f"{where}: unbalanced $ in {field[:60]!r}")
            key = re.sub(r"\W+", "", doc["text"].lower())
            if key in seen_text:
                raise ValueError(f"{where}: same question text as {seen_text[key]}")
            seen_text[key] = where
            out.append(doc)
    return out


def documents() -> list:
    now = datetime.now(timezone.utc).isoformat()
    return [{**d, "created_at": now, "updated_at": now} for d in build()]
