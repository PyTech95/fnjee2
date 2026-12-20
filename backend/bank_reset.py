"""Replace the whole question bank with the FNJEE bank: the hand-written set (bank_v2) and the
question pack for all 7 exams (bank_pack, about 1.5 lakh questions with SVG figures).

Decided on 16 Dec 2026: the imported bank had missing pictures and wrong answer keys, so every
question in it is deleted for good and the clean set is loaded in its place, with ready papers
for NEET, JEE Main, JEE Advanced, Class 9–10, Board, Olympiad and CUET (20 Dec 2026).

What is deleted — nothing of this can be brought back without a database backup:
  * every question of the shared bank (students' own "personal" questions are kept);
  * every paper / test built from it (DPPs, drills, practice and parent tests included);
  * the attempts and results of those tests, revision cards, duels, battles, adaptive sessions;
  * import history and the AI-fix status;
  * picture files in MEDIA_DIR that nothing in the database refers to any more.
What is kept: users, courses, teachers, formula charts, settings, flashcards, mind maps, announcements,
live classes, enquiries, and anything marked personal.
"""
from __future__ import annotations

import asyncio
import logging
import random
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

import bank_pack
import bank_v2

log = logging.getLogger("bank_reset")

STATUS_ID = "bank_reset"
CONFIRM_WORD = "DELETE"
OLD_BANK = {"personal": {"$ne": True}}
_NOT_PERSONAL = {"personal": {"$ne": True}}
_MEDIA_REF = re.compile(r"/api/media/([a-f0-9]{24}\.(?:png|jpg|webp|gif|pdf|svg))")
_MEDIA_NAME = re.compile(r"^[a-f0-9]{24}\.(png|jpg|webp|gif|pdf|svg)$")
_NO_SCAN = {"error_logs", "rate_limits"}          # large, and never hold picture links
_WIPE = ("battles", "duels", "adaptive_sessions", "import_jobs", "import_job_chunks")
_OLD_STATUS_IDS = ["ai_fix_status", "ai_check_status"]
PAPER_PREFIX = "fb2-paper-"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


async def _ids(coll, query: dict) -> list:
    return [d["id"] async for d in coll.find(query, {"_id": 0, "id": 1}) if d.get("id")]


async def status(db) -> Optional[dict]:
    return await db.settings.find_one({"id": STATUS_ID}, {"_id": 0})


async def old_seeds_retired(db) -> bool:
    """After a replace, the old seeded papers (CBSE Biology worksheet, AI-adapted DPPs) must not come back
    when the server restarts."""
    st = await status(db)
    return bool(st and st.get("old_seeds_retired"))


async def preview(db) -> dict:
    """Counts shown to the admin before anything is deleted."""
    kept_tests = await _ids(db.tests, {"personal": True})
    kept_qs = await _ids(db.questions, {"personal": True})
    by_exam: dict = dict(bank_pack.manifest().get("by_exam") or {})
    for d in bank_v2.build():
        by_exam[d["exam"]] = by_exam.get(d["exam"], 0) + 1
    man = bank_pack.manifest()
    return {
        "delete": {
            "questions": await db.questions.count_documents(OLD_BANK),
            "tests": await db.tests.count_documents(_NOT_PERSONAL),
            "attempts": (await db.attempts.count_documents({"test_id": {"$nin": kept_tests}})
                         + await db.cbt_attempts.count_documents({"test_id": {"$nin": kept_tests}})),
            "dpps": await db.dpps.count_documents({"test_id": {"$nin": kept_tests}}),
            "revision_cards": await db.reviews.count_documents({"question_id": {"$nin": kept_qs}}),
        },
        "keep": {
            "personal_questions": await db.questions.count_documents({"personal": True}),
            "personal_tests": len(kept_tests),
            "users": await db.users.count_documents({}),
        },
        "load": {"questions": sum(by_exam.values()), "by_exam": dict(sorted(by_exam.items())),
                 "papers": len(paper_specs()), "figures": man.get("question_figures", 0),
                 "animations": man.get("solution_animations", 0)},
        "confirm_word": CONFIRM_WORD,
    }


# ---------------------------------------------------------------------------------------------
# Ready-made papers built from the new bank
# ---------------------------------------------------------------------------------------------
_PM = {"NEET": "+4 for a correct answer, −1 for a wrong one, 0 if not attempted. Only answers you SAVE are counted.",
       "Foundation": "+4 for a correct answer, −1 for a wrong one, 0 if not attempted.",
       "Olympiad": "+4 for a correct answer. There is no negative marking.",
       "CUET": "+5 for a correct answer, −1 for a wrong one, 0 if not attempted."}
_WRITTEN = ("Write each answer in the box, or write it in your notebook and upload a photo. "
            "A teacher marks the paper; the model answers open with your result.")
_JM_A = ("This section has 20 questions. Each question has four options; only ONE is correct.\n"
         "Marking scheme: +4 for the correct option, −1 for a wrong option, 0 if not attempted.")
_JM_B = ("This section has 5 questions. The answer to each question is an INTEGER; type it with the on-screen keypad.\n"
         "Marking scheme: +4 for the correct answer, −1 for a wrong answer, 0 if not attempted.")
_JA = {1: "Section 1: each question has four options and only ONE is correct.\n"
          "Marking scheme: +3 if correct, −1 if wrong, 0 if not attempted.",
       2: "Section 2: each question has four options; ONE OR MORE are correct.\n"
          "Marking scheme: +4 if all correct options and no wrong option are chosen; +1 for each correct option chosen "
          "when no wrong option is chosen; −2 if any wrong option is chosen.",
       3: "Section 3: the answer is a NUMBER; type it correct to two decimal places with the on-screen keypad.\n"
          "Marking scheme: +4 if correct, 0 otherwise."}
SUBJ3 = ("Physics", "Chemistry", "Mathematics")
SUBJ4 = ("Mathematics", "Physics", "Chemistry", "Biology")


def paper_specs() -> list:
    """Every ready-made paper: (id, title, exam, paper type, minutes, negative marking, description,
    instructions, groups). A group is (section name, (exam, subject, class, type, marks), count, section note);
    None in the filter means "any"."""
    S = []
    for n in range(1, 11):
        S.append((f"neet-full-{n}", f"NEET (UG) — Full-length Paper {n}", "NEET", "full_length", 180, True,
                  "Full NEET pattern: 180 questions in 180 minutes — Physics 45, Chemistry 45, Biology 90.",
                  "180 questions (Physics 45, Chemistry 45, Biology 90) in 180 minutes. " + _PM["NEET"],
                  [(s, ("NEET", s, None, None, None), k, None) for s, k in (("Physics", 45), ("Chemistry", 45), ("Biology", 90))]))
    for s, k in (("Physics", 45), ("Chemistry", 45), ("Biology", 90)):
        for n in range(1, 6):
            S.append((f"neet-{s.lower()}-{n}", f"NEET {s} — Subject Paper {n}", "NEET", "part_wise", k, True,
                      f"{k} NEET-level {s} questions from Class 11 and 12.",
                      f"{k} questions in {k} minutes. " + _PM["NEET"], [(s, ("NEET", s, None, None, None), k, None)]))
    for n in range(1, 11):
        groups = []
        for s in SUBJ3:
            groups += [(f"{s} Section A", ("JEE Main", s, None, "mcq_single", None), 20, _JM_A),
                       (f"{s} Section B", ("JEE Main", s, None, "integer", None), 5, _JM_B)]
        S.append((f"jee-main-{n}", f"JEE Main — Full-length Paper {n}", "JEE Main", "full_length", 180, True,
                  "JEE Main pattern: 75 questions in 180 minutes. Each subject has 20 multiple-choice questions "
                  "(Section A) and 5 integer-answer questions (Section B).",
                  "Physics, Chemistry and Mathematics: 25 questions each. Section A has 20 single-correct questions; "
                  "in Section B type the integer answer. +4 for a correct answer, −1 for a wrong one.", groups))
    for n in range(1, 6):
        groups = []
        for s in SUBJ3:
            groups += [(f"{s} Section 1", ("JEE Advanced", s, None, "mcq_single", None), 6, _JA[1]),
                       (f"{s} Section 2", ("JEE Advanced", s, None, "mcq_multi", None), 6, _JA[2]),
                       (f"{s} Section 3", ("JEE Advanced", s, None, "numerical", None), 6, _JA[3])]
        S.append((f"jee-advanced-{n}", f"JEE Advanced — Practice Paper {n}", "JEE Advanced", "full_length", 180, True,
                  "JEE Advanced pattern: 54 questions in 180 minutes — single-correct, one-or-more-correct and "
                  "numerical-answer sections in Physics, Chemistry and Mathematics.",
                  "Each subject has three sections. Read the marking scheme at the top of each section.", groups))
    for cls in ("9", "10"):
        for n in range(1, 6):
            S.append((f"class-{cls}-{n}", f"Class {cls} — Foundation Test {n}", "Foundation", "full_length", 60, True,
                      f"45 questions from the Class {cls} syllabus: Mathematics 15, Physics 10, Chemistry 10, Biology 10.",
                      "45 questions in 60 minutes. " + _PM["Foundation"],
                      [(s, ("Foundation", s, cls, None, None), k, None)
                       for s, k in (("Mathematics", 15), ("Physics", 10), ("Chemistry", 10), ("Biology", 10))]))
    for n in range(1, 4):
        S.append((f"board-class-10-science-{n}", f"Class 10 Science — Board Practice Paper {n}", "Board", "subjective", 90,
                  False, "Board-pattern written questions (45 marks) with model answers: Physics, Chemistry and Biology.",
                  _WRITTEN, [(s, ("Board", s, "10", "subjective", m), c, None)
                             for s in ("Physics", "Chemistry", "Biology") for m, c in ((2, 2), (3, 2), (5, 1))]))
        S.append((f"board-class-10-maths-{n}", f"Class 10 Mathematics — Board Practice Paper {n}", "Board", "subjective",
                  90, False, "Board-pattern written questions (40 marks) with model answers.", _WRITTEN,
                  [(f"Section {sec} ({m} marks each)", ("Board", "Mathematics", "10", "subjective", m), c, None)
                   for sec, m, c in (("A", 2, 5), ("B", 3, 5), ("C", 5, 3))]))
        for s in SUBJ4:
            S.append((f"board-class-12-{s.lower()}-{n}", f"Class 12 {s} — Board Practice Paper {n}", "Board", "subjective",
                      90, False, "Board-pattern written questions (40 marks) with model answers.", _WRITTEN,
                      [(f"Section {sec} ({m} marks each)", ("Board", s, "12", "subjective", m), c, None)
                       for sec, m, c in (("A", 2, 5), ("B", 3, 5), ("C", 5, 3))]))
    for cls in ("9", "10", "11", "12"):
        for n in range(1, 4):
            S.append((f"olympiad-class-{cls}-{n}", f"Olympiad Class {cls} — Practice Test {n}", "Olympiad", "full_length",
                      60, False, f"40 Olympiad-level questions for Class {cls}: 10 each in Mathematics, Physics, "
                      "Chemistry and Biology.", "40 questions in 60 minutes. " + _PM["Olympiad"],
                      [(s, ("Olympiad", s, cls, None, None), 10, None) for s in SUBJ4]))
    for s in ("Physics", "Chemistry", "Biology", "Mathematics"):
        for n in range(1, 6):
            S.append((f"cuet-{s.lower()}-{n}", f"CUET (UG) {s} — Mock Test {n}", "CUET", "part_wise", 60, True,
                      f"CUET (UG) {s}: 50 questions in 60 minutes from the Class 12 NCERT syllabus.",
                      "50 questions in 60 minutes. " + _PM["CUET"], [(s, ("CUET", s, "12", None, None), 50, None)]))
    return S


class _Pool:
    """Questions matching one filter, by chapter, in a fixed shuffled order."""

    def __init__(self, metas: list, seed: str):
        by_ch: dict = {}
        for m in metas:
            by_ch.setdefault(m["chapter"], []).append(m)
        rnd = random.Random(seed)
        self.chapters = [by_ch[c] for c in sorted(by_ch)]
        for lst in self.chapters:
            rnd.shuffle(lst)
        self.pos = [0] * len(self.chapters)

    def take(self, n: int, used: set, facts: set, shell_cap: int, start: int) -> list:
        """Up to n questions, one chapter after another. Prefer: unused, a statement fact not yet in the paper,
        and no more than shell_cap statement-set questions; relax those rules only when the pool runs short."""
        out, shell = [], 0
        if not self.chapters:
            return out
        for strict in (2, 1, 0):
            stalled, ci = 0, start % len(self.chapters)
            while len(out) < n and stalled < len(self.chapters):
                lst, p = self.chapters[ci], self.pos[ci]
                while p < len(lst) and lst[p]["id"] in used:
                    p += 1
                self.pos[ci] = p
                found = None
                for j in range(p, min(len(lst), p + 80)):
                    m = lst[j]
                    if m["id"] in used or (strict >= 2 and m["shell"] and shell >= shell_cap) \
                            or (strict >= 1 and facts.intersection(m["facts"])):
                        continue
                    found = m
                    break
                if found:
                    out.append(found)
                    used.add(found["id"])
                    facts.update(found["facts"])
                    shell += found["shell"]
                    stalled = 0
                else:
                    stalled += 1
                ci = (ci + 1) % len(self.chapters)
            if len(out) >= n:
                break
        return out


def plan_papers(meta: list) -> list:
    """Papers for every exam from the loaded questions (meta: bank_pack.meta_of rows). A paper whose pattern
    cannot be filled completely is left out."""
    by_es: dict = {}
    for m in meta:
        by_es.setdefault((m["exam"], m["subject"]), []).append(m)
    pools: dict = {}

    def pool(f):
        if f not in pools:
            exam, subj, cls, qtype, marks = f
            ms = [m for m in by_es.get((exam, subj), []) if (cls is None or m["class"] == cls)
                  and (qtype is None or m["type"] == qtype) and (marks is None or float(m["marks"]) == float(marks))]
            pools[f] = _Pool(ms, "|".join(str(x) for x in f))
        return pools[f]

    used: set = set()
    marks_of = {m["id"]: float(m["marks"]) for m in meta}
    out = []
    for i, (pid, title, exam, ptype, minutes, negative, desc, instr, groups) in enumerate(paper_specs()):
        facts: set = set()
        sections, ok = [], True
        for name, f, n, note in groups:
            got = pool(f).take(n, used, facts, max(1, n // 4), start=i)
            if len(got) < n:
                ok = False
                break
            if sections and sections[-1]["name"] == name:          # e.g. Class 10 Science: one section per subject
                sections[-1]["question_ids"] += [m["id"] for m in got]
            else:
                sections.append({"name": name, "question_ids": [m["id"] for m in got], **({"instructions": note} if note else {})})
        if not ok:
            for s in sections:                     # give the questions back for later papers
                used.difference_update(s["question_ids"])
            log.warning("paper %s left out: not enough questions", pid)
            continue
        qids = [q for s in sections for q in s["question_ids"]]
        written = ptype == "subjective"
        out.append({
            "id": PAPER_PREFIX + pid, "title": title, "exam": exam, "paper_type": ptype,
            "exam_type": "subjective" if written else ("chapter_wise" if ptype == "part_wise" else "full_mock"),
            "description": desc, "instructions_en": instr,
            "subjects": list(dict.fromkeys(f[1] for _, f, _, _ in groups)),
            "duration_minutes": minutes, "total_marks": sum(marks_of[q] for q in qids),
            "negative_marking": negative, "shuffle_questions": False, "shuffle_options": False,
            "show_solutions_after": True, "published": True, "is_free": True, "assigned_to": [],
            "sections": sections, "question_ids": qids, "created_by_role": "system", "series": bank_pack.PACK_NAME,
        })
    return out


# ---------------------------------------------------------------------------------------------
# The replace itself
# ---------------------------------------------------------------------------------------------
async def _set(db, **fields):
    await db.settings.update_one({"id": STATUS_ID}, {"$set": {"id": STATUS_ID, **fields}}, upsert=True)


async def _unused_media(db, media_dir: Path) -> list:
    """Files in the media folder that no remaining document links to."""
    if not media_dir or not Path(media_dir).is_dir():
        return []
    used = set()
    for name in await db.list_collection_names():
        if name in _NO_SCAN:
            continue
        async for doc in db[name].find({}, {"_id": 0}):
            used.update(_MEDIA_REF.findall(str(doc)))
    return [p for p in Path(media_dir).iterdir() if p.is_file() and _MEDIA_NAME.match(p.name) and p.name not in used]


async def run(db, by: str = "", media_dir=None, after_load=None) -> dict:
    """Delete the old bank and load the new one (hand-written bank + question pack). after_load(db): rebuild
    the demo tests. The new questions are checked first — if anything is faulty nothing is deleted.
    Heavy work runs in a thread so the website keeps answering meanwhile."""
    import media_store
    media_dir = Path(media_dir or media_store.MEDIA_DIR)
    await _set(db, state="running", step="Checking the new questions", started_at=_now(), finished_at=None, by=by,
               error=None)
    try:
        v2_docs = await asyncio.to_thread(bank_v2.documents)
        checked = await asyncio.to_thread(bank_pack.check)

        await _set(db, step="Deleting the old questions")
        kept_tests = await _ids(db.tests, {"personal": True})
        kept_qs = await _ids(db.questions, {"personal": True})
        deleted = {"questions": (await db.questions.delete_many(OLD_BANK)).deleted_count}

        await _set(db, step="Deleting old papers, attempts and results")
        deleted["tests"] = (await db.tests.delete_many(_NOT_PERSONAL)).deleted_count
        kept_cbt = await _ids(db.cbt_attempts, {"test_id": {"$in": kept_tests}})
        await db.cbt_responses.delete_many({"attempt_id": {"$nin": kept_cbt}})
        deleted["attempts"] = ((await db.cbt_attempts.delete_many({"test_id": {"$nin": kept_tests}})).deleted_count
                               + (await db.attempts.delete_many({"test_id": {"$nin": kept_tests}})).deleted_count)
        deleted["dpps"] = (await db.dpps.delete_many({"test_id": {"$nin": kept_tests}})).deleted_count
        deleted["revision_cards"] = (await db.reviews.delete_many({"question_id": {"$nin": kept_qs}})).deleted_count
        for name in _WIPE:
            await db[name].delete_many({})
        await db.settings.delete_many({"id": {"$in": _OLD_STATUS_IDS}})

        await _set(db, step="Saving figures and animations", deleted=deleted, old_seeds_retired=True)
        urls = await asyncio.to_thread(bank_pack.save_figures, media_dir)

        await _set(db, step="Loading the new questions")
        await db.questions.insert_many([dict(d) for d in v2_docs])
        meta = [bank_pack.meta_of(d) for d in v2_docs]
        skip = {bank_pack.chk.norm_key(d["text"]) for d in v2_docs}
        loaded, expected = len(v2_docs), len(v2_docs) + checked["questions"]
        it = bank_pack.iter_docs(urls, skip)
        while True:
            nxt = await asyncio.to_thread(next, it, None)
            if nxt is None:
                break
            batch, m = nxt
            await db.questions.insert_many(batch, ordered=False)
            meta.extend(m)
            loaded += len(batch)
            await _set(db, step=f"Loading the new questions ({loaded:,} of {expected:,})")

        await _set(db, step="Making the papers")
        papers = await asyncio.to_thread(plan_papers, meta)
        now = _now()
        for p in papers:
            await db.tests.replace_one({"id": p["id"]}, {**p, "created_at": now}, upsert=True)
        if after_load:
            await after_load(db)

        await _set(db, step="Removing unused picture files")
        files = await _unused_media(db, media_dir)
        freed = 0
        for f in files:
            try:
                freed += f.stat().st_size
                f.unlink()
            except OSError as e:           # a file we cannot remove is not worth failing the whole job for
                log.warning("could not remove %s: %s", f, e)
        deleted["picture_files"] = len(files)
        deleted["picture_mb"] = round(freed / 1048576, 1)

        result = {"state": "done", "step": "", "finished_at": _now(), "deleted": deleted,
                  "loaded": {"questions": loaded, "papers": len(papers), "figures": len(urls)},
                  "old_seeds_retired": True}
        await _set(db, **result)
        log.info("question bank replaced by %s: %s", by, result)
        return result
    except Exception as e:
        log.exception("bank replace failed")
        await _set(db, state="failed", finished_at=_now(), error=f"{type(e).__name__}: {e}"[:400])
        raise
