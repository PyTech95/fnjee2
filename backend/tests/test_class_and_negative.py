"""Meeting 21 Dec: DPP gave no negative marks, and Class 11 questions turned up in Class 12 sets."""
import asyncio
import collections
import os
import sys

import mongomock_motor
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("MONGO_URL", "mongodb://localhost:27017")
os.environ.setdefault("DB_NAME", "fnjee_test")
os.environ.setdefault("JWT_SECRET", "x" * 40)
os.environ.setdefault("CORS_ORIGINS", "http://localhost:3000")

import server  # noqa: E402

STUDENT = {"id": "s1", "role": "student", "email": "s@x", "name": "S"}


def _q(i, subject, cls, chapter, neg=1):
    return {"id": f"{subject[:2]}{cls}-{chapter[:4]}-{i}", "type": "mcq_single", "subject": subject, "student_class": cls,
            "chapter": chapter, "status": "approved", "marks": 4, "negative_marks": neg, "text": f"Q {i}",
            "options": ["a", "b", "c", "d"], "correct": ["A"], "tags": ["direct"], "exam": "JEE Main"}


@pytest.fixture
def db(monkeypatch):
    d = mongomock_motor.AsyncMongoMockClient()["cls"]
    monkeypatch.setattr(server, "db", d)
    docs = []
    for i in range(30):
        docs += [_q(i, "Mathematics", "11", "Probability"), _q(i, "Mathematics", "12", "Probability"),
                 _q(i, "Mathematics", "11", "Sets"), _q(i, "Mathematics", "12", "Matrices"),
                 _q(i, "Physics", "11", "Laws of Motion"), _q(i, "Physics", "12", "Current Electricity")]
    asyncio.run(d.questions.insert_many(docs))
    asyncio.run(d.users.insert_one(dict(STUDENT)))
    return d


def _classes(d, test_id):
    async def go():
        t = await d.tests.find_one({"id": test_id})
        qs = await d.questions.find({"id": {"$in": t["question_ids"]}}).to_list(500)
        return t, collections.Counter(q["student_class"] for q in qs)
    return asyncio.run(go())


def test_dpp_class_xii_with_a_chapter_keeps_to_class_12(db):
    r = asyncio.run(server.dpp_generate({"subjects": ["Mathematics"], "student_class": "12", "chapters": ["Probability"],
                                         "count": 20, "regenerate": True}, STUDENT))
    t, cls = _classes(db, r["test_id"])
    assert cls == {"12": 20}
    assert "12::" not in t["title"]


def test_dpp_grid_and_drills_mark_wrong_answers_negative(db):
    r = asyncio.run(server.dpp_generate({"subjects": ["Physics"], "student_class": "11", "count": 10, "regenerate": True}, STUDENT))
    t, cls = _classes(db, r["test_id"])
    assert cls == {"11": 10}
    assert t["negative_marking"] is True
    src = open(os.path.join(os.path.dirname(__file__), "..", "server.py"), encoding="utf-8").read()
    assert '"negative_marking": False' not in src      # DPP, wrong-only drill, notes quiz, weakness drill


def test_picker_lists_shared_chapters_once_per_class(db):
    rows = asyncio.run(server.practice_chapters(STUDENT))
    prob = sorted((r["student_class"], r["key"], r["count"]) for r in rows if r["chapter"] == "Probability")
    assert prob == [("11", "11::Probability", 30), ("12", "12::Probability", 30)]
    sets = [r for r in rows if r["chapter"] == "Sets"]
    assert sets[0]["key"] == "Sets" and sets[0]["student_class"] == "11"


def test_practice_by_class_and_by_class_chapter(db):
    t = asyncio.run(server.practice_generate(server.PracticeIn(subjects=["Mathematics"], classes=["12"], count=30), STUDENT))
    assert _classes(db, t["id"])[1] == {"12": 30}
    t = asyncio.run(server.practice_generate(server.PracticeIn(subjects=["Mathematics"], chapters=["11::Probability", "Matrices"],
                                                               count=40, allow_repeat=True), STUDENT))
    t2, cls = _classes(db, t["id"])
    assert set(cls) <= {"11", "12"} and sum(cls.values()) == 40
    async def chapters_of():
        qs = await db.questions.find({"id": {"$in": t2["question_ids"]}}).to_list(100)
        return {(q["student_class"], q["chapter"]) for q in qs}
    assert asyncio.run(chapters_of()) <= {("11", "Probability"), ("12", "Matrices")}


def test_chapter_filter_shapes():
    assert server.chapter_filter([]) == {}
    assert server.chapter_filter(["Sets"]) == {"chapter": {"$in": ["Sets"]}}
    assert server.chapter_filter(["12::Probability"]) == {"chapter": "Probability", "student_class": "12"}
    both = server.chapter_filter(["Sets", "12::Probability"])
    assert both == {"$or": [{"chapter": {"$in": ["Sets"]}}, {"chapter": "Probability", "student_class": "12"}]}
    assert server.with_filter({"$or": [1]}, both) == {"$and": [{"$or": [1]}, both]}
    assert server.chapter_names(["12::Probability", "Sets"]) == ["Probability", "Sets"]


def test_wrong_answers_lose_marks_in_a_dpp_on_the_exam_screen(db):
    """End to end on the CBT screen: 10 wrong answers in today's DPP give −10 (they gave 0 before)."""
    import httpx
    import cbt
    from fastapi import FastAPI

    async def _me():
        return STUDENT
    app = FastAPI()
    cbt.register_cbt(app, server.db, server.get_current_user, server.require_role, on_submit=server.after_submit,
                     gate=server._student_gate, norm_fields=server.norm_paper_fields)
    app.dependency_overrides[server.get_current_user] = _me

    async def run():
        r = await server.dpp_generate({"subjects": ["Physics"], "student_class": "12", "count": 10, "regenerate": True}, STUDENT)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as s:
            ex = (await s.get(f"/api/cbt/exam/{r['test_id']}")).json()
            a = (await s.post("/api/cbt/attempts/start", json={"test_id": r["test_id"]})).json()
            for n, qid in enumerate(ex["order"]):
                wrong = ex["questions"][qid]["options"][1]["id"]        # every key is "A", so "B" is wrong
                res = await s.post(f"/api/cbt/attempts/{a['id']}/response",
                                   json={"question_id": qid, "answer": [wrong], "action": "save", "seq": n + 1})
                assert res.status_code == 200, res.text
            done = (await s.post(f"/api/cbt/attempts/{a['id']}/submit", json={})).json()
        return await server.db.attempts.find_one({"id": done["result_id"]})
    res = asyncio.run(run())
    assert res["wrong"] == 10 and res["score"] == -10
