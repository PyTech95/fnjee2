"""The practice pack (25 Dec 2026): about 2 lakh ordinary, textbook-style questions — worked numericals and geometry
with figures — written as "families" (one kind of problem, many sets of numbers) in backend/qgen and shipped as
bank_packs/fnjee-practice-2026-12.zip. The admin ADDS it to the live bank; nothing is deleted.

    cd backend && python -m pytest -n 0 -p no:cacheprovider tests/test_practice_pack.py
"""
import asyncio
import collections
import json
import os
import re
import sys
import zipfile

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_bank_replace as tbr                                              # noqa: E402  (its fixtures and helpers)

small_pack, env = tbr.small_pack, tbr.env
ADMIN, STUDENT = tbr.ADMIN, tbr.STUDENT


@pytest.fixture(scope="module")
def small_practice(tmp_path_factory):
    """Three questions of every kind for every exam and type, cut from the real practice pack."""
    import bank_pack
    out = tmp_path_factory.mktemp("practice") / "small-practice.zip"
    per, keep, figs = collections.Counter(), collections.defaultdict(list), set()
    with zipfile.ZipFile(bank_pack.ADDED_FILE) as z:
        for name in bank_pack._members(z):
            for line in z.read(name).decode("utf-8").splitlines():
                r = json.loads(line)
                k = (r["family"], r["exam"], r["type"])
                if per[k] >= 3:
                    continue
                per[k] += 1
                keep[name].append(line)
                if r.get("figure"):
                    figs.add(r["figure"])
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as w:
            for name, lines in keep.items():
                w.writestr(name, "\n".join(lines) + "\n")
            for f in figs:
                w.writestr(f, z.read(f))
    return out


# ----------------------------------------------------------------------------------------------
# The generator
# ----------------------------------------------------------------------------------------------
def test_every_family_gives_questions_that_pass_the_checker():
    from qgen import build
    fams = build.load_families()
    recs, figs, counts = build.generate(fams, per=4)            # raises on the first record the checker rejects
    assert len(fams) >= 200 and all(counts[f.name] >= 1 for f in fams), [f.name for f in fams if not counts[f.name]]
    assert {r["subject"] for r in recs} == {"Mathematics", "Physics", "Chemistry", "Biology"}
    assert {r["exam"] for r in recs} == {"NEET", "JEE Main", "JEE Advanced", "Foundation", "Board", "Olympiad", "CUET"}
    for r in recs:
        assert r["family"] and r["solution"] and ("figure" not in r or r["figure"] in figs)
        if r["type"] == "mcq_single":
            assert len(set(r["options"])) == 4 and r["answer"] in "ABCD"
        # the plain text a student reads: no code leftovers, no letter subscripts that some phones cannot show
            assert not re.search(r"\bNone\b|\bnan\b|\{[A-Za-z_]|[ₙₑᵣ]", r["question"] + " " + r["solution"]), r["question"]


def test_the_same_question_comes_out_every_time():
    from qgen import build, core
    fams = build.load_families(["m10_", "p11_k", "c11_mole", "b12_mendel"])
    first = [core.make(f, i) for f in fams for i in range(15)]
    again = [core.make(f, i) for f in fams for i in range(15)]
    assert first == again and any(first)


def test_geometry_figures_are_small_svgs_drawn_from_the_numbers():
    from qgen import build
    recs, figs, _ = build.generate(build.load_families(["m9g", "m10g"]), per=6)
    with_fig = [r for r in recs if r.get("figure")]
    assert len({r["family"] for r in with_fig}) >= 15
    for r in with_fig:
        svg = figs[r["figure"]].decode()
        assert svg.startswith("<svg") and "<script" not in svg and len(svg) < 20000 and 20 <= len(r["figure_alt"]) <= 400


# ----------------------------------------------------------------------------------------------
# The pack in the repo
# ----------------------------------------------------------------------------------------------
def test_practice_pack_in_the_repo_passes_the_checker():
    import bank_pack
    path = bank_pack.added_pack()
    assert path, "bank_packs/fnjee-practice-2026-12.zip is missing"
    res, man = bank_pack.check(path), bank_pack.manifest(path)
    assert res["questions"] == man["total"] >= 200000 and res["families"] == man["families"] >= 200
    assert set(man["by_exam"]) == {"NEET", "JEE Main", "JEE Advanced", "Foundation", "Board", "Olympiad", "CUET"}
    letters, kinds, with_fig, ids = collections.Counter(), collections.Counter(), 0, set()
    for rec in bank_pack.iter_records(path):
        kinds[rec["family"]] += 1
        with_fig += bool(rec.get("figure"))
        if rec["type"] == "mcq_single":
            letters[rec["answer"]] += 1
        ids.add(bank_pack.to_doc(rec, {}, "", bank_pack.ADDED_NAME, bank_pack.ADDED_SOURCE)["id"])
    assert len(ids) == man["total"]                                           # every question gets its own id
    assert max(kinds.values()) <= bank_pack.FAMILY_MAX and with_fig == man["question_figures"] >= 10000
    total = sum(letters.values())
    assert all(0.23 <= letters[x] / total <= 0.27 for x in "ABCD"), letters   # the key is not mostly B or C


def test_pack_in_the_repo_is_what_the_generator_makes():
    """The zip is built by `python -m qgen.build bank_packs/fnjee-practice-2026-12.zip`. If a family is changed
    and the pack is not rebuilt, the first questions the family makes are no longer the ones in the pack."""
    import bank_pack
    from qgen import build, core
    in_pack, exact = set(), set()
    for r in bank_pack.iter_records(bank_pack.added_pack()):
        in_pack.add((r["family"], r["question"]))
        exact.add((r["family"], r["question"], r["answer"], tuple(r["options"]), r["solution"]))
    made = found = same = 0
    for fam in build.load_families()[::7]:                  # every seventh family: 31 of them
        seen = set()
        for i in range(40):
            rec = core.make(fam, i)
            if not rec or rec["question"] in seen:          # the pack keeps the first of two draws with the same wording
                continue
            seen.add(rec["question"])
            made += 1
            if (rec["family"], rec["question"]) in in_pack:
                found += 1
                same += (rec["family"], rec["question"], rec["answer"], tuple(rec["options"]), rec["solution"]) in exact
    # a few wordings are left out because another kind of question, or the main pack, already has them
    assert made > 500 and found >= 0.97 * made and same == found, (made, found, same)


def test_practice_pack_repeats_nothing_the_bank_already_has():
    """Adding the pack to the live bank must not give a student the same question twice."""
    import bank_pack
    import bank_v2
    chk = bank_pack.chk
    have = {chk.norm_key(r["question"]) for r in bank_pack.iter_records()} | {chk.norm_key(d["text"]) for d in bank_v2.build()}
    again = [r["question"] for r in bank_pack.iter_records(bank_pack.added_pack()) if chk.norm_key(r["question"]) in have]
    assert not again, again[:3]


def test_everyday_things_have_everyday_values():
    """A scooter at 100 m/s or a runner at 60 m/s is right arithmetic and wrong to the eye: questions about
    vehicles and people keep to speeds they can have (qgen.core.MOVERS)."""
    import bank_pack
    from qgen import core
    mover = re.compile(r"\b(" + "|".join(core.MOVERS) + r")\b")
    speed = re.compile(r"(\d+(?:\.\d+)?) (m/s|km/h)(?!²)")
    people = re.compile(r"\b(runs|jogs|walks) (once|twice|\d+ times) round\b")
    worst = {}
    for r in bank_pack.iter_records(bank_pack.added_pack()):
        if r["subject"] != "Physics":
            continue
        who = set(mover.findall(r["question"]))
        if len(who) != 1 and not people.search(r["question"]):
            continue
        key = r["options"]["ABCD".index(r["answer"])] if r["options"] else ""
        top = core.MOVERS[who.pop()][0] if len(who) == 1 else 11
        for v, unit in speed.findall(r["question"] + " " + key):
            ms = float(v) / (3.6 if unit == "km/h" else 1)
            if ms > top + 1e-9:
                worst[r["family"]] = r["question"]
    assert not worst, worst
    # masses and heights that used to slip through
    for r in bank_pack.iter_records(bank_pack.added_pack()):
        q = r["question"]
        m = re.search(r"\b(tree|pole|lamp post) (\d+)(√3)? m high", q)
        assert not m or float(m.group(2)) * (1.74 if m.group(3) else 1) <= 31, q
        m = re.search(r"\b[Ll]adder (\d+) m long", q)
        assert not m or int(m.group(1)) <= 26 or "fire engine" in q, q


def test_practice_records_become_app_questions():
    import bank_pack
    rec = next(r for r in bank_pack.iter_records(bank_pack.added_pack()) if r.get("figure") and r["type"] == "mcq_single")
    doc = bank_pack.to_doc(rec, {rec["figure"]: "/api/media/" + "f" * 24 + ".svg"}, "2026-12-25T00:00:00+00:00",
                           bank_pack.ADDED_NAME, bank_pack.ADDED_SOURCE)
    assert doc["family"] == rec["family"] and doc["series"] == "fnjee-practice-2026-12" and doc["status"] == "approved"
    assert doc["image_url"].endswith(".svg") and doc["correct"] == [rec["answer"]] and "template" not in doc["tags"]
    assert bank_pack.meta_of(doc)["family"] == rec["family"] and not bank_pack.meta_of(doc)["shell"]
    old = next(iter(bank_pack.iter_records()))                                # the first pack is untouched
    assert "family" not in bank_pack.to_doc(old, {}, "") and bank_pack.to_doc(old, {}, "")["series"] == bank_pack.PACK_NAME


def test_papers_use_practice_questions_in_measure():
    """With both packs loaded every paper is still made, a paper has at most two questions of one kind, and
    practice questions stay a set share of a subject (Biology in particular is not turned into arithmetic)."""
    import bank_pack
    import bank_reset
    import bank_v2
    v2 = bank_v2.build()
    meta = [bank_pack.meta_of(d) for d in v2]
    skip = {bank_pack.chk.norm_key(d["text"]) for d in v2}
    for _, m in bank_pack.iter_docs({}, skip):
        meta.extend(m)
    for _, m in bank_pack.iter_docs({}, skip, bank_pack.added_pack(), bank_pack.ADDED_NAME, bank_pack.ADDED_SOURCE):
        meta.extend(m)
    papers = bank_reset.plan_papers(meta)
    assert len(papers) == len(bank_reset.paper_specs()) == 100
    mm = {m["id"]: m for m in meta}
    every = [q for p in papers for q in p["question_ids"]]
    assert len(every) == len(set(every))
    share = collections.defaultdict(lambda: [0, 0])
    for p in papers:
        kinds = collections.Counter(mm[q]["family"] for q in p["question_ids"] if mm[q]["family"])
        assert not kinds or max(kinds.values()) <= bank_reset.FAMILY_PER_PAPER, (p["id"], kinds.most_common(2))
        for q in p["question_ids"]:
            share[mm[q]["subject"]][0] += bool(mm[q]["family"])
            share[mm[q]["subject"]][1] += 1
    got = {s: round(a / b, 3) for s, (a, b) in share.items()}
    for subject, cap in bank_reset.PRACTICE_SHARE.items():
        assert got[subject] <= cap + 0.03, got
    assert got["Physics"] >= 0.3 and got["Mathematics"] >= 0.4 and got["Biology"] >= 0.02, got
    ordinary = sum(not mm[q]["shell"] for q in every) / len(every)
    assert ordinary >= 0.74, ordinary                                          # was 0.68 before the practice pack
    # template questions (statements, Assertion–Reason, Match List): few in Mathematics and Physics
    templ = collections.defaultdict(lambda: [0, 0])
    for q in every:
        templ[mm[q]["subject"]][0] += bool(mm[q]["shell"])
        templ[mm[q]["subject"]][1] += 1
    assert templ["Mathematics"][0] / templ["Mathematics"][1] <= 0.13 and templ["Physics"][0] / templ["Physics"][1] <= 0.14, dict(templ)
    assert bank_reset.template_cap(20, "Mathematics") == 1 and bank_reset.template_cap(30, "Physics") == 3 and bank_reset.template_cap(90, "Biology") == 18
    assert bank_reset.template_cap(20, None) == bank_reset.template_cap(20, {"$in": ["Physics"]}) == 4


# ----------------------------------------------------------------------------------------------
# Admin → "Naye practice questions jodo"
# ----------------------------------------------------------------------------------------------
def test_adding_the_practice_pack_deletes_nothing_and_rebuilds_papers(env, small_practice, monkeypatch):
    server, as_, media = env

    async def run():
        import bank_pack
        db = server.db
        await tbr._replace(server, as_)
        monkeypatch.setattr(bank_pack, "ADDED_FILE", small_practice)
        total = bank_pack.manifest(small_practice)["total"]
        assert total > 1500
        _, res = await tbr._full_marks_on_cbt(server, as_, "fb2-paper-jee-main-1")
        before_ids = {d["id"] async for d in db.questions.find({}, {"id": 1})}
        n_att, n_users = await db.attempts.count_documents({}), await db.users.count_documents({})

        assert (await as_(STUDENT).get("/api/admin/bank/add")).status_code == 403
        assert (await as_(STUDENT).post("/api/admin/bank/add", json={})).status_code == 403
        info = (await as_(ADMIN).get("/api/admin/bank/add")).json()
        assert info["available"] and info["pack"]["total"] == total and info["in_bank"] == 0 and not info["running"]
        assert info["pack"]["families"] >= 200 and info["pack"]["question_figures"] > 100       # counted from the zip when it has no manifest

        r = await as_(ADMIN).post("/api/admin/bank/add", json={})
        assert r.status_code == 200, r.text
        await server._bank_job["task"]
        info = (await as_(ADMIN).get("/api/admin/bank/add")).json()
        st = info["status"]
        assert st["state"] == "done" and st["added"] == total and st["already_there"] == 0 and st["papers"] >= 12, st
        assert info["in_bank"] == total and info["bank_total"] == len(before_ids) + total

        # nothing that was there has gone or changed hands
        after_ids = {d["id"] async for d in db.questions.find({}, {"id": 1})}
        assert before_ids <= after_ids and len(after_ids) == len(before_ids) + total
        assert await db.attempts.count_documents({}) == n_att and await db.users.count_documents({}) == n_users
        assert (await as_(STUDENT).get(f"/api/attempts/{res['id']}")).status_code == 200
        old = await db.tests.find_one({"id": "fb2-paper-jee-main-1"})
        assert old["retired"] is True and old["published"] is False                 # taken: kept, hidden
        new = await db.tests.find_one({"id": "fb2-paper-jee-main-1-r2"})
        assert new and new["published"] is True and len(new["question_ids"]) == 75

        # the new questions are ordinary app questions; figures are files in the media folder
        q = await db.questions.find_one({"series": bank_pack.ADDED_NAME, "image_url": {"$nin": [None, ""]}})
        assert q["family"] and q["status"] == "approved" and q["source"] == bank_pack.ADDED_SOURCE
        assert (media / q["image_url"].rsplit("/", 1)[1]).is_file()
        used = [x async for x in db.questions.find({"id": {"$in": new["question_ids"]}}, {"_id": 0, "family": 1})]
        kinds = collections.Counter(x["family"] for x in used if x.get("family"))
        assert kinds and max(kinds.values()) <= 2                                   # in the new paper, two of a kind at most

        # a student gets the question and nothing of the bank's bookkeeping (kind, pack, source, tags)
        seen = await as_(STUDENT).get(f"/api/tests/{new['id']}?include_questions=true")
        assert seen.status_code == 200, seen.text
        qs = seen.json()["questions"]
        assert len(qs) == 75 and not any(set(q) & {"family", "series", "source", "tags", "correct"} for q in qs)
        staff = (await as_(ADMIN).get(f"/api/tests/{new['id']}?include_questions=true")).json()["questions"]
        assert any(q.get("family") for q in staff) and all("correct" in q for q in staff)

        # running it again adds nothing twice
        r = await as_(ADMIN).post("/api/admin/bank/add", json={})
        assert r.status_code == 200
        await server._bank_job["task"]
        st = (await as_(ADMIN).get("/api/admin/bank/add")).json()["status"]
        assert st["state"] == "done" and st["added"] == 0 and st["already_there"] == total
        assert await db.questions.count_documents({}) == len(after_ids)

        # automatic sets: at most two of a kind while the bank has other questions, never more than four
        picked = await server.sample_questions({"exam": "JEE Main", "subject": "Physics"}, 30)
        assert len(picked) == 30 and len({d["id"] for d in picked}) == 30
        kinds = collections.Counter(d["family"] for d in picked if d.get("family"))
        assert kinds and max(kinds.values()) <= 2, kinds.most_common(3)
        # statement-type template questions: a tenth of a Physics set, a twentieth of a Mathematics set
        templ = lambda docs: sum(bool(set(d.get("tags") or []) & set(bank_pack.TEMPLATE_TAGS)) for d in docs)      # noqa: E731
        assert templ(picked) <= 3, templ(picked)
        maths = await server.sample_questions({"exam": "JEE Main", "subject": "Mathematics"}, 20)
        assert len(maths) == 20 and templ(maths) <= 1, templ(maths)
        one_chapter = await server.sample_questions({"exam": "Foundation", "subject": "Mathematics", "chapter": "Real Numbers"}, 12)
        kinds = collections.Counter(d["family"] for d in one_chapter if d.get("family"))
        assert not kinds or max(kinds.values()) <= 4

    asyncio.run(run())


def test_a_full_replace_loads_the_practice_pack_too(env, small_practice, monkeypatch):
    server, as_, _ = env

    async def run():
        import bank_pack
        monkeypatch.setattr(bank_pack, "ADDED_FILE", small_practice)
        total = bank_pack.manifest(small_practice)["total"]
        pre = (await as_(ADMIN).get("/api/admin/bank/replace")).json()["preview"]
        st = await tbr._replace(server, as_)
        assert await server.db.questions.count_documents({"series": bank_pack.ADDED_NAME}) == total
        n = await server.db.questions.count_documents({"series": {"$in": [bank_pack.PACK_NAME, bank_pack.ADDED_NAME]}})
        assert 0 <= st["status"]["loaded"]["questions"] - n <= 600 and 0 <= pre["load"]["questions"] - st["status"]["loaded"]["questions"] <= 40

    asyncio.run(run())


def test_a_faulty_practice_pack_adds_nothing(env, tmp_path, monkeypatch):
    server, as_, _ = env

    async def run():
        import bank_pack
        await tbr._replace(server, as_)
        n = await server.db.questions.count_documents({})
        bad = tmp_path / "bad.zip"
        with zipfile.ZipFile(bad, "w") as z:
            z.writestr("neet/physics/11-laws-of-motion.jsonl", json.dumps({"exam": "NEET", "question": "?"}) + "\n")
        monkeypatch.setattr(bank_pack, "ADDED_FILE", bad)
        await as_(ADMIN).post("/api/admin/bank/add", json={})
        await server._bank_job["task"]
        st = (await as_(ADMIN).get("/api/admin/bank/add")).json()["status"]
        assert st["state"] == "failed" and "problems" in st["error"]
        assert await server.db.questions.count_documents({}) == n

    asyncio.run(run())
