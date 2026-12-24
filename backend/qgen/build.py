"""Builds the pack of generated practice questions and checks every question.

    python -m qgen.build bank_packs/<name>.zip           the whole pack
    python -m qgen.build --show [family-prefix]           one question of each family, to read
"""
from __future__ import annotations

import collections
import hashlib
import importlib
import json
import re
import sys
import zipfile
from pathlib import Path

import bank_pack_check as chk
from . import core

MODULES = ["m9", "m9g", "m10", "m10g", "m11", "m11g", "m12", "phy9", "phy11", "phy12", "chem9", "chem11", "chem12", "bio"]
FAMILY_MAX = 2200          # questions of one family (one kind of problem) in the pack
SCALE = 1.6                # how far each family's own estimate of its useful variety is stretched


def load_families(only=None):
    """Every family (they register themselves when their module is first imported), or those whose name or
    module starts with one of the prefixes in only."""
    for m in MODULES:
        importlib.import_module(f"qgen.{m}")
    names = [f.name for f in core.FAMILIES]
    dup = [n for n, c in collections.Counter(names).items() if c > 1]
    if dup:
        raise ValueError(f"family names used twice: {dup}")
    return [f for f in core.FAMILIES if not only or any(f.name.startswith(p) or f.fn.__module__.endswith("." + p) for p in only)]


class _MemFigures(chk.Figures):
    def __init__(self, files: dict):
        super().__init__(Path("."))
        self.files = files

    def _check_file(self, p: Path):
        rel = p.as_posix().lstrip("./")
        if rel not in self.files:
            return [f"{p.name}: file not found"], [], False
        return self.check_raw(p.name, self.files[rel])


def existing_keys() -> set:
    """Texts of the questions the app already has (the main pack and the hand-written bank), as the checker
    compares them. The practice pack does not repeat any of them."""
    import bank_pack
    import bank_v2
    keys = {chk.norm_key(d["text"]) for d in bank_v2.build()}
    if bank_pack.PACK_FILE.is_file():
        keys.update(chk.norm_key(r["question"]) for r in bank_pack.iter_records(bank_pack.PACK_FILE))
    return keys


def generate(families, per=None, log=None, skip=()):
    """(records, {figure path: bytes}, {family: count}). Every record has passed the pack checker.
    skip: question texts (norm_key) that must not be made again."""
    seen, records, figs, counts = set(skip), [], {}, {}
    checker = _MemFigures(figs)
    for fam in families:
        want = min(per or int(fam.n * SCALE), FAMILY_MAX)
        got = i = 0
        while got < want and i < want * 12 + 60:
            rec = core.make(fam, i)
            i += 1
            if rec is None:
                continue
            key = chk.norm_key(rec["question"])
            if key in seen:
                continue
            svg = rec.pop("_svg", None)
            if svg:
                raw = svg.encode("utf-8")
                rec["figure"] = f"figures/gen/{hashlib.sha1(raw).hexdigest()[:16]}.svg"
                figs[rec["figure"]] = raw
            errs = []
            chk.check_record(rec, errs.append, lambda m: None, checker)
            if errs:
                raise ValueError(f"{fam.name}: {errs[0]} — {json.dumps(rec, ensure_ascii=False)[:500]}")
            seen.add(key)
            records.append(rec)
            got += 1
        counts[fam.name] = got
        if log and got < want * 0.6:
            log(f"  {fam.name}: only {got} of {want} (after {i} draws)")
    used = {r["figure"] for r in records if r.get("figure")}
    return records, {k: v for k, v in figs.items() if k in used}, counts


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def write_zip(records, figs, out: Path, name: str):
    files = collections.defaultdict(list)
    for r in records:
        files[f"{chk.EXAMS[r['exam']]}/{slug(r['subject'])}/{r['class']}-{slug(r['chapter'])}.jsonl"].append(r)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in sorted(files):
            z.writestr(zipfile.ZipInfo(path, (2026, 12, 25, 0, 0, 0)),
                       "\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in files[path]) + "\n",
                       zipfile.ZIP_DEFLATED, 9)
        for path in sorted(figs):
            z.writestr(zipfile.ZipInfo(path, (2026, 12, 25, 0, 0, 0)), figs[path], zipfile.ZIP_DEFLATED, 9)
    by_exam = collections.Counter(r["exam"] for r in records)
    by_subject = collections.Counter(r["subject"] for r in records)
    man = {"pack": name, "total": len(records), "by_exam": dict(sorted(by_exam.items())),
           "by_subject": dict(sorted(by_subject.items())), "families": len({r["family"] for r in records}),
           "question_figures": sum(1 for r in records if r.get("figure")), "solution_animations": 0,
           "svg_files": len(figs), "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
    out.with_suffix(".json").write_text(json.dumps(man, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return man


def show(prefixes):
    fams = load_families(prefixes or None)
    recs, figs, counts = generate(fams, per=2)
    by = collections.defaultdict(list)
    for r in recs:
        by[r["family"]].append(r)
    for fam in fams:
        for r in by[fam.name][:1]:
            opt = " | ".join(f"{'*' if 'ABCD'[i] == r['answer'] else ''}{o}" for i, o in enumerate(r["options"])) or f"ans {r['answer']}"
            print(f"[{fam.name} · {r['exam']} {r['type']}{' · FIG' if r.get('figure') else ''}] {r['question']}\n     {opt}\n     ⇒ {r['solution']}")
    print(f"{len(fams)} families")
    return recs, figs


def main(argv):
    if argv and argv[0] == "--show":
        show(argv[1:])
        return 0
    out = Path(argv[0])
    fams = load_families()
    recs, figs, counts = generate(fams, log=print, skip=existing_keys())
    man = write_zip(recs, figs, out, out.stem)
    print(json.dumps(man, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
