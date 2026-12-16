"""Changes from the 15 Dec meeting: years that change by themselves, NEET Physics / Chemistry CBT,
Pre-Foundation and Board courses, Target AIIMS removed, public test papers with exam / type / schedule,
teachers' public profiles, formula charts, DPP by class, NEET demo test, and the AI "find mistakes" check.

    cd backend && python -m pytest -n 0 -p no:cacheprovider tests/test_meeting_dec15.py
"""
import asyncio
import base64
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("MONGO_URL", "mongodb://localhost:27017")
os.environ.setdefault("DB_NAME", "fnjee_test")
os.environ.setdefault("JWT_SECRET", "x" * 40)
os.environ.setdefault("CORS_ORIGINS", "http://localhost:3000")

mongomock_motor = pytest.importorskip("mongomock_motor")
httpx = pytest.importorskip("httpx")

ADMIN = {"id": "admin-1", "role": "admin", "email": "a@x.com", "name": "Admin"}
TEACHER = {"id": "teach-1", "role": "teacher", "email": "t@x.com", "name": "Anita Sharma"}
STUDENT = {"id": "s-1", "role": "student", "email": "s@x.com", "name": "Student One", "exam_target": "NEET"}
PNG = "data:image/png;base64," + base64.b64encode(
    bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010806000000"
                  "1f15c4890000000d49444154789c6360000002000100ffff03000006000557bfabd40000000049454e44ae426082")).decode()
PDF = "data:application/pdf;base64," + base64.b64encode(b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF").decode()


def _q(i, **kw):
    base = {"id": f"q{i}", "type": "mcq_single", "subject": "Physics", "chapter": "Laws of Motion", "topic": "Friction",
            "student_class": "11", "difficulty": "medium", "marks": 4, "negative_marks": 1, "text": f"Question {i}?",
            "options": ["Alpha", "Beta", "Gamma", "Delta"], "correct": ["B"], "explanation": "Because.",
            "status": "approved", "created_at": datetime.now(timezone.utc).isoformat()}
    base.update(kw)
    return base


@pytest.fixture()
def env(tmp_path, monkeypatch):
    import server
    import media_store
    monkeypatch.setattr(media_store, "MEDIA_DIR", tmp_path)
    server.db = mongomock_motor.AsyncMongoMockClient()["fnjee_dec15"]
    server._courses_checked = None
    server._site_teachers_checked = None
    server._stats_cache.clear()
    me = {"user": ADMIN}

    async def _me():
        return me["user"]
    server.app.dependency_overrides[server.get_current_user] = _me
    client = httpx.AsyncClient(transport=httpx.ASGITransport(app=server.app), base_url="http://test")
    # the CBT router binds its db when registered — mount a copy on the test database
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
    yield server, as_
    server.app.dependency_overrides.clear()


def test_exam_year_rolls_over_after_june():
    import server
    ist = server.IST
    assert server.exam_year(1, datetime(2026, 12, 15, tzinfo=ist)) == 2027
    assert server.exam_year(2, datetime(2026, 12, 15, tzinfo=ist)) == 2028
    assert server.exam_year(1, datetime(2027, 5, 31, tzinfo=ist)) == 2027
    assert server.exam_year(1, datetime(2027, 6, 1, tzinfo=ist)) == 2028
    assert server.exam_year(2, datetime(2027, 7, 1, tzinfo=ist)) == 2029


def test_courses_years_new_batches_and_aiims_removed(env):
    server, as_ = env

    async def run():
        # an older database that still has Target AIIMS with a stored year
        await server.db.courses.insert_one({"slug": "target-aiims-2028", "title": "Target AIIMS Batch",
                                            "target": "NEET 2028", "price": 1499})
        c = as_(STUDENT)
        r = await c.get("/api/courses")
        assert r.status_code == 200
        slugs = {x["slug"]: x for x in r.json()}
        assert "target-aiims-2028" not in slugs
        for s in ("masterclass-biology-2027", "masterclass-physics-2027", "masterclass-chemistry-2027",
                  "pre-foundation-9-10", "board-subjective-papers"):
            assert s in slugs, s
        y1, y2 = server.exam_year(1), server.exam_year(2)
        assert slugs["masterclass-physics-2027"]["target"] == f"NEET {y1}"
        assert slugs["ignite-2028"]["target"] == f"NEET {y2}"
        assert slugs["jee-target-2027"]["target"] == f"JEE {y1}"
        assert slugs["pre-foundation-9-10"]["target"] == "Class 9 & 10"
        assert slugs["board-subjective-papers"]["price"] == 0
        assert {x["kind"] for x in r.json() if x.get("exam") == "NEET" and x["subjects"] in (["Physics"], ["Chemistry"], ["Biology"])} \
            == {"Physics CBT", "Chemistry CBT", "Biology CBT"}
        # can't enrol in a retired course
        r = await c.post("/api/enroll", json={"course_slug": "target-aiims-2028"})
        assert r.status_code == 404
        r = await c.post("/api/enroll", json={"course_slug": "masterclass-physics-2027"})
        assert r.status_code == 200 and r.json()["target"] == f"NEET {y1}"
    asyncio.run(run())


def test_public_papers_exam_type_schedule_and_free(env):
    server, as_ = env

    async def run():
        await server.db.questions.insert_many([_q(i) for i in range(1, 6)])
        c = as_(ADMIN)
        soon = (datetime.now(timezone.utc) + timedelta(days=2)).isoformat()
        past = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
        r = await c.post("/api/tests", json={"title": "NEET Full Mock 1", "question_ids": ["q1", "q2"], "exam": "NEET",
                                             "paper_type": "full_length", "starts_at": soon})
        assert r.status_code == 200
        full = r.json()
        assert full["exam"] == "NEET" and full["paper_type"] == "full_length"
        await c.post("/api/tests", json={"title": "Board Physics subjective", "question_ids": ["q3"], "exam": "Board",
                                         "paper_type": "subjective"})
        await c.post("/api/tests", json={"title": "JEE Main part test", "question_ids": ["q4"], "exam": "JEE Main",
                                         "paper_type": "part_wise", "ends_at": past})
        # junk values are dropped, not stored
        r = await c.post("/api/tests", json={"title": "Odd", "question_ids": ["q5"], "exam": "SSC", "paper_type": "x",
                                             "starts_at": "not a date"})
        assert r.json()["exam"] is None and r.json()["paper_type"] is None and r.json()["starts_at"] is None
        # private papers never show publicly
        await c.post("/api/tests", json={"title": "Assigned only", "question_ids": ["q5"], "assigned_to": ["s-1"]})
        await server.db.tests.insert_one({"id": "dpp-x", "title": "DPP", "exam_type": "dpp", "question_ids": ["q1"],
                                          "assigned_to": []})

        r = await as_(STUDENT).get("/api/public/papers")
        papers = r.json()
        titles = [p["title"] for p in papers]
        assert "Assigned only" not in titles and "DPP" not in titles
        assert papers[0]["title"] == "NEET Full Mock 1" and papers[0]["status"] == "upcoming"
        assert "question_ids" not in papers[0] and "correct" not in json.dumps(papers)
        by = {p["title"]: p for p in papers}
        assert by["Board Physics subjective"]["free"] is True
        assert by["JEE Main part test"]["status"] == "closed"
        assert by["NEET Full Mock 1"]["free"] is False
        r = await as_(STUDENT).get("/api/public/papers", params={"exam": "NEET", "paper_type": "full_length"})
        assert [p["title"] for p in r.json()] == ["NEET Full Mock 1"]

        # students can't start a closed paper, nor one that opens later
        closed = by["JEE Main part test"]["id"]
        r = await as_(STUDENT, cbt_api=True).post("/api/cbt/attempts/start", json={"test_id": closed})
        assert r.status_code == 400 and "closed" in r.json()["detail"]
        r = await as_(STUDENT, cbt_api=True).post("/api/cbt/attempts/start", json={"test_id": full["id"]})
        assert r.status_code == 400 and "opens" in r.json()["detail"]
    asyncio.run(run())


def test_cbt_admin_sets_exam_type_free_and_schedule(env):
    server, as_ = env

    async def run():
        await server.db.questions.insert_many([_q(1), _q(2)])
        c = as_(ADMIN)
        t = (await c.post("/api/tests", json={"title": "Paper", "question_ids": ["q1"], "published": False})).json()
        when = (datetime.now(timezone.utc) + timedelta(days=3)).replace(microsecond=0).isoformat()
        cc = as_(ADMIN, cbt_api=True)
        r = await cc.put(f"/api/cbt/admin/exams/{t['id']}", json={"exam": "JEE Advanced", "paper_type": "part_wise",
                                                                  "is_free": True, "starts_at": when})
        assert r.status_code == 200
        d = r.json()
        assert d["exam"] == "JEE Advanced" and d["paper_type"] == "part_wise" and d["is_free"] is True and d["starts_at"] == when
        r = await cc.put(f"/api/cbt/admin/exams/{t['id']}", json={"starts_at": "", "exam": "Nonsense"})
        assert r.json()["starts_at"] is None and r.json()["exam"] is None
        rows = (await cc.get("/api/cbt/admin/exams")).json()
        row = next(x for x in rows if x["id"] == t["id"])
        assert row["paper_type"] == "part_wise" and row["is_free"] is True
    asyncio.run(run())


def test_teacher_profile_flow(env):
    server, as_ = env

    async def run():
        await server.db.users.insert_many([dict(TEACHER), {"id": "teach-2", "role": "teacher", "email": "t2@x.com", "name": "Hidden One"}])
        r = await as_(TEACHER).put("/api/teacher/profile", json={
            "display_name": "Dr. Anita Sharma", "headline": "Physics for NEET & JEE", "subjects": ["Physics"],
            "exams": ["NEET", "JEE Main"], "experience_years": 12, "bio": "I teach mechanics.", "photo": PNG,
            "show_on_site": True})                       # a teacher can't publish themselves
        assert r.status_code == 200
        me = r.json()
        assert me["show_on_site"] is False and me["photo"].startswith("/api/media/") and me["name"] == "Dr. Anita Sharma"
        seeded = [p["name"] for p in (await as_(STUDENT).get("/api/public/faculty")).json()]
        assert seeded == ["SR Sir (S. Ranjan)", "Satyakam Sir"]      # website teachers; the account is still hidden

        r = await as_(ADMIN).put("/api/admin/faculty/teach-1", json={"show_on_site": True, "order": 1})
        assert r.json()["show_on_site"] is True
        pub = (await as_(STUDENT).get("/api/public/faculty")).json()
        assert [p["name"] for p in pub] == ["Dr. Anita Sharma", "SR Sir (S. Ranjan)", "Satyakam Sir"]
        assert "email" not in pub[0] and "password" not in json.dumps(pub)
        one = (await as_(STUDENT).get(f"/api/public/faculty/{pub[0]['slug']}")).json()
        assert one["experience_years"] == 12 and one["subjects"] == ["Physics"]
        assert (await as_(STUDENT).get("/api/public/faculty/teach-2")).status_code == 404
        assert (await as_(STUDENT).get("/api/admin/faculty")).status_code == 403
        assert len((await as_(ADMIN).get("/api/admin/faculty")).json()) == 4
        assert (await as_(STUDENT).get("/api/public/stats")).json()["teachers"] == 3
    asyncio.run(run())


def test_formula_charts_upload_list_delete(env):
    server, as_ = env

    async def run():
        c = as_(ADMIN)
        r = await c.post("/api/admin/formula-charts", json={"title": "Laws of Motion", "subject": "Physics",
                                                           "student_class": "11", "chapter": "Laws of Motion", "file": PDF})
        assert r.status_code == 200 and r.json()["kind"] == "pdf" and r.json()["file_url"].endswith(".pdf")
        r = await c.post("/api/admin/formula-charts", json={"title": "Mole concept", "subject": "Chemistry", "file": PNG})
        assert r.json()["kind"] == "image"
        bad = "data:application/pdf;base64," + base64.b64encode(b"not a pdf").decode()
        assert (await c.post("/api/admin/formula-charts", json={"title": "x", "subject": "Physics", "file": bad})).status_code == 400
        lst = (await as_(STUDENT).get("/api/public/formula-charts", params={"subject": "Physics"})).json()
        assert [x["title"] for x in lst] == ["Laws of Motion"]
        # the PDF is served back
        name = lst[0]["file_url"].rsplit("/", 1)[-1]
        r = await c.get(f"/api/media/{name}")
        assert r.status_code == 200 and r.content.startswith(b"%PDF")
        assert (await as_(STUDENT).post("/api/admin/formula-charts", json={"title": "x", "subject": "Physics", "file": PNG})).status_code == 403
        assert (await as_(ADMIN).delete(f"/api/admin/formula-charts/{lst[0]['id']}")).status_code == 200
        assert len((await as_(ADMIN).get("/api/public/formula-charts")).json()) == 1
    asyncio.run(run())


def test_dpp_by_subject_and_class(env):
    server, as_ = env

    async def run():
        qs = [_q(i, student_class="11") for i in range(1, 8)] + [_q(i, student_class="12", chapter="Current Electricity")
                                                                 for i in range(8, 15)]
        qs.append(_q(20, student_class="", chapter="Laws of Motion"))   # no class, but a Class 11 chapter
        await server.db.questions.insert_many(qs)
        r = await as_(STUDENT).post("/api/dpp/generate", json={"subjects": ["Physics"], "student_class": "11", "count": 10})
        assert r.status_code == 200
        t = await server.db.tests.find_one({"id": r.json()["test_id"]})
        picked = set(t["question_ids"])
        assert picked and picked <= {f"q{i}" for i in range(1, 8)} | {"q20"}
        assert "Class XI" in t["title"] and r.json()["student_class"] == "11"
    asyncio.run(run())


def test_neet_demo_is_built_once_from_clean_questions(env):
    server, as_ = env

    async def run():
        qs = []
        for subj, n in (("Physics", 12), ("Chemistry", 12), ("Biology", 30)):
            qs += [_q(f"{subj}{i}", subject=subj) for i in range(n)]
        qs.append(_q("bad", subject="Biology", tags=["text-error"]))
        qs.append(_q("pic", subject="Biology", image_url="/api/media/x.png"))
        await server.db.questions.insert_many(qs)
        assert await server.ensure_neet_demo() == "created"
        t = await server.db.tests.find_one({"id": server.NEET_DEMO_ID})
        assert t["is_demo"] and t["exam"] == "NEET" and len(t["question_ids"]) == 45
        assert "qbad" not in t["question_ids"] and "qpic" not in t["question_ids"]
        assert await server.ensure_neet_demo() == "exists"
        demos = (await as_(STUDENT).get("/api/public/demo-tests")).json()
        assert any(d["id"] == server.NEET_DEMO_ID and d["exam"] == "NEET" for d in demos)
    asyncio.run(run())


def test_neet_demo_skipped_when_bank_is_small(env):
    server, _ = env

    async def run():
        await server.db.questions.insert_many([_q(i, subject="Biology") for i in range(5)])
        assert (await server.ensure_neet_demo()).startswith("skipped")
        assert not await server.db.tests.find_one({"id": server.NEET_DEMO_ID})
    asyncio.run(run())


def test_ai_check_flags_wrong_key_and_broken_text(env, monkeypatch):
    server, as_ = env
    import bank_ai_fix

    async def fake_ai(system, prompt, **kw):
        items = json.loads(prompt[prompt.index("["):])
        out = []
        for it in items:
            if it["text"] == "Wrong key?":
                out.append({"index": it["index"], "verdict": "wrong_answer", "correct": ["C"], "explanation": "It is C.",
                            "issue": "Key says B but the working gives C.", "fixed_text": "", "uncertain": False})
            elif it["text"] == "Brokn questin wiht typo?":
                out.append({"index": it["index"], "verdict": "broken", "correct": ["B"], "explanation": "",
                            "issue": "Spelling mistakes.", "fixed_text": "Broken question with typo?", "uncertain": False})
            elif it["text"] == "Agrees?":   # AI calls it wrong but its own answer matches the key → ok
                out.append({"index": it["index"], "verdict": "wrong_answer", "correct": ["B"], "uncertain": False})
            else:
                out.append({"index": it["index"], "verdict": "ok", "correct": ["B"], "uncertain": False})
        return json.dumps(out)
    monkeypatch.setattr(bank_ai_fix, "ai_complete", fake_ai)

    async def run():
        await server.db.questions.insert_many([
            _q(1, text="Wrong key?"), _q(2, text="Brokn questin wiht typo?"), _q(3, text="Agrees?"), _q(4, text="Fine?",
            tags=["ai-mismatch"], ai_suggestion={"verdict": "wrong_answer"}),
            _q(5, subject="Chemistry", text="Other subject"), _q(6, type="subjective", correct=[], text="Explain")])
        await bank_ai_fix.run_check(server.db, "a@x.com", subject="Physics")
        st = await server.db.settings.find_one({"id": bank_ai_fix.STATUS_CHECK_ID})
        assert st["state"] == "done" and st["checked"] == 4 and st["mismatch"] == 1 and st["text_error"] == 1 and st["ok"] == 2
        q1 = await server.db.questions.find_one({"id": "q1"})
        assert "ai-mismatch" in q1["tags"] and q1["status"] == "review" and q1["correct"] == ["B"]
        assert q1["ai_suggestion"]["correct"] == ["C"]
        q2 = await server.db.questions.find_one({"id": "q2"})
        assert "text-error" in q2["tags"] and q2["ai_suggestion"]["fixed_text"] == "Broken question with typo?"
        q4 = await server.db.questions.find_one({"id": "q4"})
        assert "ai-mismatch" not in (q4.get("tags") or []) and "ai_suggestion" not in q4
        assert "ai_check_at" not in await server.db.questions.find_one({"id": "q5"})

        c = as_(ADMIN)
        page = (await c.get("/api/questions/page", params={"issue": "ai-mismatch"})).json()
        assert [x["id"] for x in page["items"]] == ["q1"]
        st = (await c.get("/api/admin/ai-fix")).json()
        assert st["ai_mismatch"] == 1 and st["text_error"] == 1 and st["check_status"]["state"] == "done"
        r = await c.post("/api/questions/q1/ai-suggestion", json={"action": "apply"})
        d = r.json()
        assert d["correct"] == ["C"] and d["correct_before"] == ["B"] and d["status"] == "approved"
        assert "ai-mismatch" not in d.get("tags", []) and "ai_suggestion" not in d
        d = (await c.post("/api/questions/q2/ai-suggestion", json={"action": "apply"})).json()
        assert d["text"] == "Broken question with typo?" and d["text_before"] == "Brokn questin wiht typo?"
        # second run only checks what's new
        await bank_ai_fix.run_check(server.db, "a@x.com", subject="Physics")
        st = await server.db.settings.find_one({"id": bank_ai_fix.STATUS_CHECK_ID})
        assert st["total"] == 0
    asyncio.run(run())


def test_ai_check_apply_mode_rewrites_key(env, monkeypatch):
    server, _ = env
    import bank_ai_fix

    async def fake_ai(system, prompt, **kw):
        items = json.loads(prompt[prompt.index("["):])
        return json.dumps([{"index": it["index"], "verdict": "wrong_answer", "correct": ["D"], "uncertain": False}
                           for it in items])
    monkeypatch.setattr(bank_ai_fix, "ai_complete", fake_ai)

    async def run():
        await server.db.questions.insert_one(_q(1))
        await bank_ai_fix.run_check(server.db, "a@x.com", apply=True)
        q = await server.db.questions.find_one({"id": "q1"})
        assert q["correct"] == ["D"] and q["correct_before"] == ["B"] and q["answer_origin"] == "ai_corrected"
    asyncio.run(run())


def test_closing_time_blocks_new_attempts_but_not_a_running_one(env):
    server, as_ = env

    async def run():
        await server.db.questions.insert_many([_q(1), _q(2)])
        t = (await as_(ADMIN).post("/api/tests", json={"title": "NEET Part 2", "question_ids": ["q1", "q2"],
                                                       "exam": "NEET", "paper_type": "part_wise"})).json()
        s = as_(STUDENT, cbt_api=True)
        a = (await s.post("/api/cbt/attempts/start", json={"test_id": t["id"]})).json()
        assert a["status"] == "in_progress"
        past = (datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat()
        await server.db.tests.update_one({"id": t["id"]}, {"$set": {"ends_at": past}})
        # the student writing it can still load the paper and continue
        assert (await s.get(f"/api/cbt/exam/{t['id']}")).status_code == 200
        again = await s.post("/api/cbt/attempts/start", json={"test_id": t["id"]})
        assert again.status_code == 200 and again.json()["id"] == a["id"]
        # a student who never started can't begin now (CBT or the classic screen)
        other = dict(STUDENT, id="s-2", email="s2@x.com")
        r = await as_(other, cbt_api=True).post("/api/cbt/attempts/start", json={"test_id": t["id"]})
        assert r.status_code == 400 and "closed" in r.json()["detail"]
        r = await as_(other).post("/api/attempts/start", json={"test_id": t["id"]})
        assert r.status_code == 400 and "closed" in r.json()["detail"]
    asyncio.run(run())


def test_website_teachers_are_seeded_once_and_admin_can_edit(env):
    server, as_ = env

    async def run():
        pub = (await as_(STUDENT).get("/api/public/faculty")).json()
        sr, sat = pub
        assert sr["slug"] == "sr-sir" and sr["subjects"] == ["Physics"] and sr["website"] == "https://physicsteach.com"
        assert sr["teaching_since"] == 2007 and sr["experience_years"] == datetime.now(server.IST).year - 2007
        assert sat["slug"] == "satyakam-sir" and sat["photo"].startswith("https://chemistrylearning.in/")
        assert (await as_(STUDENT).get("/api/public/faculty/sr-sir")).json()["qualification"] == "IIT (ISM) Dhanbad, 2006"

        rows = (await as_(ADMIN).get("/api/admin/faculty")).json()
        assert all(r["has_login"] is False for r in rows) and len(rows) == 2
        r = await as_(ADMIN).put("/api/admin/faculty/site-sr-sir", json={
            "headline": "Physics, the board way", "photo": PNG, "website": "javascript:alert(1)", "teaching_since": 2010})
        d = r.json()
        assert d["headline"] == "Physics, the board way" and d["photo"].startswith("/api/media/")
        assert d["website"] == "" and d["slug"] == "sr-sir" and d["teaching_since"] == 2010
        # a restart (seed runs again) keeps the admin's edit
        server._site_teachers_checked = None
        again = (await as_(STUDENT).get("/api/public/faculty/sr-sir")).json()
        assert again["headline"] == "Physics, the board way" and again["experience_years"] == datetime.now(server.IST).year - 2010
        # hiding one removes it from the website
        await as_(ADMIN).put("/api/admin/faculty/site-satyakam-sir", json={"show_on_site": False})
        assert [p["slug"] for p in (await as_(STUDENT).get("/api/public/faculty")).json()] == ["sr-sir"]
        assert (await as_(STUDENT).get("/api/public/faculty/satyakam-sir")).status_code == 404
        assert (await as_(STUDENT).put("/api/admin/faculty/site-sr-sir", json={"headline": "x"})).status_code == 403
    asyncio.run(run())


def test_callback_request_is_validated_saved_and_admin_only(env):
    server, as_ = env

    async def run():
        c = as_(STUDENT)
        assert (await c.post("/api/public/callback", json={"name": "A", "phone": "9318352433"})).status_code == 400
        assert (await c.post("/api/public/callback", json={"name": "Riya", "phone": "12345"})).status_code == 400
        r = await c.post("/api/public/callback", json={"name": "  Riya   Sharma ", "phone": "+91 93183-52433",
                                                       "student_class": "Class 11", "exam": "NEET"})
        assert r.status_code == 200 and r.json() == {"ok": True}
        assert (await c.get("/api/admin/callbacks")).status_code == 403
        rows = (await as_(ADMIN).get("/api/admin/callbacks")).json()
        assert len(rows) == 1 and rows[0]["name"] == "Riya Sharma" and rows[0]["phone"] == "9318352433"
        assert rows[0]["status"] == "new" and rows[0]["exam"] == "NEET"
        assert (await as_(ADMIN).put(f"/api/admin/callbacks/{rows[0]['id']}", json={"status": "called"})).status_code == 200
        assert (await as_(ADMIN).get("/api/admin/callbacks")).json()[0]["status"] == "called"
        assert (await as_(ADMIN).put(f"/api/admin/callbacks/{rows[0]['id']}", json={"status": "junk"})).status_code == 400
    asyncio.run(run())
