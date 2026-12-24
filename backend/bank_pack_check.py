#!/usr/bin/env python3
"""FNJEE question pack checker (version 2.0).

    python3 validate_questions.py PACK_FOLDER                  check every .jsonl file, print a report
    python3 validate_questions.py PACK_FOLDER --prune          move broken lines, exact duplicates and
                                                               number-swapped copies (beyond 3) to PACK_FOLDER/_rejected/
    python3 validate_questions.py PACK_FOLDER --zip            check, then make PACK_FOLDER.zip (only if no errors)
    python3 validate_questions.py PACK_FOLDER --zip --split    one zip per exam: PACK_FOLDER-neet.zip, ...-jee-main.zip, ...
    python3 validate_questions.py some_file.jsonl              quick check of one file (figures are looked up next to it)

Options: --size N (total size used for the target table, default 5000), --quiet (shorter report).

Folders whose name starts with "_" (like _rejected) are ignored. Figures are SVG files under PACK_FOLDER/figures/.
FNJEE runs this same check again when the pack is imported, so a pack with errors is rejected there.
"""
import ast
import collections
import datetime
import hashlib
import json
import math
import operator
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

VERSION = "2.0"
MAX_VARIANTS = 3          # the same question with only numbers changed, per exam

EXAMS = {"NEET": "neet", "JEE Main": "jee-main", "JEE Advanced": "jee-advanced", "Foundation": "foundation",
         "Board": "board", "Olympiad": "olympiad", "CUET": "cuet"}
ALL4 = {"Physics", "Chemistry", "Biology", "Mathematics"}
TYPES = {"NEET": {"mcq_single"}, "JEE Main": {"mcq_single", "integer"},
         "JEE Advanced": {"mcq_single", "mcq_multi", "numerical", "integer"},
         "Foundation": {"mcq_single"}, "Board": {"subjective"}, "Olympiad": {"mcq_single"}, "CUET": {"mcq_single"}}
SUBJECTS = {"NEET": {"Physics", "Chemistry", "Biology"}, "JEE Main": {"Physics", "Chemistry", "Mathematics"},
            "JEE Advanced": {"Physics", "Chemistry", "Mathematics"}, "Foundation": ALL4, "Board": ALL4,
            "Olympiad": ALL4, "CUET": ALL4}
CLASSES = {"NEET": {"11", "12"}, "JEE Main": {"11", "12"}, "JEE Advanced": {"11", "12"}, "Foundation": {"9", "10"},
           "Board": {"10", "12"}, "Olympiad": {"9", "10", "11", "12"}, "CUET": {"12"}}
STYLES = {"direct", "statements", "assertion_reason", "match"}
DIFFICULTY = {"easy", "medium", "hard"}
FIELDS = {"exam", "subject", "class", "chapter", "topic", "difficulty", "type", "style", "question", "options",
          "answer", "solution", "marks", "check", "figure", "figure_alt", "solution_figure", "solution_figure_alt",
          "family"}                # family: the kind of problem, for packs made by qgen (limits look-alikes in a paper)

# Exact chapter names the FNJEE app accepts. key: "<group>|<subject>|<class>"; group = the exam, or JEE for both JEE exams.
CHAPTERS = {
    'NEET|Physics|11': [
        'Units and Measurements',
        'Motion in a Straight Line',
        'Motion in a Plane',
        'Laws of Motion',
        'Work, Energy and Power',
        'System of Particles and Rotational Motion',
        'Gravitation',
        'Mechanical Properties of Solids',
        'Mechanical Properties of Fluids',
        'Thermal Properties of Matter',
        'Thermodynamics',
        'Kinetic Theory',
        'Oscillations',
        'Waves',
    ],
    'NEET|Physics|12': [
        'Electric Charges and Fields',
        'Electrostatic Potential and Capacitance',
        'Current Electricity',
        'Moving Charges and Magnetism',
        'Magnetism and Matter',
        'Electromagnetic Induction',
        'Alternating Current',
        'Electromagnetic Waves',
        'Ray Optics and Optical Instruments',
        'Wave Optics',
        'Dual Nature of Radiation and Matter',
        'Atoms',
        'Nuclei',
        'Semiconductor Electronics',
    ],
    'NEET|Chemistry|11': [
        'Some Basic Concepts of Chemistry',
        'Structure of Atom',
        'Classification of Elements and Periodicity in Properties',
        'Chemical Bonding and Molecular Structure',
        'Thermodynamics',
        'Equilibrium',
        'Redox Reactions',
        'The p-Block Elements',
        'Organic Chemistry - Some Basic Principles and Techniques',
        'Hydrocarbons',
    ],
    'NEET|Chemistry|12': [
        'Solutions',
        'Electrochemistry',
        'Chemical Kinetics',
        'The p-Block Elements',
        'The d- and f-Block Elements',
        'Coordination Compounds',
        'Haloalkanes and Haloarenes',
        'Alcohols, Phenols and Ethers',
        'Aldehydes, Ketones and Carboxylic Acids',
        'Amines',
        'Biomolecules',
    ],
    'NEET|Biology|11': [
        'The Living World',
        'Biological Classification',
        'Plant Kingdom',
        'Animal Kingdom',
        'Morphology of Flowering Plants',
        'Anatomy of Flowering Plants',
        'Structural Organisation in Animals',
        'Cell: The Unit of Life',
        'Biomolecules',
        'Cell Cycle and Cell Division',
        'Photosynthesis in Higher Plants',
        'Respiration in Plants',
        'Plant Growth and Development',
        'Breathing and Exchange of Gases',
        'Body Fluids and Circulation',
        'Excretory Products and their Elimination',
        'Locomotion and Movement',
        'Neural Control and Coordination',
        'Chemical Coordination and Integration',
    ],
    'NEET|Biology|12': [
        'Sexual Reproduction in Flowering Plants',
        'Human Reproduction',
        'Reproductive Health',
        'Principles of Inheritance and Variation',
        'Molecular Basis of Inheritance',
        'Evolution',
        'Human Health and Disease',
        'Microbes in Human Welfare',
        'Biotechnology: Principles and Processes',
        'Biotechnology and its Applications',
        'Organisms and Populations',
        'Ecosystem',
        'Biodiversity and Conservation',
    ],
    'JEE|Physics|11': [
        'Units and Measurements',
        'Motion in a Straight Line',
        'Motion in a Plane',
        'Laws of Motion',
        'Work, Energy and Power',
        'System of Particles and Rotational Motion',
        'Gravitation',
        'Mechanical Properties of Solids',
        'Mechanical Properties of Fluids',
        'Thermal Properties of Matter',
        'Thermodynamics',
        'Kinetic Theory',
        'Oscillations',
        'Waves',
    ],
    'JEE|Physics|12': [
        'Electric Charges and Fields',
        'Electrostatic Potential and Capacitance',
        'Current Electricity',
        'Moving Charges and Magnetism',
        'Magnetism and Matter',
        'Electromagnetic Induction',
        'Alternating Current',
        'Electromagnetic Waves',
        'Ray Optics and Optical Instruments',
        'Wave Optics',
        'Dual Nature of Radiation and Matter',
        'Atoms',
        'Nuclei',
        'Semiconductor Electronics',
    ],
    'JEE|Chemistry|11': [
        'Some Basic Concepts of Chemistry',
        'Structure of Atom',
        'Classification of Elements and Periodicity in Properties',
        'Chemical Bonding and Molecular Structure',
        'Thermodynamics',
        'Equilibrium',
        'Redox Reactions',
        'The p-Block Elements',
        'Organic Chemistry - Some Basic Principles and Techniques',
        'Hydrocarbons',
    ],
    'JEE|Chemistry|12': [
        'Solutions',
        'Electrochemistry',
        'Chemical Kinetics',
        'The p-Block Elements',
        'The d- and f-Block Elements',
        'Coordination Compounds',
        'Haloalkanes and Haloarenes',
        'Alcohols, Phenols and Ethers',
        'Aldehydes, Ketones and Carboxylic Acids',
        'Amines',
        'Biomolecules',
    ],
    'JEE|Mathematics|11': [
        'Sets',
        'Relations and Functions',
        'Trigonometric Functions',
        'Complex Numbers and Quadratic Equations',
        'Permutations and Combinations',
        'Binomial Theorem',
        'Sequences and Series',
        'Straight Lines',
        'Conic Sections',
        'Introduction to Three Dimensional Geometry',
        'Limits and Derivatives',
        'Statistics',
        'Probability',
    ],
    'JEE|Mathematics|12': [
        'Relations and Functions',
        'Inverse Trigonometric Functions',
        'Matrices',
        'Determinants',
        'Continuity and Differentiability',
        'Application of Derivatives',
        'Integrals',
        'Application of Integrals',
        'Differential Equations',
        'Vector Algebra',
        'Three Dimensional Geometry',
        'Probability',
    ],
    'Foundation|Physics|9': [
        'Motion',
        'Force and Laws of Motion',
        'Gravitation',
        'Work and Energy',
        'Sound',
    ],
    'Foundation|Physics|10': [
        'Light - Reflection and Refraction',
        'The Human Eye and the Colourful World',
        'Electricity',
        'Magnetic Effects of Electric Current',
    ],
    'Board|Physics|10': [
        'Light - Reflection and Refraction',
        'The Human Eye and the Colourful World',
        'Electricity',
        'Magnetic Effects of Electric Current',
    ],
    'Board|Physics|12': [
        'Electric Charges and Fields',
        'Electrostatic Potential and Capacitance',
        'Current Electricity',
        'Moving Charges and Magnetism',
        'Magnetism and Matter',
        'Electromagnetic Induction',
        'Alternating Current',
        'Electromagnetic Waves',
        'Ray Optics and Optical Instruments',
        'Wave Optics',
        'Dual Nature of Radiation and Matter',
        'Atoms',
        'Nuclei',
        'Semiconductor Electronics',
    ],
    'Foundation|Chemistry|9': [
        'Matter in Our Surroundings',
        'Is Matter Around Us Pure',
        'Atoms and Molecules',
        'Structure of the Atom',
    ],
    'Foundation|Chemistry|10': [
        'Chemical Reactions and Equations',
        'Acids, Bases and Salts',
        'Metals and Non-metals',
        'Carbon and its Compounds',
    ],
    'Board|Chemistry|10': [
        'Chemical Reactions and Equations',
        'Acids, Bases and Salts',
        'Metals and Non-metals',
        'Carbon and its Compounds',
    ],
    'Board|Chemistry|12': [
        'Solutions',
        'Electrochemistry',
        'Chemical Kinetics',
        'The d- and f-Block Elements',
        'Coordination Compounds',
        'Haloalkanes and Haloarenes',
        'Alcohols, Phenols and Ethers',
        'Aldehydes, Ketones and Carboxylic Acids',
        'Amines',
        'Biomolecules',
    ],
    'Foundation|Biology|9': [
        'The Fundamental Unit of Life',
        'Tissues',
        'Improvement in Food Resources',
    ],
    'Foundation|Biology|10': [
        'Life Processes',
        'Control and Coordination',
        'How do Organisms Reproduce?',
        'Heredity',
        'Our Environment',
    ],
    'Board|Biology|10': [
        'Life Processes',
        'Control and Coordination',
        'How do Organisms Reproduce?',
        'Heredity',
        'Our Environment',
    ],
    'Board|Biology|12': [
        'Sexual Reproduction in Flowering Plants',
        'Human Reproduction',
        'Reproductive Health',
        'Principles of Inheritance and Variation',
        'Molecular Basis of Inheritance',
        'Evolution',
        'Human Health and Disease',
        'Microbes in Human Welfare',
        'Biotechnology: Principles and Processes',
        'Biotechnology and its Applications',
        'Organisms and Populations',
        'Ecosystem',
        'Biodiversity and Conservation',
    ],
    'Foundation|Mathematics|9': [
        'Number Systems',
        'Polynomials',
        'Coordinate Geometry',
        'Linear Equations in Two Variables',
        "Introduction to Euclid's Geometry",
        'Lines and Angles',
        'Triangles',
        'Quadrilaterals',
        'Circles',
        "Heron's Formula",
        'Surface Areas and Volumes',
        'Statistics',
    ],
    'Foundation|Mathematics|10': [
        'Real Numbers',
        'Polynomials',
        'Pair of Linear Equations in Two Variables',
        'Quadratic Equations',
        'Arithmetic Progressions',
        'Triangles',
        'Coordinate Geometry',
        'Introduction to Trigonometry',
        'Some Applications of Trigonometry',
        'Circles',
        'Areas Related to Circles',
        'Surface Areas and Volumes',
        'Statistics',
        'Probability',
    ],
    'Board|Mathematics|10': [
        'Real Numbers',
        'Polynomials',
        'Pair of Linear Equations in Two Variables',
        'Quadratic Equations',
        'Arithmetic Progressions',
        'Triangles',
        'Coordinate Geometry',
        'Introduction to Trigonometry',
        'Some Applications of Trigonometry',
        'Circles',
        'Areas Related to Circles',
        'Surface Areas and Volumes',
        'Statistics',
        'Probability',
    ],
    'Board|Mathematics|12': [
        'Relations and Functions',
        'Inverse Trigonometric Functions',
        'Matrices',
        'Determinants',
        'Continuity and Differentiability',
        'Application of Derivatives',
        'Integrals',
        'Application of Integrals',
        'Differential Equations',
        'Vector Algebra',
        'Three Dimensional Geometry',
        'Linear Programming',
        'Probability',
    ],
    'Olympiad|Physics|9': [
        'Motion',
        'Force and Laws of Motion',
        'Gravitation',
        'Work and Energy',
        'Sound',
    ],
    'Olympiad|Physics|10': [
        'Light - Reflection and Refraction',
        'The Human Eye and the Colourful World',
        'Electricity',
        'Magnetic Effects of Electric Current',
    ],
    'Olympiad|Physics|11': [
        'Units and Measurements',
        'Motion in a Straight Line',
        'Motion in a Plane',
        'Laws of Motion',
        'Work, Energy and Power',
        'System of Particles and Rotational Motion',
        'Gravitation',
        'Mechanical Properties of Solids',
        'Mechanical Properties of Fluids',
        'Thermal Properties of Matter',
        'Thermodynamics',
        'Kinetic Theory',
        'Oscillations',
        'Waves',
    ],
    'Olympiad|Physics|12': [
        'Electric Charges and Fields',
        'Electrostatic Potential and Capacitance',
        'Current Electricity',
        'Moving Charges and Magnetism',
        'Magnetism and Matter',
        'Electromagnetic Induction',
        'Alternating Current',
        'Electromagnetic Waves',
        'Ray Optics and Optical Instruments',
        'Wave Optics',
        'Dual Nature of Radiation and Matter',
        'Atoms',
        'Nuclei',
        'Semiconductor Electronics',
    ],
    'CUET|Physics|12': [
        'Electric Charges and Fields',
        'Electrostatic Potential and Capacitance',
        'Current Electricity',
        'Moving Charges and Magnetism',
        'Magnetism and Matter',
        'Electromagnetic Induction',
        'Alternating Current',
        'Electromagnetic Waves',
        'Ray Optics and Optical Instruments',
        'Wave Optics',
        'Dual Nature of Radiation and Matter',
        'Atoms',
        'Nuclei',
        'Semiconductor Electronics',
    ],
    'Olympiad|Chemistry|9': [
        'Matter in Our Surroundings',
        'Is Matter Around Us Pure',
        'Atoms and Molecules',
        'Structure of the Atom',
    ],
    'Olympiad|Chemistry|10': [
        'Chemical Reactions and Equations',
        'Acids, Bases and Salts',
        'Metals and Non-metals',
        'Carbon and its Compounds',
    ],
    'Olympiad|Chemistry|11': [
        'Some Basic Concepts of Chemistry',
        'Structure of Atom',
        'Classification of Elements and Periodicity in Properties',
        'Chemical Bonding and Molecular Structure',
        'Thermodynamics',
        'Equilibrium',
        'Redox Reactions',
        'The p-Block Elements',
        'Organic Chemistry - Some Basic Principles and Techniques',
        'Hydrocarbons',
    ],
    'Olympiad|Chemistry|12': [
        'Solutions',
        'Electrochemistry',
        'Chemical Kinetics',
        'The p-Block Elements',
        'The d- and f-Block Elements',
        'Coordination Compounds',
        'Haloalkanes and Haloarenes',
        'Alcohols, Phenols and Ethers',
        'Aldehydes, Ketones and Carboxylic Acids',
        'Amines',
        'Biomolecules',
    ],
    'CUET|Chemistry|12': [
        'Solutions',
        'Electrochemistry',
        'Chemical Kinetics',
        'The d- and f-Block Elements',
        'Coordination Compounds',
        'Haloalkanes and Haloarenes',
        'Alcohols, Phenols and Ethers',
        'Aldehydes, Ketones and Carboxylic Acids',
        'Amines',
        'Biomolecules',
    ],
    'Olympiad|Biology|9': [
        'The Fundamental Unit of Life',
        'Tissues',
        'Improvement in Food Resources',
    ],
    'Olympiad|Biology|10': [
        'Life Processes',
        'Control and Coordination',
        'How do Organisms Reproduce?',
        'Heredity',
        'Our Environment',
    ],
    'Olympiad|Biology|11': [
        'The Living World',
        'Biological Classification',
        'Plant Kingdom',
        'Animal Kingdom',
        'Morphology of Flowering Plants',
        'Anatomy of Flowering Plants',
        'Structural Organisation in Animals',
        'Cell: The Unit of Life',
        'Biomolecules',
        'Cell Cycle and Cell Division',
        'Photosynthesis in Higher Plants',
        'Respiration in Plants',
        'Plant Growth and Development',
        'Breathing and Exchange of Gases',
        'Body Fluids and Circulation',
        'Excretory Products and their Elimination',
        'Locomotion and Movement',
        'Neural Control and Coordination',
        'Chemical Coordination and Integration',
    ],
    'Olympiad|Biology|12': [
        'Sexual Reproduction in Flowering Plants',
        'Human Reproduction',
        'Reproductive Health',
        'Principles of Inheritance and Variation',
        'Molecular Basis of Inheritance',
        'Evolution',
        'Human Health and Disease',
        'Microbes in Human Welfare',
        'Biotechnology: Principles and Processes',
        'Biotechnology and its Applications',
        'Organisms and Populations',
        'Ecosystem',
        'Biodiversity and Conservation',
    ],
    'CUET|Biology|12': [
        'Sexual Reproduction in Flowering Plants',
        'Human Reproduction',
        'Reproductive Health',
        'Principles of Inheritance and Variation',
        'Molecular Basis of Inheritance',
        'Evolution',
        'Human Health and Disease',
        'Microbes in Human Welfare',
        'Biotechnology: Principles and Processes',
        'Biotechnology and its Applications',
        'Organisms and Populations',
        'Ecosystem',
        'Biodiversity and Conservation',
    ],
    'Olympiad|Mathematics|9': [
        'Number Systems',
        'Polynomials',
        'Coordinate Geometry',
        'Linear Equations in Two Variables',
        "Introduction to Euclid's Geometry",
        'Lines and Angles',
        'Triangles',
        'Quadrilaterals',
        'Circles',
        "Heron's Formula",
        'Surface Areas and Volumes',
        'Statistics',
    ],
    'Olympiad|Mathematics|10': [
        'Real Numbers',
        'Polynomials',
        'Pair of Linear Equations in Two Variables',
        'Quadratic Equations',
        'Arithmetic Progressions',
        'Triangles',
        'Coordinate Geometry',
        'Introduction to Trigonometry',
        'Some Applications of Trigonometry',
        'Circles',
        'Areas Related to Circles',
        'Surface Areas and Volumes',
        'Statistics',
        'Probability',
    ],
    'Olympiad|Mathematics|11': [
        'Sets',
        'Relations and Functions',
        'Trigonometric Functions',
        'Complex Numbers and Quadratic Equations',
        'Permutations and Combinations',
        'Binomial Theorem',
        'Sequences and Series',
        'Straight Lines',
        'Conic Sections',
        'Introduction to Three Dimensional Geometry',
        'Limits and Derivatives',
        'Statistics',
        'Probability',
    ],
    'Olympiad|Mathematics|12': [
        'Relations and Functions',
        'Inverse Trigonometric Functions',
        'Matrices',
        'Determinants',
        'Continuity and Differentiability',
        'Application of Derivatives',
        'Integrals',
        'Application of Integrals',
        'Differential Equations',
        'Vector Algebra',
        'Three Dimensional Geometry',
        'Probability',
    ],
    'CUET|Mathematics|12': [
        'Relations and Functions',
        'Inverse Trigonometric Functions',
        'Matrices',
        'Determinants',
        'Continuity and Differentiability',
        'Application of Derivatives',
        'Integrals',
        'Application of Integrals',
        'Differential Equations',
        'Vector Algebra',
        'Three Dimensional Geometry',
        'Linear Programming',
        'Probability',
    ],
}

STANDARD_OPTIONS = {
    "assertion_reason": [
        "Both A and R are true and R is the correct explanation of A.",
        "Both A and R are true but R is NOT the correct explanation of A.",
        "A is true but R is false.",
        "A is false but R is true.",
    ],
    "statements": [
        "Both Statement I and Statement II are correct.",
        "Both Statement I and Statement II are incorrect.",
        "Statement I is correct but Statement II is incorrect.",
        "Statement I is incorrect but Statement II is correct.",
    ],
}

# Targets for a 5,000-question pack: (exam, subject, type) -> count. Scaled by --size.
TARGETS = {
    ("NEET", "Physics", "mcq_single"): 400, ("NEET", "Chemistry", "mcq_single"): 400,
    ("NEET", "Biology", "mcq_single"): 800,
    ("JEE Main", "Physics", "mcq_single"): 320, ("JEE Main", "Physics", "integer"): 80,
    ("JEE Main", "Chemistry", "mcq_single"): 320, ("JEE Main", "Chemistry", "integer"): 80,
    ("JEE Main", "Mathematics", "mcq_single"): 320, ("JEE Main", "Mathematics", "integer"): 80,
    ("JEE Advanced", "Physics", "mcq_single"): 54, ("JEE Advanced", "Physics", "mcq_multi"): 40,
    ("JEE Advanced", "Physics", "numerical"): 40,
    ("JEE Advanced", "Chemistry", "mcq_single"): 53, ("JEE Advanced", "Chemistry", "mcq_multi"): 40,
    ("JEE Advanced", "Chemistry", "numerical"): 40,
    ("JEE Advanced", "Mathematics", "mcq_single"): 53, ("JEE Advanced", "Mathematics", "mcq_multi"): 40,
    ("JEE Advanced", "Mathematics", "numerical"): 40,
    ("Foundation", "Mathematics", "mcq_single"): 200, ("Foundation", "Physics", "mcq_single"): 140,
    ("Foundation", "Chemistry", "mcq_single"): 140, ("Foundation", "Biology", "mcq_single"): 120,
    ("Board", "Physics", "subjective"): 65, ("Board", "Chemistry", "subjective"): 65,
    ("Board", "Biology", "subjective"): 65, ("Board", "Mathematics", "subjective"): 105,
    ("Olympiad", "Physics", "mcq_single"): 100, ("Olympiad", "Chemistry", "mcq_single"): 100,
    ("Olympiad", "Biology", "mcq_single"): 100, ("Olympiad", "Mathematics", "mcq_single"): 100,
    ("CUET", "Physics", "mcq_single"): 125, ("CUET", "Chemistry", "mcq_single"): 125,
    ("CUET", "Biology", "mcq_single"): 125, ("CUET", "Mathematics", "mcq_single"): 125,
}
CALC_MAX = {"Physics": 0.65, "Chemistry": 0.50, "Biology": 0.25, "Mathematics": 1.01}

_SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
_LETTER_REF = re.compile(r"\b(?:options?|choices?)\s*\(?[A-D]\)?(?![A-Za-z])|\(\s*[A-D]\s*\)\s+is\s+(?:correct|wrong|right|incorrect)"
                         r"|\bboth\s+\(?[A-D]\)?\s+and\s+\(?[A-D]\)?(?![A-Za-z])", re.I)
_STAYS_LAST = re.compile(r"^\s*(none|all|both|neither|any)\s+(of\b|the\s+above|these\b)", re.I)
_LINK = re.compile(r"!\[|<img|data:image|https?://|\.(png|jpe?g|gif|webp)\b", re.I)
_PICTURE = re.compile(r"\b(see|shown in|in|from) the (adjoining |given |following )?(figure|diagram|graph|image|picture|circuit diagram)\b"
                      r"|\bas shown\b|\bshown (below|above|alongside|in the figure)\b|\bfollowing (figure|diagram|graph|image)\b"
                      r"|\bfigure (below|above)\b", re.I)
_MARKUP = re.compile(r"\*\*|`|<br|<sub|<sup|</?[a-z]+>|\\\(|\\\)|\\\[|\\\]")
_BAD_TEX = re.compile(r"\\(ce|pu|si|SI|unit|qty|includegraphics|begin\{(figure|tabular|tikzpicture)\}|chemfig|textdegree)\b")
_NUM_START = re.compile(r"^\s*\$?\s*[-−]?\s*\d")


# ----------------------------------------------------------------------------- safe arithmetic for "check"
_FUNCS = {n: getattr(math, n) for n in ("sqrt", "sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sinh", "cosh",
                                        "tanh", "log", "log10", "log2", "exp", "radians", "degrees", "factorial", "comb",
                                        "perm", "fabs", "floor", "ceil", "gcd", "hypot", "pow")}
_FUNCS.update({"abs": abs, "round": round, "min": min, "max": max})
_CONSTS = {"pi": math.pi, "e": math.e, "tau": math.tau}
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow}


def safe_eval(expr: str) -> float:
    if len(expr) > 300:
        raise ValueError("check is too long (max 300 characters)")

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return n.value
        if isinstance(n, ast.Name) and n.id in _CONSTS:
            return _CONSTS[n.id]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = ev(n.operand)
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS:
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Pow) and (abs(b) > 400 or abs(a) > 1e12):
                raise ValueError("power too large")
            return _OPS[type(n.op)](a, b)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _FUNCS and not n.keywords:
            args = [ev(a) for a in n.args]
            if n.func.id in ("factorial", "comb", "perm") and any(abs(a) > 200 for a in args):
                raise ValueError("number too large")
            return _FUNCS[n.func.id](*args)
        raise ValueError(f"not allowed in check: {ast.dump(n)[:60]}")
    v = ev(ast.parse(expr, mode="eval"))
    if not isinstance(v, (int, float)) or isinstance(v, bool) or math.isnan(v) or math.isinf(v):
        raise ValueError("check did not give a number")
    return float(v)


def first_number(text: str):
    """The first number written in a text: '2.5 m/s²', '−3.4 eV', '1 × 10⁻⁵ T', '$2\\times10^{-4}$ m', '1/8', '$\\frac{7}{5}$'."""
    s = str(text).replace("−", "-").replace("–", "-").replace(",", "").replace("\\,", "")
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*(?:×|\\times|x)\s*10\s*(?:\^\s*\{?\s*(-?\d+)\s*\}?|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+))", s)
    if m:
        exp = m.group(2) if m.group(2) is not None else m.group(3).translate(_SUP)
        return float(m.group(1)) * 10 ** int(exp)
    m = re.search(r"(-?)\s*\\[dt]?frac\s*\{(-?\d+(?:\.\d+)?)\}\s*\{(\d+(?:\.\d+)?)\}", s)
    if m:
        return (-1 if m.group(1) else 1) * float(m.group(2)) / float(m.group(3))
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)", s)
    if m and float(m.group(2)) != 0:
        return float(m.group(1)) / float(m.group(2))
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group(0)) if m else None


def norm_key(text: str) -> str:
    return re.sub(r"[\W_]+", "", text.lower())


def template_key(text: str) -> str:
    """The question with every number replaced, so copies that differ only in numbers look the same."""
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+", " N ", text.lower())
    s = re.sub(r"\d+(?:\.\d+)?", " N ", s)
    return re.sub(r"[\W_]+", "", s)


def words(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2}


# ----------------------------------------------------------------------------- figures (SVG)
_SVG_BAD_TAGS = {"script", "foreignobject", "iframe", "embed", "object", "image", "video", "audio", "a", "html", "body"}
_SVG_DRAW = {"path", "line", "circle", "rect", "ellipse", "polygon", "polyline", "text"}
_SVG_ANIM = {"animate", "animatetransform", "animatemotion", "set"}


def _local(name: str) -> str:
    return name.rsplit("}", 1)[-1].lower()


class Figures:
    """Checks each SVG once. Paths are relative to the pack folder and must start with figures/."""

    def __init__(self, root: Path):
        self.root, self.cache = root, {}

    def check(self, rel: str, must_animate: bool):
        if not isinstance(rel, str) or not re.fullmatch(r"figures/[A-Za-z0-9_\-/]+\.svg", rel) or ".." in rel:
            return [f"figure path {rel!r} must look like figures/neet/physics/q123.svg (letters, digits, - _ /)"], [], False
        if rel not in self.cache:
            self.cache[rel] = self._check_file(self.root / rel)
        errs, warns, animated = self.cache[rel]
        if must_animate and not animated and not errs:
            errs = errs + [f"{rel}: solution_figure must be animated (SMIL <animate…> or CSS @keyframes)"]
        return errs, warns, animated

    def _check_file(self, p: Path):
        if not p.is_file():
            return [f"{p.name}: file not found in figures/"], [], False
        return self.check_raw(p.name, p.read_bytes())

    @staticmethod
    def check_raw(name: str, raw: bytes):
        """Checks one SVG given as bytes: (errors, warnings, animated)."""
        p = Path(name)
        errs, warns = [], []
        if len(raw) > 80_000:
            errs.append(f"{p.name}: {len(raw) // 1024} KB — keep each SVG under 80 KB (aim for 5–30 KB)")
        elif len(raw) > 40_000:
            warns.append(f"{p.name}: {len(raw) // 1024} KB — try to keep SVGs under 40 KB")
        text = raw.decode("utf-8", errors="replace")
        low = text.lower()
        for bad in ("<!doctype", "<!entity", "<?xml-stylesheet", "javascript:", "@import", "@font-face", "expression("):
            if bad in low:
                errs.append(f"{p.name}: {bad} is not allowed")
        if re.search(r"url\(\s*['\"]?(?!#)", low):
            errs.append(f"{p.name}: url(...) may only point inside the SVG (url(#id))")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as e:
            return errs + [f"{p.name}: not valid SVG/XML ({e})"], warns, False
        if _local(root.tag) != "svg":
            errs.append(f"{p.name}: the root element must be <svg>")
        if "viewBox" not in root.attrib:
            errs.append(f"{p.name}: <svg> needs a viewBox (e.g. viewBox=\"0 0 480 300\")")
        draw = anim = 0
        for el in root.iter():
            tag = _local(el.tag)
            if tag in _SVG_BAD_TAGS:
                errs.append(f"{p.name}: <{tag}> is not allowed — draw with shapes, paths and text only")
            draw += tag in _SVG_DRAW
            anim += tag in _SVG_ANIM
            for k, v in el.attrib.items():
                kl = _local(k)
                if kl.startswith("on"):
                    errs.append(f"{p.name}: event attribute {kl} is not allowed")
                if kl == "href" and not str(v).startswith("#"):
                    errs.append(f"{p.name}: href may only point inside the SVG (#id)")
            if tag == "text" and "$" in "".join(el.itertext()):
                errs.append(f"{p.name}: no $...$ inside SVG text — write labels in plain Unicode (λ, θ, H₂O, 10⁻³)")
        has_css_anim = "@keyframes" in low
        if draw < 3:
            errs.append(f"{p.name}: the drawing is (almost) empty")
        if has_css_anim and "prefers-reduced-motion" not in low:
            warns.append(f"{p.name}: add @media (prefers-reduced-motion: reduce) to stop CSS animation for those who ask")
        return errs, warns, bool(anim or has_css_anim)


# ----------------------------------------------------------------------------- one record
def check_math(field: str, text: str, err):
    t = text.replace("\\$", "")
    if t.count("$") % 2:
        err(f"{field}: odd number of $ (every formula must open and close with $; never use $ for money)")
        return
    for seg in re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", t, flags=re.S):
        m = seg[0] or seg[1]
        depth = 0
        for i, ch in enumerate(m):
            if ch in "{}" and (i == 0 or m[i - 1] != "\\"):
                depth += 1 if ch == "{" else -1
                if depth < 0:
                    break
        if depth != 0:
            err(f"{field}: unbalanced {{ }} in formula ${m[:50]}$")
        if m.count("\\left") != m.count("\\right"):
            err(f"{field}: \\left and \\right do not pair up in ${m[:50]}$")
        if not m.strip():
            err(f"{field}: empty formula $ $")
    bad = _BAD_TEX.search(t)
    if bad:
        err(f"{field}: {bad.group(0)} does not render on the site; use plain text / Unicode (H₂SO₄, 10⁻³, °)")
    if re.search(r"\\[a-zA-Z]+", re.sub(r"\$\$.+?\$\$|\$.+?\$", "", t, flags=re.S)):
        err(f"{field}: LaTeX command outside $...$")


def check_record(r: dict, err, warn, figures: Figures):
    if not isinstance(r, dict):
        err("line is not a JSON object")
        return None
    unknown = set(r) - FIELDS
    if unknown:
        warn(f"unknown fields ignored: {sorted(unknown)}")
    exam, subject, cls = r.get("exam"), r.get("subject"), str(r.get("class", ""))
    qtype, style = r.get("type"), r.get("style") or "direct"
    if exam not in EXAMS:
        err(f"exam must be one of {list(EXAMS)}")
        return None
    if subject not in SUBJECTS[exam]:
        err(f"{exam} subject must be one of {sorted(SUBJECTS[exam])}")
        return None
    if cls not in CLASSES[exam]:
        err(f"{exam} class must be one of {sorted(CLASSES[exam])}")
        return None
    if not isinstance(r.get("class"), str):
        err('class must be a string: "9", "10", "11" or "12"')
    group = "JEE" if exam.startswith("JEE") else exam
    allowed = CHAPTERS.get(f"{group}|{subject}|{cls}", [])
    if r.get("chapter") not in allowed:
        close = [c for c in allowed if norm_key(c) == norm_key(str(r.get("chapter", "")))]
        err(f"chapter {r.get('chapter')!r} is not an allowed {exam} {subject} Class {cls} chapter"
            + (f" (spelling: {close[0]!r})" if close else ""))
    if qtype not in TYPES[exam]:
        err(f"{exam} type must be one of {sorted(TYPES[exam])}")
        return None
    topic = r.get("topic")
    if not isinstance(topic, str) or not topic.strip() or len(topic) > 80:
        err("topic: a short sub-topic name is required (max 80 characters)")
    if qtype != "subjective" and r.get("difficulty") not in DIFFICULTY:
        err("difficulty must be easy, medium or hard")
    q, sol, opts, ans = r.get("question"), r.get("solution"), r.get("options"), r.get("answer")
    if not isinstance(q, str) or len(q.strip()) < 15:
        err("question is missing or too short")
        return None
    if len(q) > 1500:
        err("question is longer than 1500 characters")
    if not isinstance(sol, str) or len(sol.strip()) < 20:
        err("solution is missing or too short (at least one full sentence)")
        return None
    if len(sol) > 4000:
        err("solution is longer than 4000 characters")
    if not isinstance(opts, list):
        err("options must be a list ([] when there are no options)")
        return None

    # figures
    fig, sfig = r.get("figure"), r.get("solution_figure")
    animated = False
    for key, alt_key, must_animate in (("figure", "figure_alt", False), ("solution_figure", "solution_figure_alt", True)):
        if r.get(key) in (None, ""):
            if r.get(alt_key):
                warn(f"{alt_key} given without {key}")
            continue
        fe, fw, an = figures.check(r[key], must_animate)
        animated = animated or an
        for m in fe:
            err(f"{key}: {m}")
        for m in fw:
            warn(f"{key}: {m}")
        alt = r.get(alt_key)
        if not isinstance(alt, str) or len(alt.strip()) < 20 or len(alt) > 400:
            err(f"{alt_key}: describe the {key.replace('_', ' ')} in one or two sentences (20–400 characters)")

    texts = [("question", q), ("solution", sol)] + [(f"option {i + 1}", o) for i, o in enumerate(opts)]
    for name, t in texts:
        if not isinstance(t, str):
            err(f"{name} must be text")
            return None
        if _LINK.search(t):
            err(f"{name}: image or web link in the text — use the figure field with an SVG file instead")
        if _PICTURE.search(t) and not (fig and name == "question") and not (sfig and name == "solution"):
            err(f"{name}: refers to a figure/diagram but no figure file is attached — add one, or describe it in words")
        if _MARKUP.search(t):
            err(f"{name}: markdown/HTML/\\( \\) found — use plain text and $...$ only")
        if "\ufffd" in t:
            err(f"{name}: broken character (encoding problem)")
        check_math(name, t, err)

    check = r.get("check")
    if check is not None and (not isinstance(check, str) or not check.startswith("=")):
        err('check must be a string that starts with "=", like "=0.5*2*25"')
        check = None
    want = None
    if check:
        try:
            want = safe_eval(check[1:])
        except Exception as e:  # noqa: BLE001 - report any bad expression
            err(f"check {check!r} could not be worked out: {e}")

    calc = bool(check)
    if qtype in ("mcq_single", "mcq_multi"):
        if style not in STYLES:
            err(f"style must be one of {sorted(STYLES)}")
        if qtype == "mcq_multi" and style != "direct":
            err("mcq_multi questions use style direct")
        if len(opts) != 4:
            err("exactly 4 options are needed")
            return None
        if any(not o.strip() for o in opts):
            err("an option is empty")
        if len({re.sub(r"\s+", " ", o.strip().lower()) for o in opts}) != 4:
            err("two options are the same")
        if any(len(o) > 300 for o in opts):
            err("an option is longer than 300 characters")
        if any(_STAYS_LAST.match(o) for o in opts[:3]):
            err("'none of these / all of the above' may only be the 4th option")
        if style in STANDARD_OPTIONS and [o.strip() for o in opts] != STANDARD_OPTIONS[style]:
            err(f"style {style}: use the four standard options exactly, in the standard order")
        if style == "assertion_reason" and not ("Assertion (A):" in q and "Reason (R):" in q):
            err("assertion_reason: the question must contain 'Assertion (A):' and 'Reason (R):'")
        if style == "statements" and not ("Statement I:" in q and "Statement II:" in q):
            err("statements: the question must contain 'Statement I:' and 'Statement II:'")
        if style == "match" and not ("List-I" in q and "List-II" in q):
            err("match: the question must contain List-I and List-II")
        if style == "direct" or qtype == "mcq_multi":
            for name, t in texts:
                if _LETTER_REF.search(t):
                    err(f"{name}: refers to an option by its letter — the order of options can change; refer to the content")
        calc = calc or all(_NUM_START.match(o) for o in opts)
        if not isinstance(ans, str):
            err("answer must be a string")
            return None
        if qtype == "mcq_single":
            if ans not in ("A", "B", "C", "D"):
                err('mcq_single answer must be one letter: "A", "B", "C" or "D"')
                return None
            if want is not None:
                got = first_number(opts["ABCD".index(ans)])
                if got is None or not math.isclose(want, got, rel_tol=0.011, abs_tol=1e-9):
                    err(f"check {check} = {want:g} but the correct option shows {opts['ABCD'.index(ans)]!r}")
        else:
            if not re.fullmatch(r"A?B?C?D?", ans) or not ans:
                err('mcq_multi answer must be the correct letters in order, like "AC" or "ABD"')
                return None
            if len(ans) == 4:
                warn("all four options are correct — rarely good for JEE Advanced")
            if check:
                err("mcq_multi takes no check")
    elif qtype in ("integer", "numerical"):
        calc = True
        if opts:
            err(f"{qtype} questions have no options (use [])")
        if style != "direct":
            err(f"{qtype} questions use style direct")
        if not isinstance(ans, str) or not re.fullmatch(r"-?\d+(\.\d+)?", ans or ""):
            err(f'{qtype} answer must be a number written as text, like "24" or "2.75"')
            return None
        if qtype == "integer" and "." in ans:
            err('integer answer must be a whole number like "24"')
        if qtype == "numerical" and "." in ans and len(ans.split(".")[1]) > 2:
            err("numerical answer: give at most 2 decimal places")
        if not check:
            err(f'{qtype} questions need a check, like "=10/0.5" (for a count, "=4" with the count explained)')
        elif want is not None:
            a = float(ans)
            if qtype == "integer":
                ok = (round(want) == a) if "nearest integer" in q.lower() else math.isclose(want, a, rel_tol=1e-6, abs_tol=1e-6)
            else:
                ok = math.isclose(want, a, rel_tol=0.011, abs_tol=0.0051)
            if not ok:
                err(f"check {check} = {want:g} but the answer is {ans}")
    else:  # subjective
        if opts:
            err("subjective questions have no options (use [])")
        if ans not in ("", None):
            err('subjective: put the model answer in "solution" and leave "answer" as ""')
        marks = r.get("marks")
        if marks not in (2, 3, 4, 5):
            err("subjective marks must be 2, 3, 4 or 5 (a number)")
        else:
            need = {2: 120, 3: 180, 4: 240, 5: 350}[marks]
            if len(sol) < need:
                warn(f"model answer looks short for {marks} marks ({len(sol)} characters; aim for {need}+)")
        if check:
            err("subjective takes no check")
    if qtype != "subjective" and r.get("marks") is not None:
        warn("marks is used only for subjective questions; it is ignored here")
    return {"exam": exam, "subject": subject, "class": cls, "chapter": r.get("chapter"), "type": qtype,
            "style": style, "difficulty": r.get("difficulty") or "-", "answer": ans, "question": q,
            "checked": bool(check), "calc": calc, "figure": fig or None, "solution_figure": sfig or None,
            "animated": animated}


# ----------------------------------------------------------------------------- reading the pack
def pack_files(target: Path):
    if target.is_file():
        return [target]
    return sorted(p for p in target.rglob("*.jsonl")
                  if p.is_file() and not any(part.startswith("_") for part in p.relative_to(target).parts[:-1]))


def read_lines(f: Path):
    try:
        return f.read_text(encoding="utf-8").splitlines(), None
    except UnicodeDecodeError:
        return [], "file is not UTF-8"


def prune(root: Path, files, figures: Figures):
    """Keep good lines; move broken ones, exact duplicates and number-swapped copies beyond MAX_VARIANTS
    into root/_rejected/ (same relative path, one JSON object per line with the reason)."""
    seen, variants = {}, collections.Counter()
    reasons = collections.Counter()
    for f in files:
        rel = f.relative_to(root).as_posix()
        lines, bad = read_lines(f)
        if bad:
            print(f"{rel}: {bad} — left as it is")
            continue
        keep, drop = [], []
        for n, line in enumerate(lines, 1):
            if not line.strip():
                continue
            errs = []
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                r, errs = None, ["not valid JSON"]
            info = check_record(r, errs.append, lambda m: None, figures) if r is not None else None
            reason = None
            if errs or not info:
                reason = "broken: " + "; ".join(errs[:3])
            else:
                k = norm_key(info["question"])
                tk = (info["exam"], template_key(info["question"]))
                if k in seen:
                    reason = f"duplicate of {seen[k]}"
                elif variants[tk] >= MAX_VARIANTS:
                    reason = f"same question with only numbers changed, already {MAX_VARIANTS} in {info['exam']}"
                else:
                    seen[k] = f"{rel}:{n}"
                    variants[tk] += 1
            if reason:
                reasons[reason.split(":")[0].split(" of ")[0][:40]] += 1
                drop.append(json.dumps({"reason": reason, "from": f"{rel}:{n}", "line": line}, ensure_ascii=False))
            else:
                keep.append(line)
        if drop:
            out = root / "_rejected" / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            with out.open("a", encoding="utf-8") as fh:
                fh.write("\n".join(drop) + "\n")
            if keep:
                f.write_text("\n".join(keep) + "\n", encoding="utf-8")
            else:
                f.unlink()
    total = sum(reasons.values())
    print(f"prune: moved {total} lines to {root.name}/_rejected/")
    for k, v in reasons.most_common():
        print(f"  {v:>7}  {k}")
    print()


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    target = Path(argv[0])
    make_zip, split, quiet = "--zip" in argv, "--split" in argv, "--quiet" in argv
    size = int(argv[argv.index("--size") + 1]) if "--size" in argv else 5000
    root = target if target.is_dir() else target.parent
    fig_root = root
    if not target.is_dir():          # a single file: the pack folder is the nearest parent that has figures/
        fig_root = next((a for a in target.resolve().parents if (a / "figures").is_dir()), root)
    figures = Figures(fig_root)
    files = pack_files(target)
    if not files:
        print(f"No .jsonl files found in {target}")
        return 2
    if "--prune" in argv:
        if not target.is_dir():
            print("--prune needs the pack folder")
            return 2
        prune(root, files, figures)
        files = pack_files(target)

    errors, warnings, recs = [], [], []
    seen = {}
    variants = collections.defaultdict(list)
    for f in files:
        rel = f.relative_to(root).as_posix() if target.is_dir() else f.name
        parts = rel.split("/")
        lines, bad = read_lines(f)
        if bad:
            errors.append(f"{rel}: {bad}")
            continue
        for n, line in enumerate(lines, 1):
            if not line.strip():
                continue
            where = f"{rel}:{n}"
            e_here = []
            try:
                r = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"{where}: not valid JSON ({e.msg} at column {e.colno}) — one question per line")
                continue
            info = check_record(r, e_here.append, lambda m: warnings.append(f"{where}: {m}"), figures)
            errors.extend(f"{where}: {m}" for m in e_here)
            if not info:
                continue
            if target.is_dir() and len(parts) > 1 and parts[0] != EXAMS[info["exam"]]:
                warnings.append(f"{where}: {info['exam']} question is in folder {parts[0]!r} (expected {EXAMS[info['exam']]!r})")
            key = norm_key(info["question"])
            if key in seen:
                errors.append(f"{where}: same question as {seen[key]}")
            else:
                seen[key] = where
            variants[(info["exam"], template_key(info["question"]))].append(where)
            info["where"], info["file"] = where, rel
            recs.append(info)

    for (exam, _), places in variants.items():
        if len(places) > MAX_VARIANTS:
            errors.append(f"{places[0]}: the same {exam} question with only numbers changed appears {len(places)} times "
                          f"(max {MAX_VARIANTS}); also at {', '.join(places[1:4])}{' …' if len(places) > 4 else ''} "
                          f"— run with --prune to keep {MAX_VARIANTS}")

    by_ch = collections.defaultdict(list)
    for r in recs:
        by_ch[(r["exam"], r["subject"], r["class"], r["chapter"])].append(r)
    near = 0
    for items in by_ch.values():
        # compare only questions that share their four longest words (fast even for very big chapters)
        blocks = collections.defaultdict(list)
        for r in items:
            ws = words(r["question"])
            if len(ws) >= 8:
                blocks[tuple(sorted(sorted(ws, key=lambda w: (-len(w), w))[:4]))].append((r, ws, template_key(r["question"])))
        for ws in blocks.values():
            for i in range(len(ws)):
                for j in range(i + 1, min(len(ws), i + 200)):
                    a, b = ws[i][1], ws[j][1]
                    if ws[i][2] != ws[j][2] and len(a & b) / len(a | b) >= 0.85:
                        near += 1
                        warnings.append(f"{ws[j][0]['where']}: almost the same as {ws[i][0]['where']} — change it or drop one")

    # mix of question kinds per exam + subject
    groups = collections.defaultdict(list)
    for r in recs:
        groups[(r["exam"], r["subject"])].append(r)
    mix_rows = []
    for (exam, subj), items in sorted(groups.items()):
        n = len(items)
        calc = sum(r["calc"] for r in items) / n
        types = collections.Counter(r["type"] for r in items)
        styles = collections.Counter(r["style"] for r in items if r["type"] == "mcq_single")
        diff = collections.Counter(r["difficulty"] for r in items if r["type"] != "subjective")
        figs = sum(bool(r["figure"]) for r in items)
        anims = sum(bool(r["solution_figure"]) for r in items)
        mix_rows.append(f"  {exam:<13}{subj:<12}{n:>7}  calc {calc:4.0%}  figures {figs:>5}  animations {anims:>5}  "
                        f"types {dict(types)}  styles {dict(styles)}  difficulty {dict(diff)}")
        if n < 50:
            continue
        if calc > CALC_MAX[subj] and exam != "Board":
            warnings.append(f"{exam} {subj}: {calc:.0%} are calculation questions (max {CALC_MAX[subj]:.0%}) — "
                            f"add conceptual / theory questions")
        if exam in ("NEET", "CUET") and types.get("mcq_single"):
            other = 1 - styles.get("direct", 0) / types["mcq_single"]
            need = 0.05 if subj == "Physics" else 0.15
            if other < need:
                warnings.append(f"{exam} {subj}: only {other:.0%} statement / assertion-reason / match questions "
                                f"(aim for {need:.0%} or more)")
        if exam == "JEE Main" and not 0.12 <= types.get("integer", 0) / n <= 0.30:
            warnings.append(f"JEE Main {subj}: integer questions are {types.get('integer', 0) / n:.0%} (aim for about 20%)")
        if exam == "JEE Advanced":
            for t in ("mcq_multi", "numerical"):
                if types.get(t, 0) / n < 0.2:
                    warnings.append(f"JEE Advanced {subj}: {t} is {types.get(t, 0) / n:.0%} (aim for about 30%)")
        for lvl in ("easy", "medium", "hard"):
            if exam != "JEE Advanced" or lvl != "easy":
                if diff and diff.get(lvl, 0) / sum(diff.values()) < 0.10:
                    warnings.append(f"{exam} {subj}: only {diff.get(lvl, 0)} {lvl} questions — mix the difficulty")
        if subj != "Mathematics" and n >= 200 and figs / n < 0.03:
            warnings.append(f"{exam} {subj}: figures in {figs / n:.1%} of questions (aim for about 8%)")

    spread = collections.defaultdict(collections.Counter)
    for r in recs:
        if r["type"] == "mcq_single" and r["style"] == "direct":
            spread[(r["exam"], r["subject"])][r["answer"]] += 1
    for k, c in spread.items():
        n = sum(c.values())
        if n >= 20 and max(c.values()) / n > 0.35:
            warnings.append(f"{k[0]} {k[1]}: correct answers are uneven {dict(sorted(c.items()))} — spread them over A–D")

    empty = []
    if target.is_dir():
        made_exams = {r["exam"] for r in recs}
        for key, chapters in CHAPTERS.items():
            group, subj, cls = key.split("|")
            exams = ["JEE Main", "JEE Advanced"] if group == "JEE" else [group]
            for exam in exams:
                if exam in made_exams:
                    for ch in chapters:
                        if (exam, subj, cls, ch) not in by_ch:
                            empty.append(f"  {exam:<13}{subj:<12}Class {cls:<3} {ch}")

    out = []
    p = out.append
    p(f"FNJEE question pack check v{VERSION} — {target}")
    p(f"files: {len(files)}   questions: {len(recs)}   errors: {len(errors)}   warnings: {len(warnings)}")
    p("")
    have = collections.Counter((r["exam"], r["subject"], r["type"]) for r in recs)
    scale = size / 5000
    p(f"{'exam':<13}{'subject':<12}{'type':<12}{'made':>8}{'target':>8}")
    for key in sorted(set(TARGETS) | set(have)):
        t = round(TARGETS.get(key, 0) * scale)
        p(f"{key[0]:<13}{key[1]:<12}{key[2]:<12}{have.get(key, 0):>8}{t:>8}")
    p(f"{'':<37}{len(recs):>8}{size:>8}")
    p("")
    p("mix (calc = calculation questions):")
    out.extend(mix_rows)
    p(f"numeric answers with a check: {sum(r['checked'] for r in recs)}   near-duplicates: {near}")
    for k, c in sorted(spread.items()):
        p(f"answer letters {k[0]} {k[1]}: {dict(sorted(c.items()))}")
    if empty:
        p("")
        p(f"chapters with no questions yet ({len(empty)}):")
        out.extend(empty if not quiet else empty[:30] + ([f"  … {len(empty) - 30} more"] if len(empty) > 30 else []))
    if not quiet:
        p("")
        p("questions per chapter:")
        for (exam, subj, cls, ch), items in sorted(by_ch.items()):
            p(f"  {exam:<13}{subj:<12}{cls:>3}{len(items):>7}  {ch}")
    if errors:
        p("")
        p("ERRORS (must be fixed):")
        out.extend("  " + e for e in errors)
    if warnings:
        p("")
        p("WARNINGS (read; fix where it makes sense):")
        out.extend("  " + w for w in warnings)
    report = "\n".join(out)
    shown = report.splitlines()
    print("\n".join(shown[:400]) + (f"\n... {len(shown) - 400} more lines in check_report.txt" if len(shown) > 400 else ""))
    if target.is_dir():
        (root / "check_report.txt").write_text(report + "\n", encoding="utf-8")

    if make_zip:
        if not target.is_dir():
            print("\n--zip needs the pack folder, not a single file")
            return 1
        if errors:
            print(f"\nNo zip: fix the {len(errors)} errors first (or run --prune).")
            return 1
        made = make_zips(root, files, recs, split)
        for z, n in made:
            print(f"Zip ready: {z}  ({n} questions, {z.stat().st_size // 1024} KB)")
    return 1 if errors else 0


def make_zips(root: Path, files, recs, split: bool):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    parts = {}
    for f in files:
        slug = f.relative_to(root).parts[0] if split else ""
        parts.setdefault(slug, []).append(f)
    made = []
    for slug, group in sorted(parts.items()):
        rels = {f.relative_to(root).as_posix() for f in group}
        mine = [r for r in recs if r["file"] in rels]
        figs = sorted({r[k] for r in mine for k in ("figure", "solution_figure") if r[k]})
        counts = collections.Counter((r["exam"], r["subject"], r["type"]) for r in mine)
        name = f"manifest-{slug}.json" if slug else "manifest.json"
        manifest = {
            "pack": root.name, "part": slug or "all", "validator_version": VERSION, "created": now, "total": len(mine),
            "counts": {f"{k[0]} | {k[1]} | {k[2]}": v for k, v in sorted(counts.items())},
            "figures": len(figs),
            "files": [{"path": f.relative_to(root).as_posix(),
                       "questions": sum(1 for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip()),
                       "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f in group],
        }
        (root / name).write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
        zpath = root.parent / (f"{root.name}-{slug}.zip" if slug else f"{root.name}.zip")
        extra = [root / n for n in (name, "check_report.txt", "plan.csv", "progress.md") if (root / n).exists()]
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for f in group + extra + [root / fg for fg in figs]:
                z.write(f, f"{root.name}/{f.relative_to(root).as_posix()}")
        made.append((zpath, len(mine)))
    return made


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
