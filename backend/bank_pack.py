"""The FNJEE question pack (bank_packs/*.zip): 1.5 lakh questions for all 7 exams, with SVG figures.

The pack was written with an AI model in Dec 2026 against bank_pack_check (the same checker that
was given to the model) and cleaned here before it was committed. It is loaded by bank_reset when
the admin presses "Replace question bank".

A pack is a zip with one JSON object per line in <exam>/<subject>/<class>-<chapter>.jsonl and the SVG
files under figures/. See bank_pack_check.py for the record format.
"""
from __future__ import annotations

import hashlib
import json
import re
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import bank_pack_check as chk

PACK_DIR = Path(__file__).parent / "bank_packs"
PACK_NAME = "fnjee-pack-2026-12"
PACK_FILE = PACK_DIR / f"{PACK_NAME}.zip"
SOURCE = "FNJEE question bank, Dec 2026"
# The practice pack (made by qgen: worked numericals and geometry with figures). It is ADDED to the bank
# ("Add practice questions" in the admin panel) and is also loaded after the main pack on a full replace.
ADDED_NAME = "fnjee-practice-2026-12"
ADDED_FILE = PACK_DIR / f"{ADDED_NAME}.zip"
ADDED_SOURCE = "FNJEE practice questions, Dec 2026"
FAMILY_MAX = 2200            # questions of one kind (the same problem with other numbers) in the practice pack

# (exam, type) -> (marks, negative marks): the pattern of each exam.
MARKS = {
    ("NEET", "mcq_single"): (4, 1),
    ("JEE Main", "mcq_single"): (4, 1), ("JEE Main", "integer"): (4, 1),
    ("JEE Advanced", "mcq_single"): (3, 1), ("JEE Advanced", "mcq_multi"): (4, 2),
    ("JEE Advanced", "numerical"): (4, 0), ("JEE Advanced", "integer"): (4, 0),
    ("Foundation", "mcq_single"): (4, 1),
    ("Olympiad", "mcq_single"): (4, 0),
    ("CUET", "mcq_single"): (5, 1),
}
_SHELL = re.compile(r"^(Consider the following statements|Read the following statements|Read the statements given below"
                    r"|Examine the statements given below)", re.I)
# Every question built on one of the fixed frames ("Given below are two statements…", "Consider the following
# statements…", Assertion–Reason, Match List…). 87 % of this pack is one of these, and students spot the
# repetition, so papers and automatic sets keep them to a small share (tag "template").
_TEMPLATE = re.compile(r"^(given below are two statements|consider the following statements|read the (following )?statements"
                       r"|read the statements given below|examine the (following )?statements|examine the statements given below"
                       r"|state whether each|complete each of the following|match list|assertion\b"
                       r"|the following statements refer to|select all the correct statements|mark each correct statement)", re.I)
TEMPLATE_STYLES = ("statements", "assertion_reason", "match")
# tags that mark a template question: "template" on packs loaded from now on, the rest on the bank already live
TEMPLATE_TAGS = ["template", "statement-set", "statements", "assertion-reason", "match"]
RETIRED_FILE = PACK_DIR / f"{PACK_NAME}.retired.txt"
_retired: dict = {}


def is_template(text: str, style: str | None = None) -> bool:
    return (style or "direct") in TEMPLATE_STYLES or bool(_TEMPLATE.match((text or "").strip()))


def frame_of(text: str) -> str:
    """The first five words of a question, to keep look-alike questions ("Which of these elements is the…")
    from piling up in one paper."""
    return " ".join(re.sub(r"[^A-Za-z ]", " ", text or "").lower().split()[:5])


def retired() -> dict:
    """{question id: reason} — questions of the pack kept out of students' papers (doubtful key, two options that
    mean the same, a stem that is a sentence fragment). Listed by tools/find_pack_defects.py."""
    if not _retired and RETIRED_FILE.exists():
        for line in RETIRED_FILE.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                qid, _, why = line.partition("\t")
                _retired[qid.strip()] = why.strip() or "needs a check"
    return _retired
_FACT = re.compile(r"\((?:i|ii|iii|iv|v|vi|P|Q|R|S)\) (.{12,200}?)(?= \((?:i|ii|iii|iv|v|vi|P|Q|R|S)\) "
                   r"| (?:Identify|Which|How many|Select|Choose)\b|$)", re.S)


def pack_file() -> Path:
    return PACK_FILE


_MANIFEST_CACHE: dict = {}


def added_pack() -> Path | None:
    """The practice pack, if this build of the app ships one."""
    return ADDED_FILE if ADDED_FILE.is_file() else None


def manifest(path: Path | None = None) -> dict:
    """Counts written next to the zip when the pack was made (used for the admin preview); without that file
    they are counted from the zip once."""
    path = path or pack_file()
    p = path.with_suffix(".json")
    if p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    if not path.is_file():
        return {"pack": path.stem, "total": 0, "by_exam": {}}
    key = (str(path), path.stat().st_mtime)
    if key not in _MANIFEST_CACHE:
        by_exam, by_subject, kinds, figs, sols = {}, {}, set(), 0, 0
        for r in iter_records(path):                # a faulty pack is reported by check(), not here
            by_exam[r.get("exam") or "?"] = by_exam.get(r.get("exam") or "?", 0) + 1
            by_subject[r.get("subject") or "?"] = by_subject.get(r.get("subject") or "?", 0) + 1
            kinds.add(r.get("family"))
            figs += bool(r.get("figure"))
            sols += bool(r.get("solution_figure"))
        _MANIFEST_CACHE[key] = {"pack": path.stem, "total": sum(by_exam.values()), "by_exam": by_exam, "by_subject": by_subject,
                                "families": len(kinds - {None}), "question_figures": figs, "solution_animations": sols}
    return _MANIFEST_CACHE[key]


def _members(z: zipfile.ZipFile):
    return sorted(n for n in z.namelist() if n.endswith(".jsonl") and not any(x.startswith("_") for x in n.split("/")))


class _ZipFigures(chk.Figures):
    """The checker's figure rules, reading the SVGs from the zip."""

    def __init__(self, z: zipfile.ZipFile):
        super().__init__(Path("."))
        self.z, self.names = z, set(z.namelist())

    def _check_file(self, p: Path):
        rel = p.as_posix().lstrip("./")
        if rel not in self.names:
            return [f"{p.name}: file not found in figures/"], [], False
        return self.check_raw(p.name, self.z.read(rel))


def check(path: Path | None = None) -> dict:
    """Run the full checker over the pack. Raises ValueError with the first problems if anything is wrong,
    so that nothing is deleted when the pack is faulty. Returns counts."""
    path = path or pack_file()
    if not path.is_file():
        raise ValueError(f"question pack not found: {path.name}")
    errors, seen, total = [], {}, 0
    variants: dict = {}
    families: dict = {}
    with zipfile.ZipFile(path) as z:
        figs = _ZipFigures(z)
        for name in _members(z):
            for n, line in enumerate(z.read(name).decode("utf-8").splitlines(), 1):
                if not line.strip():
                    continue
                where, errs = f"{name}:{n}", []
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    errors.append(f"{where}: not valid JSON")
                    continue
                info = chk.check_record(rec, errs.append, lambda m: None, figs)
                errors.extend(f"{where}: {m}" for m in errs)
                if not info:
                    continue
                total += 1
                key = chk.norm_key(info["question"])
                if key in seen:
                    errors.append(f"{where}: same question as {seen[key]}")
                seen[key] = where
                fam = rec.get("family")
                if fam:                             # a practice pack: so many of one kind of problem, and no more
                    families[fam] = families.get(fam, 0) + 1
                    if families[fam] == FAMILY_MAX + 1:
                        errors.append(f"{where}: more than {FAMILY_MAX} questions of the kind {fam}")
                else:
                    tk = (info["exam"], chk.template_key(info["question"]))
                    variants[tk] = variants.get(tk, 0) + 1
                    if variants[tk] == chk.MAX_VARIANTS + 1:
                        errors.append(f"{where}: more than {chk.MAX_VARIANTS} copies with only numbers changed")
                if len(errors) > 20:
                    break
    if errors:
        raise ValueError(f"question pack has {len(errors)}+ problems, e.g. " + "; ".join(errors[:5]))
    return {"questions": total, "families": len(families)}


def save_figures(media_dir: Path, path: Path | None = None) -> dict:
    """Write every SVG of the pack to the media folder (name = content hash) → {figures/... : /api/media/<hash>.svg}."""
    path = path or pack_file()
    media_dir = Path(media_dir)
    media_dir.mkdir(parents=True, exist_ok=True)
    urls = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not (name.startswith("figures/") and name.endswith(".svg")):
                continue
            raw = z.read(name)
            fname = hashlib.sha256(raw).hexdigest()[:24] + ".svg"
            dest = media_dir / fname
            if not dest.exists():
                tmp = dest.with_suffix(".svg.tmp")
                tmp.write_bytes(raw)
                tmp.replace(dest)
            urls[name] = "/api/media/" + fname
    return urls


def facts_of(question: str) -> list:
    """Short keys of the statements in a statement-type question (to avoid the same statement twice in a paper)."""
    return [hashlib.sha1(chk.norm_key(m).encode()).hexdigest()[:10] for m in _FACT.findall(question)]


def to_doc(rec: dict, urls: dict, now: str, series: str = PACK_NAME, source: str = SOURCE) -> dict:
    """One pack record → one question document of the app."""
    exam, qtype, style = rec["exam"], rec["type"], rec.get("style") or "direct"
    opts = rec.get("options") or []
    qid = "fq-" + hashlib.sha1(f"{exam}|{chk.norm_key(rec['question'])}|{'|'.join(opts)}".encode()).hexdigest()[:16]
    if qtype == "subjective":
        marks, neg = float(rec["marks"]), 0.0
    else:
        marks, neg = (float(x) for x in MARKS[(exam, qtype)])
    if qtype == "mcq_multi":
        correct = list(rec["answer"])
    elif qtype in ("integer", "numerical"):
        correct = [rec["answer"]]
    elif qtype == "subjective":
        correct = []
    else:
        correct = [rec["answer"]]
    tags = [] if style == "direct" else [style.replace("_", "-")]
    if _SHELL.match(rec["question"]):
        tags.append("statement-set")
    if is_template(rec["question"], style):
        tags.append("template")
    doc = {
        "id": qid, "type": qtype, "style": style, "subject": rec["subject"], "chapter": rec["chapter"],
        "topic": rec.get("topic") or "", "difficulty": rec.get("difficulty") or "medium",
        "marks": marks, "negative_marks": neg, "text": rec["question"], "options": opts, "correct": correct,
        "explanation": rec["solution"], "hint": "", "language": "English",
        "image_url": urls.get(rec["figure"]) if rec.get("figure") else None,
        "image_alt": rec.get("figure_alt") or "Question diagram",
        "explanation_image_url": urls.get(rec["solution_figure"]) if rec.get("solution_figure") else None,
        "explanation_image_alt": rec.get("solution_figure_alt") or None,
        "exam": exam, "student_class": rec["class"], "status": "approved", "source": source, "series": series,
        "tags": tags, "created_at": now, "updated_at": now,
    }
    if rec.get("family"):
        doc["family"] = rec["family"]
    if qtype in ("integer", "numerical"):
        ans = rec["answer"]
        doc["numerical_validation"] = {
            "integerOnly": qtype == "integer", "allowDecimal": qtype == "numerical",
            "allowNegative": ans.startswith("-"), "maxDecimalPlaces": 2 if qtype == "numerical" else 0,
            "maxLength": 10, "tolerance": 0.01 if qtype == "numerical" else 0}
    if qtype == "mcq_multi":
        doc["partial_marks_config"] = {"enabled": True, "per_correct": 1}
    why = retired().get(qid)
    if why:                                   # not for students until someone has looked at it
        doc["status"] = "review"
        doc["review_note"] = why
    return doc


def iter_records(path: Path | None = None):
    """Every record of the pack, in a fixed order."""
    with zipfile.ZipFile(path or pack_file()) as z:
        for name in _members(z):
            for line in z.read(name).decode("utf-8").splitlines():
                if line.strip():
                    yield json.loads(line)


def iter_docs(urls: dict, skip_text_keys: set, path: Path | None = None, series: str = PACK_NAME, source: str = SOURCE):
    """Question documents in batches of 2,000, with the small facts the paper planner needs.
    Questions whose text is already in skip_text_keys (the hand-written bank) are left out."""
    now = datetime.now(timezone.utc).isoformat()
    batch, meta, seen = [], [], set()
    for rec in iter_records(path):
        key = chk.norm_key(rec["question"])
        if key in skip_text_keys:
            continue
        doc = to_doc(rec, urls, now, series, source)
        if doc["id"] in seen:
            continue
        seen.add(doc["id"])
        batch.append(doc)
        meta.append(meta_of(doc))
        if len(batch) >= 2000:
            yield batch, meta
            batch, meta = [], []
    if batch:
        yield batch, meta


def meta_of(doc: dict) -> dict:
    template = is_template(doc.get("text") or "", doc.get("style"))
    return {"id": doc["id"], "exam": doc["exam"], "subject": doc["subject"], "class": doc["student_class"],
            "chapter": doc["chapter"], "type": doc["type"], "marks": doc["marks"],
            "shell": template, "frame": "" if template else frame_of(doc.get("text") or ""),
            "ok": (doc.get("status") or "approved") == "approved", "facts": facts_of(doc["text"]),
            "family": doc.get("family") or ""}
