"""Seed a JEE-Advanced-style demo CBT exam (idempotent, deterministic ids).

Creates 3 subjects (Physics, Chemistry, Mathematics), each with two sections:
  Section 1 — Single Correct MCQ  (+3 / -1)
  Section 2 — Numerical / Integer (+4 /  0)
Each section carries the standard NTA marking-scheme instruction text so the
exam screen can show it above the questions, exactly like the real interface.
"""
import uuid
from datetime import datetime, timezone

DEMO_TEST_ID = "demo-cbt-jee-advanced"
_NS = uuid.UUID("7f1c0b2e-0000-4000-8000-000000000001")


def _qid(subject: str, sec: int, n: int) -> str:
    return str(uuid.uuid5(_NS, f"{subject}-{sec}-{n}"))


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


MCQ_INSTR = (
    "This section contains THREE (03) questions.\n"
    "Each question has FOUR options (A), (B), (C) and (D). ONLY ONE of these four "
    "options is the correct answer.\n"
    "For each question, choose the option corresponding to the correct answer.\n"
    "Marking scheme:\n"
    "Full Marks: +3  If ONLY the correct option is chosen.\n"
    "Zero Marks:  0  If none of the options is chosen (i.e. the question is unanswered).\n"
    "Negative Marks: -1  In all other cases."
)
NUM_INSTR = (
    "This section contains TWO (02) questions.\n"
    "The answer to each question is a NON-NEGATIVE INTEGER.\n"
    "For each question, enter the correct integer using the on-screen keypad.\n"
    "Marking scheme:\n"
    "Full Marks: +4  If ONLY the correct integer is entered.\n"
    "Zero Marks:  0  In all other cases."
)

# subject -> { "mcq": [ (text, [A,B,C,D], correct_letter) ], "num": [ (text, answer) ] }
CONTENT = {
    "Physics": {
        "mcq": [
            ("A particle moves with constant acceleration. If it covers 10 m in the 1st second and 20 m in the 3rd second, its acceleration is:",
             ["2.5 m/s²", "5 m/s²", "7.5 m/s²", "10 m/s²"], "B"),
            ("The dimensional formula of coefficient of viscosity is:",
             ["[ML⁻¹T⁻¹]", "[MLT⁻¹]", "[ML⁻¹T⁻²]", "[M L² T⁻¹]"], "A"),
            ("A convex lens of focal length 20 cm forms a real image at 60 cm. The object distance is:",
             ["15 cm", "30 cm", "40 cm", "60 cm"], "B"),
        ],
        "num": [
            ("A body of mass 2 kg is acted upon by a force giving it an acceleration of 3 m/s². The magnitude of the net force (in newton) is:", "6"),
            ("The number of significant figures in 0.00430 is:", "3"),
        ],
    },
    "Chemistry": {
        "mcq": [
            ("Which of the following has the highest first ionisation enthalpy?",
             ["Na", "Mg", "Al", "Si"], "D"),
            ("The hybridisation of the central atom in SF₆ is:",
             ["sp³", "sp³d", "sp³d²", "sp³d³"], "C"),
            ("The number of sigma bonds in benzene (C₆H₆) is:",
             ["6", "9", "12", "3"], "C"),
        ],
        "num": [
            ("The oxidation number of chromium in K₂Cr₂O₇ is:", "6"),
            ("How many moles of electrons are needed to reduce 1 mole of MnO₄⁻ to Mn²⁺?", "5"),
        ],
    },
    "Mathematics": {
        "mcq": [
            ("If the roots of x² − 5x + 6 = 0 are α and β, then α + β equals:",
             ["5", "6", "−5", "1"], "A"),
            ("The derivative of sin(x²) with respect to x is:",
             ["cos(x²)", "2x·cos(x²)", "2x·sin(x²)", "−cos(x²)"], "B"),
            ("The value of ∫₀¹ 2x dx is:",
             ["0", "1", "2", "1/2"], "B"),
        ],
        "num": [
            ("The number of ways to arrange the letters of the word 'LEVEL' is:", "30"),
            ("If ⁿC₂ = 15, then n equals:", "6"),
        ],
    },
}

# (subject, "mcq" | "num", number) -> (class, chapter, topic, solution): every demo question is tagged and
# has a solution, so it is listed under its chapter in the bank and explained after the test.
META = {
    ("Physics", "mcq", 1): ("11", "Motion in a Straight Line", "Uniformly accelerated motion",
                            "Distance in the nth second: $s_n = u + \\frac{a}{2}(2n-1)$. So $s_1 = u + \\frac{a}{2} = 10$ and "
                            "$s_3 = u + \\frac{5a}{2} = 20$. Subtracting gives 2a = 10, so a = 5 m/s²."),
    ("Physics", "mcq", 2): ("11", "Mechanical Properties of Fluids", "Viscosity",
                            "From $F = \\eta A\\dfrac{dv}{dx}$: $\\eta = \\dfrac{[MLT^{-2}]}{[L^2][T^{-1}]} = [ML^{-1}T^{-1}]$."),
    ("Physics", "mcq", 3): ("12", "Ray Optics and Optical Instruments", "Thin lens formula",
                            "1/v − 1/u = 1/f with v = +60 cm and f = +20 cm: 1/u = 1/60 − 1/20 = −1/30, so u = −30 cm. "
                            "The object is 30 cm from the lens."),
    ("Physics", "num", 1): ("11", "Laws of Motion", "Newton's second law", "F = ma = 2 × 3 = 6 N."),
    ("Physics", "num", 2): ("11", "Units and Measurements", "Significant figures",
                            "Zeros before the first non-zero digit are not significant, but the zero after 43 is. "
                            "The significant digits are 4, 3 and 0: three figures."),
    ("Chemistry", "mcq", 1): ("11", "Classification of Elements and Periodicity in Properties", "Ionisation enthalpy",
                              "Ionisation enthalpy generally increases across a period. Values in kJ/mol: Na 496, Al 578, "
                              "Mg 738, Si 786. Silicon has the highest."),
    ("Chemistry", "mcq", 2): ("11", "Chemical Bonding and Molecular Structure", "Hybridisation",
                              "Sulphur forms six S–F bonds and has no lone pair, so it needs six hybrid orbitals: sp³d² (octahedral)."),
    ("Chemistry", "mcq", 3): ("11", "Hydrocarbons", "Aromatic hydrocarbons",
                              "Six C–C σ bonds in the ring and six C–H σ bonds make 12 σ bonds (there are also three delocalised π bonds)."),
    ("Chemistry", "num", 1): ("11", "Redox Reactions", "Oxidation number", "2(+1) + 2x + 7(−2) = 0, so 2x = 12 and x = +6."),
    ("Chemistry", "num", 2): ("11", "Redox Reactions", "Balancing redox reactions",
                              "Mn goes from +7 in MnO₄⁻ to +2 in Mn²⁺, a gain of 5 electrons: MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O."),
    ("Mathematics", "mcq", 1): ("11", "Complex Numbers and Quadratic Equations", "Roots of a quadratic",
                                "Sum of the roots = −b/a = 5. (The roots are 2 and 3.)"),
    ("Mathematics", "mcq", 2): ("12", "Continuity and Differentiability", "Chain rule",
                                "By the chain rule, d/dx sin(x²) = cos(x²) × 2x."),
    ("Mathematics", "mcq", 3): ("12", "Integrals", "Definite integrals", "∫₀¹ 2x dx = [x²]₀¹ = 1."),
    ("Mathematics", "num", 1): ("11", "Permutations and Combinations", "Permutations with repetition",
                                "LEVEL has 5 letters with L twice and E twice: 5!/(2! × 2!) = 120/4 = 30."),
    ("Mathematics", "num", 2): ("11", "Permutations and Combinations", "Combinations",
                                "n(n − 1)/2 = 15 gives n² − n − 30 = 0, so n = 6."),
}


def _meta(subject: str, kind: str, n: int) -> dict:
    cls, chapter, topic, solution = META[(subject, kind, n)]
    return {"student_class": cls, "chapter": chapter, "topic": topic, "explanation": solution, "exam": "JEE Advanced"}


async def run_cbt_demo_seed(db):
    existing = await db.tests.find_one({"id": DEMO_TEST_ID}, {"_id": 0, "id": 1})
    # Always (re)build questions idempotently via deterministic ids.
    sections = []
    question_ids = []
    total_marks = 0
    for subject, blocks in CONTENT.items():
        # ----- Section 1: MCQ single -----
        sec1_qids = []
        for i, (text, opts, correct) in enumerate(blocks["mcq"], start=1):
            qid = _qid(subject, 1, i)
            doc = {
                "id": qid, "type": "mcq_single", "subject": subject, **_meta(subject, "mcq", i),
                "difficulty": "medium", "marks": 3, "negative_marks": 1, "text": text,
                "options": opts, "correct": [correct],
                "language": "English", "status": "approved", "source": "demo-cbt",
                "section": "Section 1", "created_at": _now(),
            }
            await db.questions.update_one({"id": qid}, {"$set": doc}, upsert=True)
            sec1_qids.append(qid); question_ids.append(qid); total_marks += 3
        sections.append({
            "id": f"{subject}::{subject} Section 1",
            "name": f"{subject} Section 1",
            "question_ids": sec1_qids,
            "instructions": MCQ_INSTR,
        })
        # ----- Section 2: Numerical -----
        sec2_qids = []
        for i, (text, ans) in enumerate(blocks["num"], start=1):
            qid = _qid(subject, 2, i)
            doc = {
                "id": qid, "type": "integer", "subject": subject, **_meta(subject, "num", i),
                "difficulty": "medium", "marks": 4, "negative_marks": 0, "text": text,
                "options": [], "correct": [ans],
                "language": "English", "status": "approved", "source": "demo-cbt",
                "section": "Section 2", "created_at": _now(),
                "numerical_validation": {"integerOnly": True, "allowDecimal": False,
                                         "allowNegative": False, "maxDecimalPlaces": 0, "maxLength": 6},
            }
            await db.questions.update_one({"id": qid}, {"$set": doc}, upsert=True)
            sec2_qids.append(qid); question_ids.append(qid); total_marks += 4
        sections.append({
            "id": f"{subject}::{subject} Section 2",
            "name": f"{subject} Section 2",
            "question_ids": sec2_qids,
            "instructions": NUM_INSTR,
        })

    test_doc = {
        "id": DEMO_TEST_ID,
        "title": "JEE Advanced — Free Demo Test",       # no year in the title: it never goes out of date
        "exam_type": "full_mock",
        "exam": "JEE Advanced",
        "paper_type": "full_length",
        "is_free": True,
        "description": "A short demo mock in the official computer-based-test (CBT) interface.",
        "subjects": list(CONTENT.keys()),
        "duration_minutes": 60,
        "total_marks": total_marks,
        "negative_marking": True,
        "shuffle_questions": False,
        "shuffle_options": False,
        "show_solutions_after": True,
        "assigned_to": [],
        "sections": sections,
        "question_ids": question_ids,
        "published": True,
        "is_demo": True,
        "instructions_en": (
            "Total duration of the paper is 60 minutes. The on-screen countdown timer in the "
            "top-right corner shows the remaining time; when it reaches zero the exam ends "
            "automatically. Only answers you have SAVED will be recorded and submitted."
        ),
        "created_by_role": "system",
        "created_at": _now(),
    }
    await db.tests.update_one({"id": DEMO_TEST_ID}, {"$set": test_doc}, upsert=True)
    return {"test_id": DEMO_TEST_ID, "questions": len(question_ids),
            "sections": len(sections), "created": not bool(existing)}
