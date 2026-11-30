# -*- coding: utf-8 -*-
"""P01 · ערימה במערך — video script (build: tools/video/vid.py P01).

Source: courses/heaps/C01.js (lesson + goal). Exam anchor: 23S-A-Q3a (Dana's coffee: a 1..n min-heap whose
root-to-leaf path was smudged; fill it in), an open question no guided quiz uses. 23S-A-Q3b/Q3c (same story, other
parts) are not touched.
Worked examples are new: n=11, the family of index 4 and of index 3, last internal node, leaves, height; the arrays
[1,4,2,7,5,3,8,9,10,6,11] (a heap) and [1,4,2,7,6,3,8,9,10,5,11] (violation at index 9).
Avoided on purpose: every C01 quiz case (n=20 left child of 5, parent of 9, the four arrays of Q3, the lesson/Q4 array
[2,5,4,9,6,3,8,10,7], n=13 last internal node, n=20 height and leaves).
Every index, verdict and the exam answer are computed below with the course checker (heaps/heap.py).
"""
import itertools
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
A = [1, 4, 2, 7, 5, 3, 8, 9, 10, 6, 11]
B = [1, 4, 2, 7, 6, 3, 8, 9, 10, 5, 11]
n = len(A)
assert n == 11 and H.is_heap(A) and not H.is_heap(B)
assert H.Heap.left(4) == 9 and H.Heap.right(4) == 10 and H.Heap.parent(4) == 1
assert H.Heap.left(3) == 7 and H.Heap.right(3) == 8 and H.Heap.parent(3) == 1
LAST_IN = n // 2 - 1
assert LAST_IN == 4 and H.Heap.left(4) < n and H.Heap.left(5) >= n          # 4 has a child, 5 does not
LEAVES = list(range(n // 2, n))
assert LEAVES == [5, 6, 7, 8, 9, 10] and len(LEAVES) == math.ceil(n / 2) == 6
assert H.height(n) == 3 and 2 ** 3 <= n < 2 ** 4
bad = [i for i in range(1, n) if B[i] < B[H.Heap.parent(i)]]
assert bad == [9] and B[9] == 5 and B[4] == 6                              # the only violation: index 9 under index 4

# exam 23S-A-Q3a: the figure, level by level (None = smudged). Read off images/exams/23S-A-Q3a.png.
Q = BANK["23S-A-Q3a"]
assert Q["image"] == "images/exams/23S-A-Q3a.png" and "1, 4, 5, 8" in Q["solution"]
FIG = [None, 2, None, 3, 7, None, 6, 10, 9, 12, 11, None]
N = len(FIG)
assert N == 12
MISS = sorted(set(range(1, N + 1)) - {x for x in FIG if x})
assert MISS == [1, 4, 5, 8]
HOLES = [i for i, x in enumerate(FIG) if x is None]
assert HOLES == [0, 2, 5, 11]
path = [N - 1]
while path[-1]:
    path.append(H.Heap.parent(path[-1]))
assert sorted(path) == HOLES                                                 # the smudge is the path root -> index 11
SOLS = []
for p in itertools.permutations(MISS):
    it = iter(p)
    cand = [x if x is not None else next(it) for x in FIG]
    if H.is_heap(cand):
        SOLS.append(cand)
assert len(SOLS) == 1                                                        # exactly one way: the answer is forced
FULL = SOLS[0]
assert [FULL[i] for i in HOLES] == [1, 4, 5, 8]
assert FULL[2] < FULL[6] and FULL[5] < FULL[11]                              # 4 under nothing smaller, 5 above 8

# ---------------------------------------------------------------- frames
KW = dict(idx=True, gap=96, w=860)
F1 = [w.S(A),
      w.S(A, {4: "new", 9: "cmp", 10: "cmp"}, "הבנים של $4$: $9$ ו-$10$"),
      w.S(A, {4: "new", 1: "ok"}, "האב של $4$: $1$"),
      w.S(A, {3: "new", 7: "cmp", 8: "cmp", 1: "ok"}, "הבנים של $3$: $7$ ו-$8$"),
      w.S(A, {i: ("cmp" if i <= LAST_IN else "ok") for i in range(n)}, "פנימיים $0..4$ · עלים $5..10$")]
EX1 = w.frames("a", F1, 560, **KW)
EX0 = w.frames("i", [w.S(A)], 560, **KW)
F2 = [w.S(B, cap="בודקים כל צומת מול האב שלו"),
      w.S(B, {1: "ok", 2: "ok", 3: "ok", 4: "ok", 5: "ok", 6: "ok", 7: "ok", 8: "ok"}, "אינדקסים $1$ עד $8$: תקין"),
      w.S(B, {9: "bad", 4: "bad"}, "$5$ מתחת ל-$6$: הפרה"),
      w.S(A, {4: "ok", 9: "ok"}, "המערך הראשון: $5$ ו-$6$ במקום הנכון")]
EX2 = w.frames("b", F2, 560, **KW)
FX = [w.S([x if x is not None else 0 for x in FIG], blank=HOLES, cap="$12$ תאים, ארבעה מהם חסרים"),
      w.S(FULL, {0: "new"}, cap="השורש: $1$", blank=(2, 5, 11)),
      w.S(FULL, {0: "ok", 2: "new", 5: "new", 11: "new"}, cap="המסלול עולה כלפי מטה: $4,5,8$"),
      w.S(FULL, {0: "ok", 2: "ok", 5: "ok", 11: "ok"}, cap="ערימת מינימום תקינה")]
assert w.H.is_heap(FX[-1]["a"])
RX = st.raster("rx", Q["image"], 900, (1702, 666),
               rings=[("r0", 903, 120, 58), ("r2", 1358, 280, 58), ("r5", 1130, 438, 58), ("r11", 1017, 597, 58)])
ARRX = w.frames("x", FX, 150, tree=False, caps=True)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד איך ערימה נשמרת במערך, בלי שום מצביעים."),
    P("נחשב אב ובנים של כל אינדקס, נבדוק אם מערך הוא ערימת מינימום, ונספור עלים וגובה."),
    P("ובסוף נשחזר ערימה ממבחן אמיתי, שנשפך עליה קפה.", hold=0.4),
], stage='<div class="kicker">P01 · ערימות</div><h1>ערימה במערך</h1>'
         '<p>עץ כמעט שלם שנשמר במערך רמה אחרי רמה: אינדקסים של אב ובנים, תכונת הערימה, עלים וגובה.</p>',
   layout="title")

idea = Scene("idea", "עץ בתוך מערך", [
    P("ערימה היא עץ בינארי כמעט שלם: כל הרמות מלאות, חוץ אולי מהאחרונה, שמתמלאת משמאל לימין.", do=w.go("i", 0)),
    P("בגלל הצורה הזו אפשר לשמור אותה במערך: רמה אחרי רמה, משמאל לימין. השורש באינדקס אפס."),
    P("המספר הקטן ליד כל צומת הוא האינדקס שלו במערך, ואותו אינדקס כתוב מתחת לתא."),
    P("הבן השמאלי של $i$ נמצא ב-$2i+1$, והבן הימני ב-$2i+2$.", do=show("i-c1"),
      say="הבן השמאלי של אַיי נמצא בפעמיים אַיי ועוד אחת, והבן הימני בפעמיים אַיי ועוד שתיים."),
    P("והאב של $i$: מחסירים אחת, מחלקים בשתיים ומעגלים למטה.", do=show("i-c2"),
      say="והאב של אַיי: מחסירים אחת, מחלקים בשתיים ומעגלים למטה."),
    P("תכונת הערימה, בערימת מינימום: כל צומת קטן או שווה לבנים שלו. לכן המינימום תמיד בשורש.",
      do=show("i-c3")),
    P("שימו לב: זה סדר רק בין אב לבן. בין אחים, ובין ענפים שונים, אין שום סדר.", do=show("i-t"), hold=0.4),
], stage=f'<div class="stack">{EX0}</div>',
   panel=st.card("i-c1", "rule", "🔑 בנים: $2i+1$ ו-$2i+2$")
         + st.card("i-c2", "rule", "🔑 אב: $\\lfloor (i-1)/2 \\rfloor$")
         + st.card("i-c3", "ex", "ערימת מינימום: כל אב $\\le$ בניו")
         + st.card("i-t", "trap", "⚠️ אין סדר בין אחים: ערימה אינה ממוינת"))

ex1 = Scene("ex1", "אב, בנים ועלים", [
    P("ניקח את הערימה הזו, עם אחד עשר איברים, ונחשב משפחות.", do=w.go("a", 0)),
    P("הצומת באינדקס $4$: הבן השמאלי הוא פעמיים ארבע ועוד אחת, כלומר $9$. והימני $10$.", do=w.go("a", 1),
      say="הצומת באינדקס ארבע: הבן השמאלי הוא פעמיים ארבע ועוד אחת, כלומר תשע. והימני עשר."),
    P("והאב שלו: ארבע פחות אחת זה שלוש, חלקי שתיים זה אחת וחצי, ומעגלים למטה לאחת.", do=w.go("a", 2)),
    P("עכשיו אינדקס $3$: הבנים שלו $7$ ו-$8$. וגם האב שלו הוא $1$, כלומר $3$ ו-$4$ הם אחים.", do=w.go("a", 3)),
    P("מי פנימי ומי עלה? צומת פנימי אם יש לו בן שמאלי, כלומר אם $2i+1$ קטן מ-$n$.",
      say="מי פנימי ומי עלה? צומת פנימי אם יש לו בן שמאלי, כלומר אם פעמיים אַיי ועוד אחת קטן מאֶן."),
    P("לאינדקס $4$ יש בן, $9$. לאינדקס $5$ הבן היה $11$, ואין תא כזה. אז $4$ הוא הפנימי האחרון.",
      do=w.go("a", 4) + show("a-c1")),
    P("ובאופן כללי, הפנימי האחרון הוא $n$ חלקי שתיים, מעוגל למטה, פחות אחת.", do=show("a-c2"),
      say="ובאופן כללי, הפנימי האחרון הוא אֶן חלקי שתיים, מעוגל למטה, פחות אחת."),
    P("כל השאר עלים: אינדקסים $5$ עד $10$, כלומר שישה עלים. חצי מאחד עשר, מעוגל למעלה.", do=show("a-c3")),
    P("והגובה: יש ארבע רמות, אז הגובה שלוש. זה לוג בבסיס שתיים של אחד עשר, מעוגל למטה.", do=show("a-c4")),
    P("זהירות: גובה סופרים בקשתות, לא ברמות. שורש לבדו הוא גובה אפס.", do=show("a-t"), hold=0.4),
], stage=f'<div class="stack">{EX1}</div>',
   panel=st.card("a-c1", "ex", "$n=11$: הפנימי האחרון $4$")
         + st.card("a-c2", "rule", "🔑 פנימי אחרון: $\\lfloor n/2\\rfloor-1$")
         + st.card("a-c3", "rule", "🔑 עלים: $\\lfloor n/2\\rfloor..n-1$, יש $\\lceil n/2\\rceil$")
         + st.card("a-c4", "rule", "🔑 גובה: $\\lfloor \\log_2 n\\rfloor=3$")
         + st.card("a-t", "trap", "⚠️ גובה = מספר הרמות פחות אחת"))

ex2 = Scene("ex2", "ערימה או לא?", [
    P("עכשיו מערך אחר, כמעט זהה. האם הוא ערימת מינימום?", do=w.go("b", 0)),
    P("השורש אחת, הכי קטן. הרמה הראשונה נראית טוב. מפתה לעצור כאן ולהגיד כן.", do=show("b-t")),
    P("אבל צריך לבדוק כל צומת מול האב שלו, עד הסוף."),
    P("אינדקסים אחת עד שמונה: כל אחד גדול מהאב שלו. תקין.", do=w.go("b", 1)),
    P("אינדקס $9$: הערך חמש. האב שלו הוא אינדקס $4$, עם הערך שש. חמש קטן משש: הפרה.",
      do=w.go("b", 2) + show("b-c1")),
    P("אז המערך הזה אינו ערימת מינימום, למרות שהשורש הוא המינימום.", do=show("b-v")),
    P("במערך הראשון החמש והשש היו בסדר ההפוך, ושם כל צומת גדול מהאב שלו. זו ערימה.", do=w.go("b", 3)),
    P("הבדיקה עוברת פעם אחת על כל האיברים: מספיק להשוות כל איבר לאב שלו.", do=show("b-r"), hold=0.4),
], stage=f'<div class="stack">{EX2}</div>',
   panel=st.card("b-t", "trap", "⚠️ שורש קטן ורמה ראשונה תקינה זה לא מספיק")
         + st.card("b-c1", "ex", "אינדקס $9$: הערך $5$, ואצל האב $6$")
         + f'<div id="b-v" class="verdict bad h">לא ערימת מינימום ✗</div>'
         + st.card("b-r", "rule", "🔑 בודקים כל $i>0$ מול $A[\\lfloor (i-1)/2\\rfloor]$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>דנה ציירה ערימת מינימום שהיא תמורה של $1..n$. '
        'קפה נשפך לאורך מסלול שלם מהשורש לעלה. השלימו את המספרים, או הסבירו למה אי אפשר.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: דנה ציירה ערימת מינימום של המספרים מאחת עד $n$, ונשפך קפה לאורך מסלול שלם.",
      say="שאלה ממבחן: דנה ציירה ערימת מינימום של המספרים מאחת עד אֶן, ונשפך קפה לאורך מסלול שלם."),
    P("הצמתים האפורים הם המספרים שנמחקו. אפשר להשלים אותם?",
      do=show("rx-ring-r0", "rx-ring-r2", "rx-ring-r5", "rx-ring-r11")),
    P("קודם סופרים צמתים: יש שתים עשרה. לכן $n=12$, והמספרים הם אחת עד שתים עשרה.", do=w.go("x", 0),
      say="קודם סופרים צמתים: יש שתים עשרה. לכן אֶן שווה שתים עשרה, והמספרים הם אחת עד שתים עשרה."),
    P("אילו מספרים חסרים? מה שלא מופיע בציור: אחת, ארבע, חמש ושמונה.", do=show("x-c1")),
    P("השורש של ערימת מינימום הוא המינימום. לכן בשורש יש אחת.", do=w.go("x", 1)),
    P("ושלושת האחרים יושבים על מסלול אחד. לאורך מסלול מהשורש למטה, הערכים רק עולים.", do=show("x-c2")),
    P("אז הסדר כפוי: ארבע ברמה הראשונה, חמש מתחתיו, ושמונה בעלה.", do=w.go("x", 2)),
    P("ונבדוק את השכנים: ארבע קטן מהבן השני שלו, שש. וחמש מעל שמונה. הכול תקין.", do=w.go("x", 3)),
    P("והתשובה: אפשר להשלים, ובדרך אחת בלבד: אחת, ארבע, חמש ושמונה, מלמעלה למטה.", do=show("x-r")),
    P("המלכודת: לשכוח שהשורש חייב להיות אחת, ולנסות לשבץ את המספרים בניחוש.", do=show("x-t")),
    P("בדקנו את כל עשרים וארבעה הסידורים של ארבעת המספרים: רק אחד מהם נותן ערימה.", hold=0.5),
], stage=f'<div class="stack">{RX}{ARRX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "$n=12$, חסרים $1,4,5,8$")
         + st.card("x-c2", "rule", "🔑 במסלול מהשורש למטה הערכים עולים")
         + st.card("x-r", "rule", "🔑 $1,4,5,8$ מלמעלה למטה")
         + st.card("x-t", "trap", "⚠️ השורש של ערימת מינימום של $1..n$ הוא $1$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ערימה נשמרת במערך רמה אחרי רמה, והשורש באינדקס אפס.", do=show("r-1")),
    P("הבנים של $i$ הם $2i+1$ ו-$2i+2$, והאב הוא $i$ פחות אחת, חלקי שתיים, מעוגל למטה.", do=show("r-2"),
      say="הבנים של אַיי הם פעמיים אַיי ועוד אחת, ופעמיים אַיי ועוד שתיים. והאב הוא אַיי פחות אחת, חלקי שתיים, מעוגל למטה."),
    P("כדי לבדוק ערימה משווים כל איבר לאב שלו, את כולם.", do=show("r-3")),
    P("ובמסלול מהשורש לעלה הערכים עולים. ברמה הבאה נכניס איברים לערימה. נתראה שם.", do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$2i+1,\\; 2i+2,\\; \\lfloor (i-1)/2\\rfloor$</div></div>',
   panel=st.card("r-1", "rule", "🔑 מערך מאינדקס $0$, רמה אחרי רמה")
         + st.card("r-2", "rule", "🔑 בנים $2i+1,2i+2$ · אב $\\lfloor (i-1)/2\\rfloor$")
         + st.card("r-3", "rule", "🔑 בדיקה: כל איבר מול האב שלו")
         + st.card("r-4", "trap", "⚠️ גובה $\\lfloor\\log_2 n\\rfloor$, עלים $\\lceil n/2\\rceil$"))

VIDEO = Video("P01", "heaps", "ערימה במערך", [title, idea, ex1, ex2, exam, recap], bank={"23S-A-Q3a": None})
