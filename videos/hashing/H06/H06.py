# -*- coding: utf-8 -*-
"""H06 · האם הסדרה יכולה לבנות את הטבלה? (לינארי) — video script (build: tools/video/vid.py H06).

Source: courses/hashing/C06.js (lesson + goal). Exam: an original "בסגנון מבחן" MCQ (bank={}): linear probing,
m=10, final table A[5]=25, A[6]=35, A[7]=16, A[8]=47, A[9]=7, A[0]=40; which order can have built it.
Every linear-table bank item (24B-B-Q24/Q26/Q27, 25A-A-Q1d) shares the table of the boss item 24B-B-Q25, so none
is used, and 19B-B-Q6b belongs to the quadratic table solved in H04.
Worked example (new): m=10, two clusters: 2:32, 3:42, 4:53, 5:14 and, wrapping, 8:78, 9:68, 0:19; the "before"
chains 32<42<53<14 and 78<68<19 give C(7,3)=35 valid orders (checked by brute force over all 5040 orders).
Avoided on purpose: every C06 quiz table (13,24,33,45; 20,11,31,12; 13,_,23; 19,29,39) and the boss table.
"""
from itertools import permutations
from math import comb
from vid import P, Scene, Video, show, hide
import stage as st
import w_hashing as w
from hashing import sim

h = lambda k: k % 10

# ---------------------------------------------------------------- worked example
T1 = {2: 32, 3: 42, 4: 53, 5: 14, 8: 78, 9: 68, 0: 19}
before = {}                                               # key -> keys that sit between its home and its cell


def must_before(table, m, k):
    c = next(c for c, v in table.items() if v == k)
    out, j = [], h(k)
    while j != c:
        out.append(table.get(j))
        j = (j + 1) % m
    return out


for k in T1.values():
    before[k] = must_before(T1, 10, k)
assert before == {32: [], 42: [32], 53: [42], 14: [53], 78: [], 68: [78], 19: [68]}
assert None not in sum(before.values(), [])               # no empty cell inside a range: the table is possible
OK1 = [p for p in permutations(T1.values()) if sim.could_be_insertion_order(10, h, T1, p)]
assert len(OK1) == 35 == comb(7, 3)
assert (32, 42, 53, 14, 78, 68, 19) in OK1 and (78, 32, 68, 42, 19, 53, 14) in OK1
assert (42, 32, 53, 14, 78, 68, 19) not in OK1 and (32, 42, 53, 14, 68, 78, 19) not in OK1
assert sim.linear_table_from(10, h, (32, 42, 53, 14, 68, 78, 19))[8] == 68     # 68 first takes cell 8
# a gap makes a table impossible: 14 at cell 5 with cell 4 empty
G = {2: 32, 3: 42, 5: 14}
assert not any(sim.could_be_insertion_order(10, h, G, p) for p in permutations(G.values()))

# ---------------------------------------------------------------- exam-style MCQ, original
E = {5: 25, 6: 35, 7: 16, 8: 47, 9: 7, 0: 40}
OPTS = [("a", (40, 25, 35, 16, 7, 47)), ("b", (25, 35, 40, 16, 47, 7)), ("c", (35, 25, 16, 47, 7, 40)),
        ("d", (25, 16, 35, 47, 7, 40))]
assert [oid for oid, o in OPTS if sim.could_be_insertion_order(10, h, E, o)] == ["b"]
assert {k: must_before(E, 10, k) for k in E.values()} == {25: [], 35: [25], 16: [35], 47: [16], 7: [16, 47], 40: []}
assert sim.linear_table_from(10, h, OPTS[0][1])[8] == 7            # a: 7 before 47 takes cell 8
assert sim.linear_table_from(10, h, OPTS[2][1])[5] == 35           # c: 35 first sits at home
assert sim.linear_table_from(10, h, OPTS[3][1])[6] == 16           # d: 16 before 35 takes cell 6

# ---------------------------------------------------------------- stage parts
TB1 = w.table("t1", 10, init=T1, tags={(2, "h"): "בית", (8, "h"): "בית", (9, "w"): "בית"}, cw=84)
TBE = w.table("te", 10, init=E, cw=84)
OPT_HTML = [(oid, "$" + ",\\ ".join(map(str, o)) + "$") for oid, o in OPTS]
NOTES = {"a": "$7$ לפני $47$", "b": "✓", "c": "$35$ לפני $25$", "d": "$16$ לפני $35$"}
MC = st.options("q", OPT_HTML, notes=NOTES)


def rng(pfx, cells):
    return show(*[f"{pfx}-hl-{c}" for c in cells])


def unrng(pfx, cells):
    return hide(*[f"{pfx}-hl-{c}" for c in cells])


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נקבל טבלה גמורה בגיבוב לינארי, ונשאל: באיזה סדר הכניסו את המפתחות?"),
    P("נלמד לקרוא מהטבלה אילוצי לפני, ולפסול או לאשר סדרות הכנסה בלי להריץ אותן.", hold=0.4),
], stage='<div class="kicker">H06 · טבלאות גיבוב</div><h1>האם הסדרה יכולה לבנות את הטבלה?</h1>'
         '<p>לקרוא טבלה בגיבוב לינארי, לגזור ממנה אילו מפתחות חייבים להיכנס לפני אילו, ולפסול או לאשר סדרות.</p>',
   layout="title")

idea = Scene("idea", "אילוץ לפני", [
    P("לפנינו טבלה בגודל עשר, בגיבוב לינארי עם $h(k)=k \\bmod 10$. רק הכנסות, בלי מחיקות.", do=show("t1")),
    P("לכל מפתח שואלים: האם הוא יושב בתא הבית שלו? $32$ יושב בתא שתיים, הבית שלו. אין עליו אילוץ.",
      do=show("t1-hl-2", "t1-ok-2")),
    P("$42$ גם שייך לתא שתיים, אבל יושב בשלוש. כלומר כשהוא הוכנס, תא שתיים כבר היה תפוס.",
      do=hide("t1-ok-2") + show("t1-hl-3", "t1-t-2-h")),
    P("ומי תפס אותו? מי שיושב שם בסוף: $32$. לכן $32$ נכנס לפני $42$.", do=show("c-1")),
    P("זה הכלל: אם מפתח יושב מחוץ לבית שלו, כל המפתחות בתאים שמהבית ועד לפני המקום שלו נכנסו **לפניו**.",
      do=hide("t1-hl-2", "t1-hl-3", "t1-t-2-h") + show("c-r")),
    P("$53$, בית שלוש, יושב בארבע: $42$ לפניו. ו-$14$, בית ארבע, יושב בחמש: $53$ לפניו.",
      do=rng("t1", [3, 4, 5]) + show("c-2")),
    P("עכשיו האשכול השני. $78$ בבית שלו, שמונה. $68$, גם בית שמונה, יושב בתשע: $78$ לפניו.",
      do=unrng("t1", [3, 4, 5]) + rng("t1", [8, 9]) + show("t1-t-8-h")),
    P("ו-$19$, בית תשע, יושב בתא אפס. הטווח שלו עוטף את סוף הטבלה: תא תשע, שבו $68$. אז $68$ לפני $19$.",
      do=hide("t1-t-8-h") + show("t1-t-9-w", "t1-hl-0", "c-3")),
    P("ומה עם $32$ ו-$78$? הם בשני אשכולות נפרדים, ואין ביניהם שום אילוץ.", do=hide("t1-t-9-w")
      + unrng("t1", [8, 9, 0]), hold=0.4),
], stage=f'<div class="hs-stack">{TB1}</div>',
   panel=st.card("c-1", "ex", "$42$: בית $2$, יושב ב-$3$ ⟸ $32$ לפני $42$")
         + st.card("c-r", "rule", "🔑 המפתחות בתאים מהבית עד המקום נכנסו לפני")
         + st.card("c-2", "ex", "$32 \\to 42 \\to 53 \\to 14$")
         + st.card("c-3", "ex", "$78 \\to 68 \\to 19$ (עטיפה)"))

count = Scene("count", "בודקים סדרות", [
    P("עכשיו קל לבדוק סדרות. סדרה חוקית אם ורק אם היא מכבדת את כל האילוצים.", do=show("n-r")),
    P("למשל $78, 32, 68, 42, 19, 53, 14$: בכל שרשרת הסדר נשמר. חוקית.", do=show("n-1"),
      say="למשל 78, 32, 68, 42, 19, 53, 14: בכל שרשרת הסדר נשמר. חוקית."),
    P("אבל אם $68$ בא לפני $78$, הוא יתפוס את תא שמונה, ו-$78$ יידחף לתשע. זו כבר טבלה אחרת.", do=show("n-2")),
    P("כמה סדרות חוקיות יש? שתי שרשראות, של ארבעה ושל שלושה, שמשתלבות זו בזו בכל דרך.", do=show("n-3")),
    P("בוחרים אילו שלושה מתוך שבעת המקומות שייכים לשרשרת הקצרה: שלושים וחמש סדרות מתוך חמשת אלפים ארבעים.",
      do=show("n-4")),
    P("ועוד דבר: אם בתוך טווח כזה יש תא **ריק** בטבלה הסופית, אין שום סדרה. תא שנתפס לא מתרוקן.",
      do=show("n-t")),
    P("למשל, אילו תא ארבע היה ריק ו-$14$ עדיין בתא חמש: כש-$14$ הוכנס, תא ארבע היה פנוי, והוא היה נכנס אליו.",
      do=show("u1-hl-4", "u1-hl-5")),
    P("ולכן טבלה כזו לא יכולה להיווצר מהכנסות בלבד, באף סדר.", do=hide("u1-hl-4", "u1-hl-5"), hold=0.4),
], stage=f'<div class="hs-stack">{TB1.replace("t1", "u1")}</div>',
   panel=st.card("n-r", "rule", "🔑 חוקית ⟺ מכבדת את כל האילוצים")
         + st.card("n-1", "ex", "$78,32,68,42,19,53,14$ ✓")
         + st.card("n-2", "trap", "⚠️ $68$ לפני $78$: $68$ בתא $8$ ✗")
         + st.card("n-3", "plain", "שרשראות של $4$ ושל $3$ משתלבות")
         + st.card("n-4", "ex", "$\\binom{7}{3}=35$ סדרות חוקיות")
         + st.card("n-t", "trap", "⚠️ תא ריק בתוך טווח: אין שום סדרה"))

STEM = ('<div class="qstem hs-q"><span class="qid">בסגנון מבחן</span>גיבוב לינארי עם $h(k)=k \\bmod 10$. '
        'איזו סדרה יכולה להיות סדרת ההכנסה של הטבלה?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הטבלה הזו, וארבע סדרות. רק אחת מהן יכולה לבנות אותה.", do=show("te", "q-opts")),
    P("קודם האילוצים. $25$ בבית שלו. $35$, בית חמש, יושב בשש: $25$ לפניו.", do=show("w-1")),
    P("$16$, בית שש, יושב בשבע: $35$ לפניו. $47$, בית שבע, יושב בשמונה: $16$ לפניו.", do=show("w-2")),
    P("ו-$7$, בית שבע, יושב בתשע: גם $16$ וגם $47$ לפניו. ו-$40$ בבית שלו, חופשי לגמרי.", do=show("w-3")),
    P("סדרה ראשונה: $7$ בא לפני $47$. אז $7$ יתפוס את תא שמונה. נפסלת.", do=show("q-x-a", "q-n-a")),
    P("סדרה שלישית: $35$ לפני $25$. אז $35$ יישב בבית שלו, תא חמש. נפסלת.", do=show("q-x-c", "q-n-c")),
    P("רביעית: $16$ לפני $35$. אז $16$ יישב בשש. נפסלת.", do=show("q-x-d", "q-n-d")),
    P("והשנייה מכבדת הכול: $25$, $35$, $16$, $47$, $7$ בסדר הנכון, ו-$40$ באמצע לא מפריע.",
      do=show("q-ok-b", "q-n-b")),
    P("המלכודת: לחשוב ש-$40$ חייב לבוא בסוף או בהתחלה. מפתח שיושב בבית שלו, מחוץ לכל טווח, יכול לבוא בכל מקום.",
      do=show("w-t"), hold=0.5),
], stage=f'<div class="hs-stack">{TBE}{MC}</div>',
   panel=STEM
         + st.card("w-1", "ex", "$25 \\to 35$")
         + st.card("w-2", "ex", "$35 \\to 16 \\to 47$")
         + st.card("w-3", "ex", "$16, 47 \\to 7$; $40$ חופשי")
         + st.card("w-t", "trap", "⚠️ מפתח בבית שלו: בכל מקום בסדרה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מפתח שיושב מחוץ לבית שלו נכנס אחרי כל המפתחות שבתאים מהבית ועד המקום שלו.", do=show("r-1")),
    P("הטווח עוטף את סוף הטבלה, ותא ריק בתוך טווח פוסל את הטבלה כולה.", do=show("r-2")),
    P("סדרה חוקית אם ורק אם היא מכבדת את כל האילוצים. ברמה הבאה: גיבוב קוקייה. נתראה שם.", do=show("r-3"),
      hold=0.6),
], stage=f'<div class="hs-stack">{TB1.replace("t1", "r1")}</div>',
   panel=st.card("r-1", "rule", "🔑 בתאים מהבית עד המקום: נכנסו לפני")
         + st.card("r-2", "trap", "⚠️ עטיפה; תא ריק בטווח = אין סדרה")
         + st.card("r-3", "rule", "🔑 חוקית ⟺ מכבדת את כל האילוצים"))

VIDEO = Video("H06", "hashing", "האם הסדרה יכולה לבנות את הטבלה?", [title, idea, count, exam, recap], bank={})
