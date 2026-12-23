"""Questions in fnjee-pack-2026-12 that should not reach students (found 23 Dec after students' feedback).
Writes <pack>.retired.txt: one "question id<TAB>reason" per line. Run: python3 -I find_defects.py <pack.zip> <out.txt>"""
import collections, hashlib, json, math, re, sys, zipfile
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
import bank_pack_check as chk

pack, out = sys.argv[1], sys.argv[2]
recs = []
with zipfile.ZipFile(pack) as z:
    for n in sorted(z.namelist()):
        if n.endswith(".jsonl"):
            for line in z.read(n).decode("utf-8").splitlines():
                if line.strip():
                    recs.append(json.loads(line))

def qid(r):
    return "fq-" + hashlib.sha1(f"{r['exam']}|{chk.norm_key(r['question'])}|{'|'.join(r.get('options') or [])}".encode()).hexdigest()[:16]

def base(s):          # "analogous organs (convergent evolution)" → "analogous organs"
    return re.sub(r"\s*\([^()]*\)\s*$", "", (s or "").strip()).strip().lower().rstrip(".")

TEMPLATE = re.compile(r"^(given below are two statements|examine the (following )?statements|read the (following )?statements"
                      r"|read the statements given below|consider the following statements|state whether each"
                      r"|complete each of the following|match list|assertion|the following statements refer to"
                      r"|select all the correct statements|mark each correct statement)", re.I)
SUP = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")
def value(shown):     # "1.51 × 10⁵" → 151000.0, "−1420" → -1420.0, anything else → None
    t = shown.replace("−", "-").replace(",", "").strip()
    m = re.match(r"^(-?\d+(?:\.\d+)?)(?:\s*×\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?(?:\s*[A-Za-zμΩ°/²³ ⁻¹·]*)?$", t)
    if not m:
        return None
    return float(m.group(1)) * (10 ** int(m.group(2).translate(SUP)) if m.group(2) else 1)

def direct(r):
    return r.get("style") in (None, "direct") and not TEMPLATE.match(r["question"].strip())

NUM = re.compile(r"^[-−]?\d+(?:\.\d+)?$")
bad = {}
def flag(r, why):
    bad.setdefault(qid(r), why)

# 1) an exact whole-number answer shown rounded (sum = 1196, option says "1200")
for r in recs:
    if not r.get("check") or "nearest" in r["question"].lower():
        continue
    try:
        want = chk.safe_eval(r["check"].lstrip("="))
    except Exception:
        continue
    if not (abs(want - round(want)) < 1e-9 and abs(want) < 1e7):
        continue
    if r["type"] == "mcq_single" and r.get("options"):
        v = value(r["options"]["ABCD".index(r["answer"])])
        if v is not None and not math.isclose(v, want, rel_tol=1e-9, abs_tol=1e-9):
            flag(r, "whole-number answer shown rounded")
    elif r["type"] in ("integer", "numerical"):
        try:
            if float(str(r["answer"]).replace("−", "-")) != round(want):
                flag(r, "whole-number answer shown rounded")
        except ValueError:
            pass

# 2) two options that are the same thing ("homologous organs" and "homologous organs (divergent evolution)")
for r in recs:
    o = [base(x) for x in (r.get("options") or [])]
    if r["type"] == "mcq_single" and len(o) == 4 and len(set(o)) < 4 and direct(r):
        flag(r, "two options mean the same")

# 3) fact-table questions with a second correct option. Facts come from "X — Y." solutions.
pair = collections.defaultdict(set)      # x → {y}
PAIR = re.compile(r"(?:^|\. )([^.—]{2,80}) — ([^.—]{2,90})\.$")
facts = []
for r in recs:
    m = PAIR.search(r.get("solution") or "")
    if m and r["type"] == "mcq_single" and direct(r) and r.get("options") and not re.search(r"[\dπ√]", " ".join(r["options"])):
        x, y = base(m.group(1)), base(m.group(2))
        pair[x].add(y); pair[y].add(x)
        facts.append((r, x, y))
for r, x, y in facts:
    key = base(r["options"]["ABCD".index(r["answer"])])
    other = x if key == y else y if key == x else None
    if other is None:
        continue
    for i, opt in enumerate(r["options"]):
        b = base(opt)
        if "ABCD"[i] != r["answer"] and b != key and b in pair[other]:
            flag(r, "a second option is also correct")
            break

# 4) stems that read as a filled-in template
for r in recs:
    q = r["question"].strip()
    if not direct(r) or r["type"] != "mcq_single":
        continue
    if q[:1].islower() and not re.match(r"^(pH|pKa|pOH|sp|d-|f-|p-|s-|n-|x|y|a|f\(|cos|sin|tan|log|ln|e\^|i\b|d/dx|lim)", q):
        flag(r, "stem is a sentence fragment")
    elif r["subject"] == "Biology" and re.search(r"\b[a-z]+/[a-z]+\b", q) and not re.search(r"\b(and/or|km/h|m/s|g/mol|his/her)\b", q):
        flag(r, "stem has an unfilled either/or slot")

by = collections.Counter(bad.values())
with open(out, "w", encoding="utf-8") as f:
    f.write("# Questions of fnjee-pack-2026-12 kept out of students' papers (status: review). id<TAB>reason\n")
    for k in sorted(bad):
        f.write(f"{k}\t{bad[k]}\n")
print(len(bad), "questions:", dict(by))
ex = collections.defaultdict(list)
ids = {qid(r): r for r in recs}
for k, why in bad.items():
    if len(ex[why]) < 2: ex[why].append(ids[k])
for why, rs in ex.items():
    for r in rs: print(f"[{why}] {r['question'][:100]} | {r.get('options')} → {r['answer']}")
