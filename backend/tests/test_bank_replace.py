"""16 Dec: the imported question bank (missing pictures, wrong keys) is deleted for good and replaced by the
hand-written FNJEE bank (bank_v2) with ready-made papers.

    cd backend && python -m pytest -n 0 -p no:cacheprovider tests/test_bank_replace.py
"""
import asyncio
import collections
import os
import sys
from datetime import datetime, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("MONGO_URL", "mongodb://localhost:27017")
os.environ.setdefault("DB_NAME", "fnjee_test")
os.environ.setdefault("JWT_SECRET", "x" * 40)
os.environ.setdefault("CORS_ORIGINS", "http://localhost:3000")

mongomock_motor = pytest.importorskip("mongomock_motor")
httpx = pytest.importorskip("httpx")

ADMIN = {"id": "admin-1", "role": "admin", "email": "a@x.com", "name": "Admin"}
STUDENT = {"id": "s-1", "role": "student", "email": "s@x.com", "name": "Student One", "exam_target": "NEET"}
F_OLD, F_TEACHER, F_PERSONAL = "a" * 24 + ".png", "b" * 24 + ".png", "c" * 24 + ".jpg"


def _old_q(i, **kw):
    base = {"id": f"old{i}", "type": "mcq_single", "subject": "Physics", "chapter": "Laws of Motion", "topic": "",
            "student_class": "11", "difficulty": "medium", "marks": 4, "negative_marks": 1, "text": f"Old question {i}?",
            "options": ["A1", "B1", "C1", "D1"], "correct": ["B"], "explanation": "", "status": "approved",
            "created_at": datetime.now(timezone.utc).isoformat()}
    base.update(kw)
    return base


@pytest.fixture()
def env(tmp_path, monkeypatch):
    import server
    import media_store
    monkeypatch.setattr(media_store, "MEDIA_DIR", tmp_path)
    server.db = mongomock_motor.AsyncMongoMockClient()["fnjee_bank_replace"]
    server._courses_checked = None
    server._site_teachers_checked = None
    server._stats_cache.clear()
    server._bank_job["task"] = None
    me = {"user": ADMIN}

    async def _me():
        return me["user"]
    server.app.dependency_overrides[server.get_current_user] = _me
    client = httpx.AsyncClient(transport=httpx.ASGITransport(app=server.app), base_url="http://test")
    import cbt
    from fastapi import FastAPI
    cbt_app = FastAPI()
    cbt.register_cbt(cbt_app, server.db, server.get_current_user, server.require_role, on_submit=server.after_submit,
                     gate=server._student_gate, norm_fields=server.norm_paper_fields)
    cbt_app.dependency_overrides[server.get_current_user] = _me
    cbt_client = httpx.AsyncClient(transport=httpx.ASGITransport(app=cbt_app), base_url="http://test")

    def as_(u, cbt_api=False):
        me["user"] = u
        return cbt_client if cbt_api else client
    yield server, as_, tmp_path
    server.app.dependency_overrides.clear()


async def _replace(server, as_):
    r = await as_(ADMIN).post("/api/admin/bank/replace", json={"confirm": "DELETE"})
    assert r.status_code == 200, r.text
    await server._bank_job["task"]
    st = (await as_(ADMIN).get("/api/admin/bank/replace")).json()
    assert st["status"]["state"] == "done", st["status"]
    return st


# ----------------------------------------------------------------------------------------------
# The new bank itself
# ----------------------------------------------------------------------------------------------
def test_new_bank_is_complete_and_clean():
    import bank_v2
    import taxonomy
    docs = bank_v2.build()
    assert len(docs) >= 450
    assert len({d["id"] for d in docs}) == len(docs)
    by_exam = collections.Counter(d["exam"] for d in docs)
    assert by_exam["NEET"] == 180 and by_exam["JEE Main"] >= 150 and by_exam["Foundation"] >= 80 and by_exam["Board"] >= 50
    neet = collections.Counter(d["subject"] for d in docs if d["exam"] == "NEET")
    assert neet == {"Physics": 45, "Chemistry": 45, "Biology": 90}
    letters = collections.Counter()
    for d in docs:
        assert d["status"] == "approved" and not d["image_url"] and d["explanation"].strip(), d["id"]
        assert "![" not in d["text"] and "data:image" not in d["text"], d["id"]
        if d["type"] == "mcq_single":
            assert len(d["options"]) == 4 and len(set(d["options"])) == 4, d["id"]
            assert d["correct"] and d["correct"][0] in "ABCD", d["id"]
            letters[d["correct"][0]] += 1
        elif d["type"] == "integer":
            assert int(d["correct"][0]) == float(d["correct"][0]) and d["numerical_validation"]["integerOnly"], d["id"]
        else:
            assert d["type"] == "subjective" and d["correct"] == [] and d["negative_marks"] == 0, d["id"]
        if d["student_class"] in taxonomy.CLASSES:
            assert d["chapter"] in taxonomy.SYLLABUS[d["subject"]][d["student_class"]], d["id"]
    # the keys are spread over A–D (hand-written keys were mostly on one letter before shuffling)
    assert max(letters.values()) - min(letters.values()) <= 6, letters
    # the same build twice gives the same paper (options must not move between runs)
    again = {d["id"]: (d["options"], d["correct"]) for d in bank_v2.build()}
    assert all(again[d["id"]] == (d["options"], d["correct"]) for d in docs)


def test_no_question_from_chapters_dropped_from_neet_and_jee():
    import bank_v2
    dropped = {"States of Matter", "Hydrogen", "The s-Block Elements", "Environmental Chemistry", "The Solid State",
               "Surface Chemistry", "General Principles and Processes of Isolation of Elements", "Polymers",
               "Chemistry in Everyday Life", "Transport in Plants", "Mineral Nutrition", "Digestion and Absorption",
               "Reproduction in Organisms", "Strategies for Enhancement in Food Production", "Environmental Issues",
               "Communication Systems", "Principle of Mathematical Induction", "Mathematical Reasoning",
               "Linear Inequalities", "Linear Programming"}
    bad = [d["id"] for d in bank_v2.build() if d["exam"] in ("NEET", "JEE Main") and d["chapter"] in dropped]
    assert bad == []


def test_arithmetic_check_catches_a_wrong_key():
    import bank_v2
    bank_v2._check("=0.5*2*25", "25 J", "x")
    bank_v2._check("=60/3e8", "2 × 10⁻⁷ T", "x")
    bank_v2._check("=2/5+1", "$\\frac{7}{5}MR^2$", "x")
    bank_v2._check("=-393.5-(-283.0)", "−110.5 kJ/mol", "x")
    with pytest.raises(ValueError):
        bank_v2._check("=0.5*2*25", "50 J", "x")
    opts, ans = bank_v2._shuffled("neet-phy", 7, ["p", "q", "r", "none of these"], "D")
    assert opts[3] == "none of these" and ans == "D"
    opts, ans = bank_v2._shuffled("neet-phy", 7, ["p", "q", "r", "s"], "B")
    assert sorted(opts) == ["p", "q", "r", "s"] and opts["ABCD".index(ans)] == "q"


def test_starter_papers_follow_the_exam_patterns():
    import bank_v2
    import bank_reset
    docs = bank_v2.build()
    by_id = {d["id"]: d for d in docs}
    papers = {p["id"].replace(bank_reset.PAPER_PREFIX, ""): p for p in bank_reset.plan_papers(docs)}
    assert len(papers) == 14

    def count(p, **kw):
        return sum(1 for q in p["question_ids"] if all(by_id[q][k] == v for k, v in kw.items()))

    neet = papers["neet-full-1"]
    assert len(neet["question_ids"]) == 180 and neet["duration_minutes"] == 180 and neet["total_marks"] == 720
    assert [s["name"] for s in neet["sections"]] == ["Physics", "Chemistry", "Biology"]
    assert (count(neet, subject="Physics"), count(neet, subject="Chemistry"), count(neet, subject="Biology")) == (45, 45, 90)
    assert len(papers["neet-biology-1"]["question_ids"]) == 90 and papers["neet-physics-1"]["paper_type"] == "part_wise"

    j1, j2 = papers["jee-main-1"], papers["jee-main-2"]
    assert not set(j1["question_ids"]) & set(j2["question_ids"])
    for p in (j1, j2):
        assert len(p["question_ids"]) == 75 and len(set(p["question_ids"])) == 75 and p["total_marks"] == 300
        assert [s["name"] for s in p["sections"]] == [f"{x} Section {y}" for x in ("Physics", "Chemistry", "Mathematics")
                                                      for y in "AB"]
        assert all("Marking scheme" in s["instructions"] for s in p["sections"])
        for s in ("Physics", "Chemistry", "Mathematics"):
            assert count(p, subject=s, type="mcq_single") == 20 and count(p, subject=s, type="integer") == 5
        assert count(p, student_class="11") >= 30 and count(p, student_class="12") >= 30

    for cls in ("9", "10"):
        p = papers[f"class-{cls}-1"]
        assert len(p["question_ids"]) == 45 and count(p, student_class=cls) == 45 and p["exam"] == "Foundation"

    board = [p for k, p in papers.items() if k.startswith("board-")]
    assert len(board) == 6
    for p in board:
        assert p["paper_type"] == "subjective" and p["exam_type"] == "subjective" and p["negative_marking"] is False
        assert all(by_id[q]["type"] == "subjective" for q in p["question_ids"])
    assert len(papers["board-class-10-science"]["question_ids"]) == 12
    for p in papers.values():
        assert p["published"] and p["assigned_to"] == [] and all(q in by_id for q in p["question_ids"])
        assert p["exam"] in ("NEET", "JEE Main", "Foundation", "Board")


# ----------------------------------------------------------------------------------------------
# Replace: what goes, what stays
# ----------------------------------------------------------------------------------------------
def test_replace_needs_admin_and_the_confirmation_word(env):
    server, as_, _ = env

    async def run():
        await server.db.questions.insert_many([_old_q(i) for i in range(3)])
        assert (await as_(STUDENT).post("/api/admin/bank/replace", json={"confirm": "DELETE"})).status_code == 403
        assert (await as_(STUDENT).get("/api/admin/bank/replace")).status_code == 403
        for bad in ({}, {"confirm": "delete"}, {"confirm": "yes"}):
            assert (await as_(ADMIN).post("/api/admin/bank/replace", json=bad)).status_code == 400
        assert await server.db.questions.count_documents({}) == 3          # nothing was touched
        info = (await as_(ADMIN).get("/api/admin/bank/replace")).json()
        assert info["preview"]["delete"]["questions"] == 3 and info["preview"]["load"]["questions"] >= 450
        assert info["preview"]["load"]["papers"] == 14 and info["status"] is None and info["running"] is False
    asyncio.run(run())


def test_replace_deletes_the_old_bank_and_loads_the_new_one(env):
    server, as_, media = env

    async def run():
        db = server.db
        for name in (F_OLD, F_TEACHER, F_PERSONAL):
            (media / name).write_bytes(b"x" * 2048)
        (media / "notes.txt").write_text("not a media file")
        await db.users.insert_many([dict(ADMIN), dict(STUDENT)])
        await db.questions.insert_many(
            [_old_q(i) for i in range(1, 41)]
            + [_old_q(41, image_url=f"/api/media/{F_OLD}"), _old_q(42, status="review"), _old_q(43, status="archived")]
            + [_old_q(900, id="mine1", personal=True, owner_id="s-1", text=f"My own ![fig](/api/media/{F_PERSONAL})")])
        await db.tests.insert_many([
            {"id": "t-old", "title": "JEE Full Mock #1", "question_ids": ["old1", "old2"], "assigned_to": [], "duration_minutes": 30},
            {"id": "t-dpp", "title": "DPP", "exam_type": "dpp", "question_ids": ["old3"], "assigned_to": ["s-1"], "duration_minutes": 10},
            {"id": "t-mine", "title": "My notes quiz", "personal": True, "question_ids": ["mine1"], "assigned_to": ["s-1"],
             "duration_minutes": 10}])
        await db.attempts.insert_many([
            {"id": "a-old", "test_id": "t-old", "user_id": "s-1", "status": "submitted"},
            {"id": "a-mine", "test_id": "t-mine", "user_id": "s-1", "status": "submitted"}])
        await db.cbt_attempts.insert_many([{"id": "c-old", "test_id": "t-old", "user_id": "s-1"},
                                           {"id": "c-mine", "test_id": "t-mine", "user_id": "s-1"}])
        await db.cbt_responses.insert_many([{"attempt_id": "c-old", "question_id": "old1"},
                                            {"attempt_id": "c-mine", "question_id": "mine1"}])
        await db.dpps.insert_one({"user_id": "s-1", "date": "2026-12-15", "test_id": "t-dpp"})
        await db.reviews.insert_many([{"id": "r1", "user_id": "s-1", "question_id": "old1"},
                                      {"id": "r2", "user_id": "s-1", "question_id": "mine1"}])
        await db.duels.insert_one({"code": "ABC", "test_id": "t-old"})
        await db.import_jobs.insert_one({"id": "job1"})
        await db.settings.insert_many([{"id": "ai_fix_status", "state": "done"}, {"id": "ai_settings", "provider": "x"}])
        await db.site_teachers.insert_one({"slug": "sr-sir", "photo": f"/api/media/{F_TEACHER}"})
        await db.courses.insert_one({"slug": "c1", "title": "Course"})

        pv = (await as_(ADMIN).get("/api/admin/bank/replace")).json()["preview"]
        assert pv["delete"] == {"questions": 43, "tests": 2, "attempts": 2, "dpps": 1, "revision_cards": 1}
        assert pv["keep"]["personal_questions"] == 1 and pv["keep"]["personal_tests"] == 1

        st = await _replace(server, as_)
        import bank_v2
        new = bank_v2.build()
        assert st["status"]["deleted"]["questions"] == 43 and st["status"]["deleted"]["tests"] == 2
        assert st["status"]["loaded"] == {"questions": len(new), "papers": 14}
        assert st["status"]["by"] == "a@x.com"

        # old bank gone, personal work kept, new bank in
        assert await db.questions.count_documents({"id": {"$regex": "^old"}}) == 0
        assert await db.questions.count_documents({"id": "mine1"}) == 1
        assert await db.questions.count_documents({"series": "fnjee-v2"}) == len(new)
        assert await db.questions.count_documents({"series": "fnjee-v2", "status": {"$ne": "approved"}}) == 0
        assert sorted([t["id"] async for t in db.tests.find({"id": {"$in": ["t-old", "t-dpp", "t-mine"]}})]) == ["t-mine"]
        assert [a["id"] async for a in db.attempts.find({})] == ["a-mine"]
        assert [a["id"] async for a in db.cbt_attempts.find({})] == ["c-mine"]
        assert [r["attempt_id"] async for r in db.cbt_responses.find({})] == ["c-mine"]
        assert [r["id"] async for r in db.reviews.find({})] == ["r2"]
        for coll in ("dpps", "duels", "import_jobs"):
            assert await db[coll].count_documents({}) == 0, coll
        assert await db.settings.count_documents({"id": "ai_fix_status"}) == 0
        assert await db.settings.count_documents({"id": "ai_settings"}) == 1
        assert await db.users.count_documents({}) == 2 and await db.courses.count_documents({}) == 1

        # picture files: only the one nothing links to any more is removed
        assert not (media / F_OLD).exists()
        assert (media / F_TEACHER).exists() and (media / F_PERSONAL).exists() and (media / "notes.txt").exists()
        assert st["status"]["deleted"]["picture_files"] == 1

        # ready-made papers + both demo tests
        papers = [t async for t in db.tests.find({"id": {"$regex": "^fb2-paper-"}})]
        assert len(papers) == 14 and all(t["published"] and t.get("created_at") for t in papers)
        demo = await db.tests.find_one({"id": server.NEET_DEMO_ID})
        assert demo and len(demo["question_ids"]) == 45
        used = [q async for q in db.questions.find({"id": {"$in": demo["question_ids"]}})]
        assert all(q["exam"] == "NEET" and q["student_class"] in ("11", "12") for q in used)
        assert await db.tests.count_documents({"id": "demo-cbt-jee-advanced"}) == 1

        # the old seeded papers must not come back on the next restart
        import bank_reset
        assert await bank_reset.old_seeds_retired(db) is True

        # public numbers follow the new bank
        stats = (await as_(STUDENT).get("/api/public/stats")).json()
        assert stats["questions"] == await db.questions.count_documents({"status": "approved", "personal": {"$ne": True}})
        pub = (await as_(STUDENT).get("/api/public/papers")).json()
        titles = {p["title"] for p in (pub if isinstance(pub, list) else pub.get("papers", []))}
        assert "NEET (UG) — Full-length Paper 1" in titles and "Class 12 Physics — Board Practice Paper" in titles

        # running it again is safe: same bank, no duplicates
        await _replace(server, as_)
        assert await db.questions.count_documents({"series": "fnjee-v2"}) == len(new)
        assert await db.tests.count_documents({"id": {"$regex": "^fb2-paper-"}}) == 14
        assert await db.questions.count_documents({"id": "mine1"}) == 1
    asyncio.run(run())


def test_a_faulty_new_bank_deletes_nothing(env, monkeypatch):
    server, as_, _ = env

    async def run():
        import bank_v2
        await server.db.questions.insert_many([_old_q(i) for i in range(5)])

        def broken():
            raise ValueError("neet_physics #3: check failed")
        monkeypatch.setattr(bank_v2, "documents", broken)
        r = await as_(ADMIN).post("/api/admin/bank/replace", json={"confirm": "DELETE"})
        assert r.status_code == 200
        await server._bank_job["task"]
        assert await server.db.questions.count_documents({}) == 5
        assert await server.db.questions.count_documents({"series": "fnjee-v2"}) == 0
    asyncio.run(run())


# ----------------------------------------------------------------------------------------------
# After the replace: pools and the two exam screens
# ----------------------------------------------------------------------------------------------
def test_automatic_pools_skip_written_and_class_9_10_questions(env):
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        c = as_(ADMIN)
        r = (await c.post("/api/tests/random", json={"subjects": ["Physics", "Mathematics"], "count": 400})).json()
        assert r["questions"] and all(q["type"] != "subjective" and q.get("student_class") not in ("9", "10")
                                      for q in r["questions"])
        r = (await c.post("/api/tests/random", json={"subjects": ["Physics"], "classes": ["9"], "count": 50})).json()
        assert len(r["questions"]) == 10 and all(q["student_class"] == "9" for q in r["questions"])
        r = (await c.post("/api/tests/random", json={"classes": ["12"], "types": ["subjective"], "count": 100})).json()
        assert len(r["questions"]) == 40 and all(q["type"] == "subjective" for q in r["questions"])

        # "Gravitation" is a chapter in Class 9 and in Class 11: practice must give only the Class 11 one
        s = as_(STUDENT)
        r = await s.post("/api/practice/generate", json={"subjects": ["Physics"], "chapters": ["Gravitation"], "count": 20})
        assert r.status_code == 200, r.text
        t = await server.db.tests.find_one({"id": r.json()["id"]})
        qs = [q async for q in server.db.questions.find({"id": {"$in": t["question_ids"]}})]
        assert qs and all(q["student_class"] == "11" and q["type"] != "subjective" for q in qs)
        chapters = (await s.get("/api/practice/chapters")).json()
        assert chapters and not any(ch["chapter"] in ("Motion", "Heron's Formula", "Life Processes") for ch in chapters)

        r = await s.post("/api/dpp/generate", json={"subjects": ["Biology"], "count": 10, "student_class": "12"})
        assert r.status_code == 200, r.text
        t = await server.db.tests.find_one({"id": r.json()["test_id"]})
        qs = [q async for q in server.db.questions.find({"id": {"$in": t["question_ids"]}})]
        assert len(qs) == 10 and all(q["subject"] == "Biology" and q["student_class"] == "12" for q in qs)
    asyncio.run(run())


def test_written_paper_opens_on_the_classic_screen_and_objective_on_cbt(env):
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        board, neet, jee = "fb2-paper-board-class-12-physics", "fb2-paper-neet-physics-1", "fb2-paper-jee-main-1"
        s = as_(STUDENT, cbt_api=True)
        r = await s.post("/api/cbt/attempts/start", json={"test_id": board})
        assert r.status_code == 409 and r.json()["detail"] == "written_paper"
        assert await server.db.cbt_attempts.count_documents({}) == 0
        assert (await s.get(f"/api/cbt/exam/{board}")).json()["exam"]["written"] is True

        # the classic screen takes it: typed answer -> waits for a teacher, model answer is the solution
        c = as_(STUDENT)
        a = (await c.post("/api/attempts/start", json={"test_id": board})).json()
        t = await server.db.tests.find_one({"id": board})
        qid = t["question_ids"][0]
        r = await c.post("/api/attempts/submit", json={"attempt_id": a["id"], "answers": [
            {"question_id": qid, "answer": ["Gauss's law: flux = q/ε0 ..."], "time_taken": 60}]})
        assert r.status_code == 200, r.text
        res = await server.db.attempts.find_one({"id": a["id"]})
        row = next(d for d in res["detailed"] if d["question_id"] == qid)
        assert row["result"] == "pending_grading" and res["status"] == "submitted"
        # the teacher's queue carries the model answer; marking adds the marks to the score
        queue = (await as_(ADMIN).get("/api/grading/pending")).json()
        assert len(queue) == 1 and queue[0]["question_id"] == qid and queue[0]["model_answer"].startswith("Gauss's law")
        assert (await as_(ADMIN).post(f"/api/grading/{a['id']}/{qid}", json={"marks": 2.5, "comment": "ok"})).status_code == 200
        assert (await server.db.attempts.find_one({"id": a["id"]}))["score"] == 2.5
        assert (await as_(STUDENT).get("/api/grading/pending")).status_code == 403

        # objective papers still run on the CBT screen, with the numerical keypad for integer answers
        s = as_(STUDENT, cbt_api=True)
        ex = (await s.get(f"/api/cbt/exam/{jee}")).json()
        assert ex["exam"]["written"] is False and ex["total_questions"] == 75
        assert [x["name"] for x in ex["subjects"]] == ["Physics", "Chemistry", "Mathematics"]
        assert [sec["name"] for sec in ex["subjects"][0]["sections"]] == ["Physics Section A", "Physics Section B"]
        kinds = collections.Counter(q["type"] for q in ex["questions"].values())
        assert kinds == {"scm": 60, "numerical": 15}
        assert (await s.post("/api/cbt/attempts/start", json={"test_id": neet})).status_code == 200
    asyncio.run(run())


def test_cbt_marks_the_new_questions_correctly(env):
    """Full marks when every keyed answer is given — the shuffled keys and integer answers line up."""
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        jee = "fb2-paper-jee-main-2"
        s = as_(STUDENT, cbt_api=True)
        ex = (await s.get(f"/api/cbt/exam/{jee}")).json()
        a = (await s.post("/api/cbt/attempts/start", json={"test_id": jee})).json()
        qs = {q["id"]: q async for q in server.db.questions.find({"id": {"$in": ex["order"]}})}
        for n, qid in enumerate(ex["order"]):
            q, shown = qs[qid], ex["questions"][qid]
            if q["type"] == "integer":
                ans = [q["correct"][0]]
            else:
                ans = [shown["options"]["ABCD".index(q["correct"][0])]["id"]]
                assert shown["options"]["ABCD".index(q["correct"][0])]["en"] == q["options"]["ABCD".index(q["correct"][0])]
            r = await s.post(f"/api/cbt/attempts/{a['id']}/response",
                             json={"question_id": qid, "answer": ans, "action": "save", "seq": n + 1})
            assert r.status_code == 200, r.text
        r = await s.post(f"/api/cbt/attempts/{a['id']}/submit", json={})
        assert r.status_code == 200, r.text
        res = await server.db.attempts.find_one({"id": r.json()["result_id"]})
        assert res["score"] == 300 and res["correct"] == 75 and res["wrong"] == 0
    asyncio.run(run())
