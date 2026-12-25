"""The question bank is replaced for good (16 + 20 Dec 2026): the old imported bank (missing pictures, wrong keys)
is deleted and the FNJEE bank is loaded — the hand-written set (bank_v2) and the question pack for all 7 exams
(bank_pack, about 1.5 lakh questions with SVG figures) — with ready papers for every exam.

    cd backend && python -m pytest -n 0 -p no:cacheprovider tests/test_bank_replace.py
"""
import asyncio
import collections
import json
import os
import sys
import zipfile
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
FIRST_PAPERS = ["neet-full-1", "neet-biology-1", "jee-main-1", "jee-advanced-1", "class-9-1", "class-10-1",
                "board-class-10-science-1", "board-class-12-physics-1", "olympiad-class-9-1", "olympiad-class-12-1",
                "cuet-biology-1", "cuet-mathematics-1"]


def _old_q(i, **kw):
    base = {"id": f"old{i}", "type": "mcq_single", "subject": "Physics", "chapter": "Laws of Motion", "topic": "",
            "student_class": "11", "difficulty": "medium", "marks": 4, "negative_marks": 1, "text": f"Old question {i}?",
            "options": ["A1", "B1", "C1", "D1"], "correct": ["B"], "explanation": "", "status": "approved",
            "created_at": datetime.now(timezone.utc).isoformat()}
    base.update(kw)
    return base


# ----------------------------------------------------------------------------------------------
# A small pack cut from the real one: enough for the first paper of every kind
# ----------------------------------------------------------------------------------------------
@pytest.fixture(scope="module")
def small_pack(tmp_path_factory):
    import bank_pack
    out = tmp_path_factory.mktemp("pack") / "small.zip"
    per = collections.Counter()
    keep, figs = collections.defaultdict(list), set()
    with zipfile.ZipFile(bank_pack.PACK_FILE) as z:
        for name in bank_pack._members(z):
            for line in z.read(name).decode("utf-8").splitlines():
                r = json.loads(line)
                k = (r["exam"], r["subject"], r["class"], r["type"], r.get("marks"))
                limit = {"NEET": 600, "CUET": 120}.get(r["exam"], 60)
                if per[k] >= limit:
                    continue
                per[k] += 1
                keep[name].append(line)
                figs.update(r[f] for f in ("figure", "solution_figure") if r.get(f))
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as w:
            for name, lines in keep.items():
                w.writestr(name, "\n".join(lines) + "\n")
            for f in figs:
                w.writestr(f, z.read(f))
    return out


@pytest.fixture()
def env(tmp_path, monkeypatch, small_pack):
    import server
    import media_store
    import bank_pack
    monkeypatch.setattr(media_store, "MEDIA_DIR", tmp_path)
    monkeypatch.setattr(bank_pack, "PACK_FILE", small_pack)
    monkeypatch.setattr(bank_pack, "ADDED_FILE", tmp_path / "no-practice-pack.zip")     # that pack has its own tests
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
# The pack and the hand-written bank
# ----------------------------------------------------------------------------------------------
def test_pack_in_the_repo_passes_the_checker():
    import bank_pack
    res = bank_pack.check()
    man = bank_pack.manifest()
    assert res["questions"] == man["total"] >= 150000
    assert set(man["by_exam"]) == {"NEET", "JEE Main", "JEE Advanced", "Foundation", "Board", "Olympiad", "CUET"}


def test_pack_records_become_app_questions():
    import bank_pack
    urls = {"figures/x.svg": "/api/media/" + "d" * 24 + ".svg", "figures/x-sol.svg": "/api/media/" + "e" * 24 + ".svg"}
    seen = {}
    for rec in bank_pack.iter_records():
        k = (rec["exam"], rec["type"])
        if k not in seen:
            seen[k] = bank_pack.to_doc(rec, urls, "2026-12-20T00:00:00+00:00")
        if len(seen) == 11:
            break
    pattern = {("NEET", "mcq_single"): (4, 1), ("JEE Main", "mcq_single"): (4, 1), ("JEE Main", "integer"): (4, 1),
               ("JEE Advanced", "mcq_single"): (3, 1), ("JEE Advanced", "mcq_multi"): (4, 2),
               ("JEE Advanced", "numerical"): (4, 0), ("Foundation", "mcq_single"): (4, 1),
               ("Olympiad", "mcq_single"): (4, 0), ("CUET", "mcq_single"): (5, 1)}
    for k, (m, neg) in pattern.items():
        d = seen[k]
        assert (d["marks"], d["negative_marks"]) == (m, neg), k
        assert d["status"] == "approved" and d["id"].startswith("fq-") and d["explanation"]
    multi = seen[("JEE Advanced", "mcq_multi")]
    assert multi["partial_marks_config"] == {"enabled": True, "per_correct": 1} and all(c in "ABCD" for c in multi["correct"])
    num = seen[("JEE Advanced", "numerical")]
    assert num["numerical_validation"]["allowDecimal"] and num["numerical_validation"]["tolerance"] == 0.01
    integer = seen[("JEE Main", "integer")]
    assert integer["numerical_validation"]["integerOnly"] and integer["numerical_validation"]["tolerance"] == 0
    board = seen[("Board", "subjective")]
    assert board["negative_marks"] == 0 and board["marks"] in (2, 3, 4, 5) and board["correct"] == []
    # figure paths become media links; a statement-set question is tagged so papers can limit them
    rec = {"exam": "NEET", "subject": "Physics", "class": "11", "chapter": "Waves", "topic": "t", "difficulty": "easy",
           "type": "mcq_single", "style": "statements", "question": "Consider the following statements. (i) aaaa bbbb cccc. "
           "(ii) dddd eeee ffff. Which is right?", "options": ["w", "x", "y", "z"], "answer": "B", "solution": "s" * 30,
           "figure": "figures/x.svg", "figure_alt": "a", "solution_figure": "figures/x-sol.svg", "solution_figure_alt": "b"}
    d = bank_pack.to_doc(rec, urls, "now")
    assert d["image_url"].endswith(".svg") and d["explanation_image_url"].endswith(".svg")
    assert d["tags"] == ["statements", "statement-set", "template"] and d["explanation_image_alt"] == "b"
    assert d["status"] == "approved"
    assert len(bank_pack.facts_of(d["text"])) == 2


def test_hand_written_bank_is_still_clean():
    import bank_v2
    docs = bank_v2.build()
    assert len(docs) >= 450 and len({d["id"] for d in docs}) == len(docs)
    bank_v2._check("=0.5*2*25", "25 J", "x")
    with pytest.raises(ValueError):
        bank_v2._check("=0.5*2*25", "50 J", "x")


def test_papers_for_all_7_exams_from_the_full_pack():
    import bank_pack
    import bank_reset
    import bank_v2
    v2 = bank_v2.build()
    meta = [bank_pack.meta_of(d) for d in v2]
    skip = {bank_pack.chk.norm_key(d["text"]) for d in v2}
    for _, m in bank_pack.iter_docs({}, skip):
        meta.extend(m)
    papers = {p["id"].replace(bank_reset.PAPER_PREFIX, ""): p for p in bank_reset.plan_papers(meta)}
    assert len(papers) == len(bank_reset.paper_specs()) == 100
    mm = {m["id"]: m for m in meta}
    every = [q for p in papers.values() for q in p["question_ids"]]
    assert len(every) == len(set(every))                       # no question in two papers

    def count(p, **kw):
        return sum(1 for q in p["question_ids"] if all(mm[q][k] == v for k, v in kw.items()))

    for n in range(1, 11):
        neet = papers[f"neet-full-{n}"]
        assert (count(neet, subject="Physics"), count(neet, subject="Chemistry"), count(neet, subject="Biology")) == (45, 45, 90)
        assert neet["total_marks"] == 720 and neet["duration_minutes"] == 180 and all(mm[q]["exam"] == "NEET" for q in neet["question_ids"])
        jm = papers[f"jee-main-{n}"]
        assert len(jm["question_ids"]) == 75 and jm["total_marks"] == 300
        for s in ("Physics", "Chemistry", "Mathematics"):
            assert count(jm, subject=s, type="mcq_single") == 20 and count(jm, subject=s, type="integer") == 5
    for n in range(1, 6):
        ja = papers[f"jee-advanced-{n}"]
        assert len(ja["question_ids"]) == 54 and ja["total_marks"] == 198
        assert [s["name"] for s in ja["sections"]][:3] == ["Physics Section 1", "Physics Section 2", "Physics Section 3"]
        assert all("Marking scheme" in s["instructions"] for s in ja["sections"])
        assert count(ja, type="mcq_multi") == 18 and count(ja, type="numerical") == 18
    for cls in ("9", "10"):
        f = papers[f"class-{cls}-1"]
        assert len(f["question_ids"]) == 45 and count(f, **{"class": cls}) == 45
    b = papers["board-class-12-physics-1"]
    assert b["total_marks"] == 40 and b["paper_type"] == "subjective" and not b["negative_marking"]
    assert [s["name"] for s in b["sections"]] == ["Section A (2 marks each)", "Section B (3 marks each)", "Section C (5 marks each)"]
    sci = papers["board-class-10-science-1"]
    assert sci["total_marks"] == 45 and [s["name"] for s in sci["sections"]] == ["Physics", "Chemistry", "Biology"]
    for cls in ("9", "10", "11", "12"):
        o = papers[f"olympiad-class-{cls}-1"]
        assert len(o["question_ids"]) == 40 and not o["negative_marking"] and count(o, **{"class": cls}) == 40
    c = papers["cuet-biology-1"]
    assert len(c["question_ids"]) == 50 and c["total_marks"] == 250 and c["duration_minutes"] == 60
    # Students said the papers read as machine-made (23 Dec): 82 % of the questions in them sat on four fixed
    # frames. Ordinary questions now come first and are shared evenly between the papers of an exam.
    def ordinary(p):
        return sum(not mm[q]["shell"] for q in p["question_ids"]) / len(p["question_ids"])

    every_paper = list(papers.values())
    assert sum(ordinary(p) * len(p["question_ids"]) for p in every_paper) / len(every) >= 0.6
    for n in range(1, 11):
        assert ordinary(papers[f"neet-full-{n}"]) >= 0.6 and ordinary(papers[f"jee-main-{n}"]) >= 0.75, n
    for n in range(1, 6):
        assert ordinary(papers[f"jee-advanced-{n}"]) >= 0.75 and ordinary(papers[f"class-10-{n}"]) >= 0.75, n
        assert ordinary(papers[f"neet-physics-{n}"]) >= 0.75 and ordinary(papers[f"neet-chemistry-{n}"]) >= 0.75, n
        # NEET Biology has too few ordinary questions for 15 papers: every paper gets the same share of them
        assert abs(ordinary(papers[f"neet-biology-{n}"]) - ordinary(papers["neet-biology-1"])) < 0.03
    for p in every_paper:
        facts = [x for q in p["question_ids"] for x in mm[q]["facts"]]
        assert len(facts) - len(set(facts)) <= 2, p["id"]
        assert all(mm[q]["ok"] for q in p["question_ids"]), p["id"]          # nothing that is under review
        if p["exam"] in ("NEET", "JEE Main", "JEE Advanced"):
            frames = collections.Counter(mm[q]["frame"] for q in p["question_ids"] if mm[q]["frame"])
            assert max(frames.values()) <= 2, (p["id"], frames.most_common(1))   # look-alike openings


def test_doubtful_questions_wait_for_review():
    """Wrong-looking keys found after the launch (a sum of 1196 keyed as "1200", two options that mean the same,
    stems that are sentence fragments) are loaded as "review", so no student gets them."""
    import bank_pack
    listed = bank_pack.retired()
    assert 300 < len(listed) < 1000 and all(k.startswith("fq-") and v for k, v in listed.items())
    seen = collections.Counter()
    for batch, meta in bank_pack.iter_docs({}, set()):
        for d, m in zip(batch, meta):
            if d["id"] in listed:
                assert d["status"] == "review" and d["review_note"] == listed[d["id"]] and m["ok"] is False
                seen[d["review_note"]] += 1
            else:
                assert d["status"] == "approved" and m["ok"] is True
    assert sum(seen.values()) == len(listed) and seen["whole-number answer shown rounded"] >= 50
    assert bank_pack.is_template("Given below are two statements: Statement I …") and bank_pack.is_template("x", "match")
    assert not bank_pack.is_template("A body of mass 2 kg moves with a velocity of 3 m/s. Find its kinetic energy.")


# ----------------------------------------------------------------------------------------------
# Replace: what goes, what stays
# ----------------------------------------------------------------------------------------------
def test_replace_needs_admin_and_the_confirmation_word(env):
    server, as_, _ = env

    async def run():
        await server.db.questions.insert_many([_old_q(i) for i in range(3)])
        assert (await as_(STUDENT).post("/api/admin/bank/replace", json={"confirm": "DELETE"})).status_code == 403
        for bad in ({}, {"confirm": "delete"}, {"confirm": "yes"}):
            assert (await as_(ADMIN).post("/api/admin/bank/replace", json=bad)).status_code == 400
        assert await server.db.questions.count_documents({}) == 3
        info = (await as_(ADMIN).get("/api/admin/bank/replace")).json()
        assert info["preview"]["delete"]["questions"] == 3 and info["preview"]["load"]["papers"] == 100
        import bank_pack
        import bank_v2
        assert info["preview"]["load"]["questions"] == bank_pack.manifest()["total"] + len(bank_v2.build())
        assert info["preview"]["load"]["by_exam"]["CUET"] >= 400 and info["preview"]["load"]["animations"] > 0
    asyncio.run(run())


def test_replace_deletes_the_old_bank_and_loads_the_pack(env):
    server, as_, media = env

    async def run():
        db = server.db
        for name in (F_OLD, F_TEACHER, F_PERSONAL):
            (media / name).write_bytes(b"x" * 2048)
        await db.users.insert_many([dict(ADMIN), dict(STUDENT)])
        await db.questions.insert_many([_old_q(i) for i in range(1, 30)] + [_old_q(30, image_url=f"/api/media/{F_OLD}")]
                                       + [_old_q(900, id="mine1", personal=True, owner_id="s-1",
                                                 text=f"My own ![fig](/api/media/{F_PERSONAL})")])
        await db.tests.insert_many([
            {"id": "t-old", "title": "JEE Full Mock #1", "question_ids": ["old1"], "assigned_to": [], "duration_minutes": 30},
            {"id": "t-mine", "title": "My notes quiz", "personal": True, "question_ids": ["mine1"], "assigned_to": ["s-1"],
             "duration_minutes": 10}])
        await db.attempts.insert_many([{"id": "a-old", "test_id": "t-old", "user_id": "s-1"},
                                       {"id": "a-mine", "test_id": "t-mine", "user_id": "s-1"}])
        await db.site_teachers.insert_one({"slug": "sr-sir", "photo": f"/api/media/{F_TEACHER}"})

        st = await _replace(server, as_)
        import bank_pack
        assert st["status"]["deleted"]["questions"] == 30
        assert await db.questions.count_documents({"id": {"$regex": "^old"}}) == 0
        assert await db.questions.count_documents({"id": "mine1"}) == 1
        assert [a["id"] async for a in db.attempts.find({})] == ["a-mine"]
        pack_n = await db.questions.count_documents({"series": bank_pack.PACK_NAME})
        assert pack_n > 5000
        assert st["status"]["loaded"]["questions"] == pack_n + await db.questions.count_documents({"series": "fnjee-v2"})
        exams = set(await db.questions.distinct("exam"))
        assert {"NEET", "JEE Main", "JEE Advanced", "Foundation", "Board", "Olympiad", "CUET"} <= exams

        # figures are saved as files and served as SVG with a locked-down policy
        q = await db.questions.find_one({"explanation_image_url": {"$regex": r"\.svg$"}})
        name = q["explanation_image_url"].rsplit("/", 1)[1]
        assert (media / name).is_file()
        r = await as_(STUDENT).get(q["explanation_image_url"])
        assert r.status_code == 200 and r.headers["content-type"].startswith("image/svg+xml")
        assert "default-src 'none'" in r.headers["content-security-policy"] and b"<svg" in r.content[:400]
        assert not (media / F_OLD).exists() and (media / F_TEACHER).exists() and (media / F_PERSONAL).exists()

        # the first paper of every kind exists, plus both demos; old seeded papers stay away on restart
        ids = {t["id"] async for t in db.tests.find({}, {"id": 1})}
        for pid in FIRST_PAPERS:
            assert "fb2-paper-" + pid in ids, pid
        assert server.NEET_DEMO_ID in ids and "demo-cbt-jee-advanced" in ids
        demo = await db.tests.find_one({"id": server.NEET_DEMO_ID})
        used = [q async for q in db.questions.find({"id": {"$in": demo["question_ids"]}})]
        assert len(used) == 45 and not any("template" in (q.get("tags") or []) for q in used)
        import bank_reset
        assert await bank_reset.old_seeds_retired(db) is True

        pub = (await as_(STUDENT).get("/api/public/papers")).json()
        pub = pub if isinstance(pub, list) else pub.get("papers", [])
        assert {p["exam"] for p in pub} >= {"NEET", "JEE Main", "JEE Advanced", "Foundation", "Board", "Olympiad", "CUET"}

        # running it again gives the same bank, no duplicates
        await _replace(server, as_)
        assert await db.questions.count_documents({"series": bank_pack.PACK_NAME}) == pack_n
    asyncio.run(run())


def test_a_faulty_pack_deletes_nothing(env, tmp_path, monkeypatch):
    server, as_, _ = env

    async def run():
        import bank_pack
        bad = tmp_path / "bad.zip"
        with zipfile.ZipFile(bad, "w") as z:
            z.writestr("neet/physics/11-x.jsonl", json.dumps({"exam": "NEET", "subject": "Physics", "class": "11",
                                                            "chapter": "No Such Chapter", "question": "?"}) + "\n")
        monkeypatch.setattr(bank_pack, "PACK_FILE", bad)
        await server.db.questions.insert_many([_old_q(i) for i in range(5)])
        r = await as_(ADMIN).post("/api/admin/bank/replace", json={"confirm": "DELETE"})
        assert r.status_code == 200
        await server._bank_job["task"]
        st = (await as_(ADMIN).get("/api/admin/bank/replace")).json()["status"]
        assert st["state"] == "failed" and "problems" in st["error"]
        assert await server.db.questions.count_documents({}) == 5
    asyncio.run(run())


# ----------------------------------------------------------------------------------------------
# After the replace: pools, both exam screens, marking
# ----------------------------------------------------------------------------------------------
def test_automatic_pools_skip_written_and_class_9_10_questions(env):
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        c = as_(ADMIN)
        r = (await c.post("/api/tests/random", json={"subjects": ["Physics", "Mathematics"], "count": 400})).json()
        assert r["questions"] and all(q["type"] != "subjective" and q.get("student_class") not in ("9", "10")
                                      for q in r["questions"])
        s = as_(STUDENT)
        r = await s.post("/api/practice/generate", json={"subjects": ["Physics"], "chapters": ["Gravitation"], "count": 20})
        assert r.status_code == 200, r.text
        t = await server.db.tests.find_one({"id": r.json()["id"]})
        qs = [q async for q in server.db.questions.find({"id": {"$in": t["question_ids"]}})]
        assert qs and all(q["student_class"] == "11" and q["type"] != "subjective" for q in qs)
    asyncio.run(run())


def test_written_paper_opens_on_the_classic_screen(env):
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        board = "fb2-paper-board-class-12-physics-1"
        s = as_(STUDENT, cbt_api=True)
        r = await s.post("/api/cbt/attempts/start", json={"test_id": board})
        assert r.status_code == 409 and r.json()["detail"] == "written_paper"
        c = as_(STUDENT)
        a = (await c.post("/api/attempts/start", json={"test_id": board})).json()
        qid = (await server.db.tests.find_one({"id": board}))["question_ids"][0]
        r = await c.post("/api/attempts/submit", json={"attempt_id": a["id"], "answers": [
            {"question_id": qid, "answer": ["my written answer ..."], "time_taken": 60}]})
        assert r.status_code == 200, r.text
        row = next(d for d in (await server.db.attempts.find_one({"id": a["id"]}))["detailed"] if d["question_id"] == qid)
        assert row["result"] == "pending_grading"
    asyncio.run(run())


async def _full_marks_on_cbt(server, as_, paper):
    s = as_(STUDENT, cbt_api=True)
    ex = (await s.get(f"/api/cbt/exam/{paper}")).json()
    a = (await s.post("/api/cbt/attempts/start", json={"test_id": paper})).json()
    qs = {q["id"]: q async for q in server.db.questions.find({"id": {"$in": ex["order"]}})}
    for n, qid in enumerate(ex["order"]):
        q, shown = qs[qid], ex["questions"][qid]
        if q["type"] in ("integer", "numerical"):
            ans = [q["correct"][0]]
        else:
            ans = [shown["options"]["ABCD".index(c)]["id"] for c in q["correct"]]
        r = await s.post(f"/api/cbt/attempts/{a['id']}/response",
                         json={"question_id": qid, "answer": ans, "action": "save", "seq": n + 1})
        assert r.status_code == 200, r.text
    r = await s.post(f"/api/cbt/attempts/{a['id']}/submit", json={})
    assert r.status_code == 200, r.text
    return ex, await server.db.attempts.find_one({"id": r.json()["result_id"]})


def test_cbt_marks_every_exam_pattern_correctly(env):
    """Full marks with the keyed answers on JEE Main, JEE Advanced (multi-correct + numerical), CUET and Olympiad."""
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        for paper, total in (("fb2-paper-jee-main-1", 300), ("fb2-paper-jee-advanced-1", 198),
                             ("fb2-paper-cuet-biology-1", 250), ("fb2-paper-olympiad-class-11-1", 160)):
            ex, res = await _full_marks_on_cbt(server, as_, paper)
            assert res["score"] == total and res["wrong"] == 0, (paper, res["score"])
            if paper.endswith("jee-advanced-1"):
                kinds = collections.Counter(q["type"] for q in ex["questions"].values())
                assert kinds == {"scm": 18, "msq": 18, "numerical": 18}
    asyncio.run(run())


def test_classic_screen_numeric_tolerance_and_partial_marks(env):
    server, as_, _ = env

    async def run():
        await _replace(server, as_)
        db = server.db
        num = await db.questions.find_one({"type": "numerical", "exam": "JEE Advanced"})
        multi = await db.questions.find_one({"type": "mcq_multi", "correct.1": {"$exists": True}})
        await db.tests.insert_one({"id": "t-mix", "title": "Mixed check", "question_ids": [num["id"], multi["id"]],
                                   "assigned_to": [], "duration_minutes": 10, "negative_marking": True, "published": True})
        c = as_(STUDENT)
        a = (await c.post("/api/attempts/start", json={"test_id": "t-mix"})).json()
        near = f"{float(num['correct'][0]) + 0.005:.3f}"
        r = await c.post("/api/attempts/submit", json={"attempt_id": a["id"], "answers": [
            {"question_id": num["id"], "answer": [near]},
            {"question_id": multi["id"], "answer": [multi["correct"][0]]}]})
        assert r.status_code == 200, r.text
        res = await db.attempts.find_one({"id": a["id"]})
        rows = {d["question_id"]: d for d in res["detailed"]}
        assert rows[num["id"]]["result"] == "correct" and rows[num["id"]]["marks_awarded"] == 4
        assert rows[multi["id"]]["result"] == "partial" and rows[multi["id"]]["marks_awarded"] == 1
        assert res["score"] == 5
    asyncio.run(run())


def test_rebuilding_the_papers_keeps_questions_and_results(env):
    """Admin → "Taiyaar papers dobara banao": new papers from the same bank. A paper a student has taken stays
    (hidden) with its result; nothing else is deleted."""
    server, as_, _ = env

    async def run():
        import bank_pack
        import bank_reset
        db = server.db
        await _replace(server, as_)
        _, res = await _full_marks_on_cbt(server, as_, "fb2-paper-jee-main-1")
        n_q, n_att = await db.questions.count_documents({}), await db.attempts.count_documents({})
        # the live bank was loaded before these fixes: no "template" tag, the listed questions still approved
        await db.questions.update_many({}, {"$pull": {"tags": "template"}})
        await db.questions.update_many({"status": "review"}, {"$set": {"status": "approved"}, "$unset": {"review_note": ""}})
        listed = await db.questions.count_documents({"id": {"$in": list(bank_pack.retired())}})

        mid = (await as_(STUDENT, cbt_api=True).post("/api/cbt/attempts/start", json={"test_id": "fb2-paper-cuet-biology-1"})).json()
        assert (await as_(STUDENT).post("/api/admin/bank/papers/rebuild", json={})).status_code == 403
        before = (await as_(ADMIN).get("/api/admin/bank/papers")).json()
        assert before["taken"] == 2 and before["papers"] >= len(FIRST_PAPERS) and before["last"] is None
        r = await as_(ADMIN).post("/api/admin/bank/papers/rebuild", json={})
        assert r.status_code == 200, r.text
        out = r.json()
        assert out["result"]["rev"] == 2 and out["result"]["kept_hidden"] == 2 and out["result"]["sent_to_review"] == listed
        assert out["result"]["tagged"] > 0 and out["papers"] == out["result"]["papers"] and out["taken"] == 0
        if before["template_share"] and out["template_share"]:
            assert out["template_share"] <= before["template_share"]

        assert await db.questions.count_documents({}) == n_q and await db.attempts.count_documents({}) == n_att
        old = await db.tests.find_one({"id": "fb2-paper-jee-main-1"})
        assert old["published"] is False and old["retired"] is True and len(old["question_ids"]) == 75
        assert await db.tests.find_one({"id": "fb2-paper-neet-full-1"}) is None          # nobody took it: replaced
        new = await db.tests.find_one({"id": "fb2-paper-jee-main-1-r2"})
        assert new["published"] is True and new["paper_key"] == "jee-main-1" and len(new["question_ids"]) == 75
        qs = [q async for q in db.questions.find({"id": {"$in": new["question_ids"]}})]
        assert all(q["status"] == "approved" for q in qs)
        # students see the new paper, not the hidden one; the old result still opens
        listing = (await as_(STUDENT).get("/api/tests")).json()
        ids = {t["id"] for t in listing}
        assert "fb2-paper-jee-main-1-r2" in ids and "fb2-paper-jee-main-1" not in ids
        assert (await as_(STUDENT).get(f"/api/attempts/{res['id']}")).status_code == 200
        # the hidden paper still opens for the student who took it, not for anyone else
        assert (await as_(STUDENT, cbt_api=True).get("/api/cbt/exam/fb2-paper-jee-main-1")).status_code == 200
        other = {**STUDENT, "id": "someone-else", "email": "other@x.in"}
        assert (await as_(other, cbt_api=True).get("/api/cbt/exam/fb2-paper-jee-main-1")).status_code == 403
        assert (await as_(other, cbt_api=True).post("/api/cbt/attempts/start", json={"test_id": "fb2-paper-jee-main-1"})).status_code == 403
        s2 = as_(STUDENT, cbt_api=True)
        assert (await s2.get("/api/cbt/exam/fb2-paper-cuet-biology-1")).status_code == 200
        again_start = await s2.post("/api/cbt/attempts/start", json={"test_id": "fb2-paper-cuet-biology-1"})
        assert again_start.status_code == 200 and again_start.json()["id"] == mid["id"]            # resumes
        done = await s2.post(f"/api/cbt/attempts/{mid['id']}/submit", json={})
        assert done.status_code == 200, done.text
        # a second run makes "-r3" papers and leaves approved-again questions alone
        one = next(iter(bank_pack.retired()))
        if await db.questions.find_one({"id": one}):
            await db.questions.update_one({"id": one}, {"$set": {"status": "approved"}})
        again = (await as_(ADMIN).post("/api/admin/bank/papers/rebuild", json={})).json()
        assert again["result"]["rev"] == 3 and again["result"]["sent_to_review"] == 0
        assert await db.tests.find_one({"id": "fb2-paper-jee-main-1-r2"}) is None
        assert (await db.tests.find_one({"id": "fb2-paper-jee-main-1-r3"}))["published"] is True
        # practice keeps template questions to a fifth
        t = await server.practice_generate(server.PracticeIn(subjects=["Chemistry"], count=20), STUDENT)
        got = [q async for q in db.questions.find({"id": {"$in": t["question_ids"]}})]
        assert sum(bank_pack.is_template(q["text"], q.get("style")) for q in got) <= 4
    asyncio.run(run())
