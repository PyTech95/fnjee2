"""Automatic papers draw from the whole bank and keep statement-set questions to about a quarter."""
import asyncio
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


def _q(i, shell):
    return {"id": f"q{i}", "type": "mcq_single", "subject": "Physics", "student_class": "11", "chapter": "Kinematics",
            "status": "approved", "marks": 4, "negative_marks": 1, "text": f"Question {i}", "options": ["a", "b", "c", "d"],
            "correct": ["A"], "tags": ["statements", "statement-set"] if shell else ["direct"]}


@pytest.fixture
def bank(monkeypatch):
    db = mongomock_motor.AsyncMongoMockClient()["mix"]
    monkeypatch.setattr(server, "db", db)
    return db


def test_statement_sets_are_at_most_a_quarter(bank):
    async def go():
        await bank.questions.insert_many([_q(i, i % 10 < 6) for i in range(400)])   # 60 % statement sets, like the pack
        for n in (4, 10, 20, 45):
            got = await server.sample_questions(server.auto_pool(), n)
            sets = sum("statement-set" in q["tags"] for q in got)
            assert len(got) == n and len({q["id"] for q in got}) == n
            assert sets <= n // 4, (n, sets)
    asyncio.run(go())


def test_every_template_kind_counts_towards_the_limit(bank):
    """23 Dec: only "statement-set" was limited; two-statement, Assertion–Reason and Match questions filled the gap."""
    async def go():
        docs = []
        for i in range(400):
            q = _q(i, False)
            q["tags"] = [["statements"], ["assertion-reason"], ["match"], ["template"], ["statement-set"], ["direct"], [], []][i % 8]
            docs.append(q)
        await bank.questions.insert_many(docs)
        for n in (5, 10, 20, 45):
            got = await server.sample_questions(server.auto_pool(), n)
            templ = sum(bool(set(q["tags"]) - {"direct"}) for q in got)
            assert len(got) == n and templ <= n // 5, (n, templ)
    asyncio.run(go())


def test_statement_sets_fill_in_when_the_others_run_out(bank):
    async def go():
        await bank.questions.insert_many([_q(i, i >= 3) for i in range(20)])   # only 3 plain questions
        got = await server.sample_questions(server.auto_pool(), 10)
        assert len(got) == 10 and sum("statement-set" not in q["tags"] for q in got) == 3
        assert await server.sample_questions({"subject": "Biology"}, 5) == []
    asyncio.run(go())


def test_practice_draws_from_the_whole_bank(bank, monkeypatch):
    async def go():
        await bank.questions.insert_many([_q(i, False) for i in range(6000)])
        user = {"id": "s1", "role": "student"}
        seen = set()
        for _ in range(3):
            t = await server.practice_generate(server.PracticeIn(subjects=["Physics"], count=50), user)
            seen.update(t["question_ids"])
        # the old code read the first 5,000 rows only: q5000…q5999 could never be picked
        assert any(int(x[1:]) >= 5000 for x in seen)
        with pytest.raises(Exception):
            server.PracticeIn(count=100000)
    asyncio.run(go())
