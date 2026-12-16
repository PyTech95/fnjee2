"""Replace the whole question bank with the FNJEE bank written by hand (bank_v2).

Decided on 16 Dec 2026: the imported bank had missing pictures and wrong answer keys, so every
question in it is deleted for good and a clean set (text + formulas only, each with an answer and a
solution) is loaded in its place, together with ready-to-use papers.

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

import logging
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

import bank_v2

log = logging.getLogger("bank_reset")

STATUS_ID = "bank_reset"
CONFIRM_WORD = "DELETE"
OLD_BANK = {"personal": {"$ne": True}}
_NOT_PERSONAL = {"personal": {"$ne": True}}
_MEDIA_REF = re.compile(r"/api/media/([a-f0-9]{24}\.(?:png|jpg|webp|gif|pdf))")
_MEDIA_NAME = re.compile(r"^[a-f0-9]{24}\.(png|jpg|webp|gif|pdf)$")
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
    new = bank_v2.build()
    by_exam: dict = {}
    for d in new:
        by_exam[d["exam"]] = by_exam.get(d["exam"], 0) + 1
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
        "load": {"questions": len(new), "by_exam": by_exam, "papers": len(plan_papers(new))},
        "confirm_word": CONFIRM_WORD,
    }


# ---------------------------------------------------------------------------------------------
# Starter papers built from the new bank
# ---------------------------------------------------------------------------------------------
def _paper(pid: str, title: str, exam: str, paper_type: str, minutes: int, groups: list, docs_by_id: dict,
           description: str, instructions: str, written: bool = False) -> dict:
    """groups: [(section name, [question ids])] or [(name, ids, section instructions)], in paper order."""
    qids = [q for g in groups for q in g[1]]
    sections = [{"name": g[0], "question_ids": list(g[1]), **({"instructions": g[2]} if len(g) > 2 else {})}
                for g in groups]
    subjects = list(dict.fromkeys(docs_by_id[q]["subject"] for q in qids))
    return {
        "id": PAPER_PREFIX + pid, "title": title, "exam": exam, "paper_type": paper_type,
        "exam_type": "subjective" if written else ("chapter_wise" if paper_type == "part_wise" else "full_mock"),
        "description": description, "instructions_en": instructions, "subjects": subjects,
        "duration_minutes": minutes, "total_marks": sum(float(docs_by_id[q]["marks"]) for q in qids),
        "negative_marking": not written, "shuffle_questions": False, "shuffle_options": False,
        "show_solutions_after": True, "published": True, "is_free": True, "assigned_to": [],
        "sections": sections, "question_ids": qids, "created_by_role": "system", "series": bank_v2.SERIES,
    }


def plan_papers(docs: list) -> list:
    """The ready-made papers: NEET full-length and subject papers, two JEE Main papers, Class 9 and
    Class 10 tests, and written Board papers."""
    by_id = {d["id"]: d for d in docs}

    def pick(exam, subject=None, cls=None, qtype=None):
        return [d["id"] for d in docs if d["exam"] == exam and (subject is None or d["subject"] == subject)
                and (cls is None or d["student_class"] == cls) and (qtype is None or d["type"] == qtype)]

    out = []
    mark = "+4 for a correct answer, −1 for a wrong one, 0 if not attempted. Only answers you SAVE are counted."

    # ---- NEET ----
    neet = {s: pick("NEET", s) for s in ("Physics", "Chemistry", "Biology")}
    out.append(_paper("neet-full-1", "NEET (UG) — Full-length Paper 1", "NEET", "full_length", 180,
                      [(s, ids) for s, ids in neet.items()], by_id,
                      "Full NEET pattern: 180 questions in 180 minutes — Physics 45, Chemistry 45, Biology 90.",
                      "180 questions (Physics 45, Chemistry 45, Biology 90) in 180 minutes. " + mark))
    for s, ids in neet.items():
        out.append(_paper(f"neet-{s.lower()}-1", f"NEET {s} — Subject Paper 1", "NEET", "part_wise", len(ids),
                          [(s, ids)], by_id, f"{len(ids)} NEET-level {s} questions from Class 11 and 12.",
                          f"{len(ids)} questions in {len(ids)} minutes. " + mark))

    # ---- JEE Main: two papers, each 20 MCQ (Section A) + 5 numerical (Section B) per subject ----
    jee_groups = {1: [], 2: []}
    sec_a = ("This section has 20 questions. Each question has four options; only ONE is correct.\n"
             "Marking scheme: +4 for the correct option, −1 for a wrong option, 0 if not attempted.")
    sec_b = ("This section has 5 questions. The answer to each question is an INTEGER; type it with the on-screen keypad.\n"
             "Marking scheme: +4 for the correct answer, −1 for a wrong answer, 0 if not attempted.")
    for s in ("Physics", "Chemistry", "Mathematics"):
        m11, m12 = pick("JEE Main", s, "11", "mcq_single"), pick("JEE Main", s, "12", "mcq_single")
        i11, i12 = pick("JEE Main", s, "11", "integer"), pick("JEE Main", s, "12", "integer")
        a1 = m11[0::2][:10] + m12[0::2][:10]
        rest11, rest12 = [q for q in m11 if q not in a1], [q for q in m12 if q not in a1]
        a2 = rest11[:10] + rest12[:10]
        a2 += [q for q in rest11 + rest12 if q not in a2][:20 - len(a2)]      # top up if one class is short
        jee_groups[1] += [(f"{s} Section A", a1, sec_a), (f"{s} Section B", i11[:3] + i12[:2], sec_b)]
        jee_groups[2] += [(f"{s} Section A", a2, sec_a), (f"{s} Section B", i11[3:5] + i12[2:5], sec_b)]
    for n, groups in jee_groups.items():
        out.append(_paper(f"jee-main-{n}", f"JEE Main — Full-length Paper {n}", "JEE Main", "full_length", 180,
                          groups, by_id,
                          "JEE Main pattern: 75 questions in 180 minutes. Each subject has 20 multiple-choice "
                          "questions (Section A) and 5 numerical-answer questions (Section B).",
                          "Physics, Chemistry and Mathematics: 25 questions each. Section A has 20 single-correct "
                          "questions; in Section B type the numerical answer. " + mark))

    # ---- Class 9 and Class 10 ----
    for cls in ("9", "10"):
        groups = [(s, pick("Foundation", s, cls)) for s in ("Mathematics", "Physics", "Chemistry", "Biology")]
        n = sum(len(g[1]) for g in groups)
        out.append(_paper(f"class-{cls}-1", f"Class {cls} — Foundation Test 1", "Foundation", "full_length", 60,
                          groups, by_id,
                          f"{n} questions from the Class {cls} syllabus: Mathematics, Physics, Chemistry and Biology.",
                          f"{n} questions in 60 minutes. " + mark))

    # ---- Board: written papers, marked by a teacher ----
    written = ("Write each answer in the box, or write it in your notebook and upload a photo. "
               "A teacher marks the paper; the model answers open with your result.")
    sci = [(s, pick("Board", s, "10")) for s in ("Physics", "Chemistry", "Biology")]
    board = [("class-10-science", "Class 10 Science — Board Practice Paper", sci, 60),
             ("class-10-maths", "Class 10 Mathematics — Board Practice Paper",
              [("Mathematics", pick("Board", "Mathematics", "10"))], 45)]
    for s in ("Physics", "Chemistry", "Biology", "Mathematics"):
        board.append((f"class-12-{s.lower()}", f"Class 12 {s} — Board Practice Paper", [(s, pick("Board", s, "12"))], 60))
    for pid, title, groups, minutes in board:
        marks = int(sum(by_id[q]["marks"] for g in groups for q in g[1]))
        out.append(_paper("board-" + pid, title, "Board", "subjective", minutes, groups, by_id,
                          f"Board-pattern written questions ({marks} marks) with model answers.", written, written=True))
    return [p for p in out if p["question_ids"]]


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
    """Delete the old bank and load the new one. after_load(db): rebuild the demo tests.
    The new questions are built and checked first — if they are faulty nothing is deleted."""
    docs = bank_v2.documents()
    papers = plan_papers(docs)
    await _set(db, state="running", step="Deleting the old questions", started_at=_now(), finished_at=None, by=by,
               error=None)
    try:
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

        await _set(db, step="Loading the new questions", deleted=deleted, old_seeds_retired=True)
        await db.questions.insert_many([dict(d) for d in docs])
        now = _now()
        for p in papers:
            await db.tests.replace_one({"id": p["id"]}, {**p, "created_at": now}, upsert=True)
        if after_load:
            await after_load(db)

        await _set(db, step="Removing unused picture files")
        files = await _unused_media(db, media_dir) if media_dir else []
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
                  "loaded": {"questions": len(docs), "papers": len(papers)}, "old_seeds_retired": True}
        await _set(db, **result)
        log.info("question bank replaced by %s: %s", by, result)
        return result
    except Exception as e:
        log.exception("bank replace failed")
        await _set(db, state="failed", finished_at=_now(), error=f"{type(e).__name__}: {e}"[:400])
        raise
