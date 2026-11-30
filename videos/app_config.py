# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "מבני נתונים"
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/data-structures-quiz/"
BANK = "questions.json"
SIM_PATHS = ["tools/verify/needhelp"]          # per course: <course>/check.py (+ avl/ref_avl.py, hashing/sim.py, heaps/heap.py)

# same order, names and icons as course.config.json "needHelp". The guided levels are C01.. in every course, so a
# video id is the course letter + the level number: R03 = recurrences/C03, P09 = heaps/C09.
COURSES = [
    ("recurrences", "נוסחאות נסיגה וסדר גודל", "📐"),
    ("avl", "עצי AVL: הכנסה, מחיקה וגלגולים", "🌳"),
    ("hashing", "טבלאות גיבוב", "🗂️"),
    ("heaps", "ערימות ותור עדיפויות", "⛰️"),
]
LETTER = {"R": "recurrences", "A": "avl", "H": "hashing", "P": "heaps"}

BONUS_GOAL = {}

SRC = ROOT / "courses"
REF = re.compile(r'"?bankId"?:\s*"([^"]+)"')          # only the boss levels reference the bank; level quizzes are inline
GOAL = re.compile(r'goal:\s*"((?:[^"\\]|\\.)*)"')       # goals may contain \" and \\log


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (level quizzes and the boss levels): never solved in a video"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and re.search(r"boss:\s*true", f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (R03) or the level id (C03)"""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = GOAL.search(f.read_text(encoding="utf-8")) if f.exists() else None
    return json.loads(f'"{m.group(1)}"') if m else ""
