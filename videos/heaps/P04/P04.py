# -*- coding: utf-8 -*-
"""P04 · build-heap ב-O(n) — video script (build: tools/video/vid.py P04).

Source: courses/heaps/C04.js (lesson + goal). Exam part: an original question "בסגנון מבחן" (bank={}): build-heap on
the descending array 15,14,...,1 — how many swaps? (11 = the sum of the node heights). The only plan candidate in
the bank, SAMP-1-Q1a (comparisons on a sorted array), is a twin of quiz C04-Q6 and is avoided.
Worked example is new: build-heap on [9,4,7,1,8,2,6,10,3,5] (n=10, 7 swaps, heights sum 8); the linear bound is shown
with the sum of heights (n=10: 8, n=1023: 1013).
Avoided on purpose: every C04 quiz case (n=16 order of indices, [12,5,9,3,8,7,1,15,2] build / swaps / inserts,
the Θ question as asked, sorted [1..7] comparisons).
Every array, swap count and height is computed below with the course checker (heaps/heap.py via w_heaps).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_heaps as w
from heaps import heap as H


def height_of(i, n):
    h = 0
    while 2 * i + 1 < n:
        i = 2 * i + 1
        h += 1
    return h


# ---------------------------------------------------------------- examples (checked)
B = [9, 4, 7, 1, 8, 2, 6, 10, 3, 5]
SB, RB, PER = w.steps_build(B)
assert len(B) // 2 - 1 == 4 and [i for i, _ in PER] == [4, 3, 2, 1, 0]
assert PER == [(4, 1), (3, 0), (2, 1), (1, 2), (0, 3)] and RB.swaps == 7
assert RB.a == [1, 3, 2, 4, 5, 7, 6, 10, 9, 8]
HB = {i: height_of(i, len(B)) for i, _ in PER}
assert HB == {4: 1, 3: 1, 2: 1, 1: 2, 0: 3} and sum(HB.values()) == 8 >= RB.swaps
assert all(s <= HB[i] for i, s in PER)                                       # node i sinks at most its height
assert sum(height_of(i, 1023) for i in range(1023)) == 1013 < 1023            # sum of heights < n
assert len(SB) == 13
# exam (original): descending 15..1
DESC = list(range(15, 0, -1))
SD, RD, PD = w.steps_build(DESC)
HD = {i: height_of(i, 15) for i, _ in PD}
assert all(s == HD[i] for i, s in PD)                                        # every node sinks all the way down
assert RD.swaps == 11 == sum(HD.values()) == 15 - 4
assert RD.a == [1, 5, 2, 7, 6, 3, 9, 8, 12, 14, 11, 4, 10, 13, 15]
NAIVE = 7 * 3
assert NAIVE == 21 and RD.swaps < 15 < NAIVE

KW = dict(idx=True, gap=96, w=860)
caps = ["$n=10$: הפנימיים הם $4,3,2,1,0$",
        "אינדקס $4$: הערך $8$, בן $5$", "מחליפים: $5$ עולה",
        "אינדקס $3$: הערך $1$, קטן מ-$10$ ומ-$3$: אין החלפה",
        "אינדקס $2$: הערך $7$, בנים $2$ ו-$6$", "מחליפים עם $2$",
        "אינדקס $1$: הערך $4$, בנים $1$ ו-$8$", "מחליפים עם $1$", "ממשיכים: בנים $10$ ו-$3$, מחליפים עם $3$",
        "אינדקס $0$: הערך $9$, בנים $1$ ו-$2$", "מחליפים עם $1$", "בנים $3$ ו-$5$: מחליפים עם $3$",
        "בנים $10$ ו-$4$: מחליפים עם $4$. ערימה!"]
for s, t in zip(SB, caps):
    s["cap"] = t
EX1 = w.frames("a", SB, 570, **KW)
FD = [w.S(DESC, cap="הקלט: ממוין בסדר יורד"),
      w.S(RD.a, {i: "ok" for i in range(15)}, cap="אחרי build-heap: $11$ החלפות")]
EXX = w.frames("x", FD, 570, idx=True, gap=96, w=900, r=27, fs=26, cell=52)

HT = ('<table class="delta" dir="ltr" style="font-size:30px"><thead><tr><th>$i$</th>'
      + "".join(f"<th>${i}$</th>" for i, _ in PER) + '<th>$\\Sigma$</th></tr></thead><tbody><tr><th>גובה</th>'
      + "".join(f"<td>${HB[i]}$</td>" for i, _ in PER) + f'<td>${sum(HB.values())}$</td></tr><tr><th>החלפות</th>'
      + "".join(f"<td>${s}$</td>" for _, s in PER) + f'<td>${RB.swaps}$</td></tr></tbody></table>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נהפוך מערך שרירותי לערימה, בבת אחת."),
    P("נריץ build-heap שלב אחרי שלב, ונבין למה הוא עולה זמן לינארי ולא $n\\log n$.",
      say="נריץ בִּילְד הִיפּ שלב אחרי שלב, ונבין למה הוא עולה זמן לינארי, ולא אֶן לוג אֶן."),
    P("ובסוף שאלה בסגנון מבחן: כמה החלפות במקרה הכי גרוע.", hold=0.4),
], stage='<div class="kicker">P04 · ערימות</div><h1>build-heap ב-$O(n)$</h1>'
         '<p>heapify-down מכל צומת פנימי, מהאחרון ועד השורש. רוב הצמתים כמעט לא זזים.</p>', layout="title")

CODE = ('<div id="i-code" class="card ex h" style="direction:ltr;text-align:left;font-family:Consolas,monospace;'
        'font-size:30px;white-space:pre;line-height:1.5">build_heap(A):\n  for i from n//2 - 1 down to 0:\n'
        '    down(A, n, i)</div>')
idea = Scene("idea", "מלמטה למעלה", [
    P("נתון מערך כלשהו, ורוצים ערימת מינימום. אפשר להכניס איבר אחרי איבר, אבל יש דרך מהירה יותר."),
    P("הרעיון: עלה לבדו הוא כבר ערימה קטנה. אז מדלגים על כל העלים.", do=show("i-c1")),
    P("מתחילים מהצומת הפנימי האחרון, $n$ חלקי שתיים מעוגל למטה פחות אחת, והולכים אחורה עד השורש.",
      say="מתחילים מהצומת הפנימי האחרון, אֶן חלקי שתיים מעוגל למטה פחות אחת, והולכים אחורה עד השורש.",
      do=show("i-code")),
    P("בכל צומת מריצים heapify-down, בדיוק כמו בהוצאת מינימום.", do=show("i-c2")),
    P("למה דווקא מלמטה למעלה? כי כשמגיעים לצומת, שני תתי העצים שלו כבר ערימות.", do=show("i-r")),
    P("ואז heapify-down מהצומת מתקן את כל תת העץ שלו. אם הולכים מלמעלה למטה, זה לא עובד.",
      do=show("i-t"), hold=0.4),
], stage=f'<div class="stack">{CODE}</div>',
   panel=st.card("i-c1", "ex", "עלים: ערימות בגודל $1$, מדלגים")
         + st.card("i-c2", "rule", "🔑 heapify-down מ-$\\lfloor n/2\\rfloor-1$ עד $0$")
         + st.card("i-r", "rule", "🔑 תתי העצים כבר ערימות כשמגיעים לצומת")
         + st.card("i-t", "trap", "⚠️ מהשורש כלפי מטה: לא ערימה"))

ex1 = Scene("ex1", "דוגמה צעד אחר צעד", [
    P("הנה מערך עם עשרה איברים. הצמתים הפנימיים הם ארבע, שלוש, שתיים, אחת ואפס.", do=w.go("a", 0)),
    P("מתחילים באינדקס $4$: הערך שמונה, ויש לו בן אחד, חמש. חמש קטן, אז מחליפים.",
      do=w.go("a", 1) + w.go("a", 2)),
    P("אינדקס $3$: הערך אחת, קטן משני הבנים שלו. אין החלפה.", do=w.go("a", 3)),
    P("אינדקס $2$: הערך שבע, והבנים שתיים ושש. מחליפים עם שתיים.", do=w.go("a", 4) + w.go("a", 5)),
    P("אינדקס $1$: הערך ארבע. הבן הקטן הוא אחת, מחליפים.", do=w.go("a", 6) + w.go("a", 7)),
    P("ארבע ממשיך לרדת: הבנים החדשים עשר ושלוש, אז מחליפים גם עם שלוש.", do=w.go("a", 8)),
    P("ולבסוף השורש, תשע. הוא מתחלף עם אחת, אחר כך עם שלוש, ואחר כך עם ארבע.",
      do=w.go("a", 9) + w.go("a", 10)),
    P("שימו לב שהוא יורד עד הרמה האחרונה: שלוש החלפות.", do=w.go("a", 11) + w.go("a", 12)),
    P("סך הכול שבע החלפות, והמערך הוא ערימת מינימום.", do=show("a-c1")),
    P("המלכודת: לחשוב שכל צומת עושה רק החלפה אחת. צומת גבוה יכול לרדת כמה רמות.", do=show("a-t"),
      hold=0.4),
], stage=f'<div class="stack">{EX1}</div>',
   panel=st.card("a-c1", "ex", "סך הכול $1+0+1+2+3=7$ החלפות")
         + st.card("a-t", "trap", "⚠️ צומת יכול לרדת יותר מרמה אחת"))

ex2 = Scene("ex2", "למה לינארי?", [
    P("כמה זה עולה? צומת בגובה $h$ יורד לכל היותר $h$ רמות. כלומר, לכל היותר $h$ החלפות.",
      say="כמה זה עולה? צומת בגובה אֵייץ' יורד לכל היותר אֵייץ' רמות. כלומר, לכל היותר אֵייץ' החלפות.",
      do=show("b-c1")),
    P("בדוגמה שלנו: הגבהים של הצמתים הפנימיים הם אחת, אחת, אחת, שתיים ושלוש. סכום של שמונה.",
      do=show("b-tab")),
    P("וההחלפות בפועל: שבע. אף צומת לא ירד יותר מהגובה שלו."),
    P("עכשיו בערימה גדולה: חצי מהצמתים הם עלים, עם גובה אפס. רבע בגובה אחת, שמינית בגובה שתיים.",
      do=show("b-c2")),
    P("הרוב הגדול יושב למטה, ועושה מעט עבודה. רק מעט צמתים גבוהים."),
    P("הסכום הזה קטן מ-$n$. למשל, בעץ מלא עם אלף עשרים ושלושה צמתים, סכום הגבהים הוא אלף שלוש עשרה.",
      say="הסכום הזה קטן מאֶן. למשל, בעץ מלא עם אלף עשרים ושלושה צמתים, סכום הגבהים הוא אלף שלוש עשרה.",
      do=show("b-c3")),
    P("ולכן build-heap לינארי. החשבון של חצי $n$ צמתים כפול לוג $n$ הוא חסם נכון, אבל רחוק מהאמת.",
      say="ולכן בִּילְד הִיפּ לינארי. החשבון של חצי אֶן צמתים כפול לוג אֶן הוא חסם נכון, אבל רחוק מהאמת.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="stack"><div id="b-tab" class="h">{HT}</div></div>',
   panel=st.card("b-c1", "rule", "🔑 צומת בגובה $h$: עד $h$ החלפות")
         + st.card("b-c2", "ex", "$n/2$ בגובה $0$, $n/4$ בגובה $1$, $n/8$ בגובה $2$…")
         + st.card("b-c3", "ex", "$n=1023$: סכום הגבהים $1013$")
         + st.card("b-t", "trap", "⚠️ $\\frac{n}{2}\\cdot\\log n$ הוא חסם רופף"))

EXY = w.frames("y", [FD[1]], 570, idx=True, gap=96, w=900, r=27, fs=26, cell=52)

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>מריצים build-heap (מינימום) על המערך '
        '$[15,14,\\dots,1]$ ($n=15$). כמה החלפות מתבצעות?</div>')
OPTS = st.options("x", [("a", "$11$"), ("b", "$21$"), ("c", "$15$"), ("d", "$0$")],
                  notes={"a": "סכום הגבהים", "b": "$7\\cdot 3$: חסם רופף", "c": "$n$", "d": "זה במערך עולה"})
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מריצים build-heap על המערך מחמש עשרה ועד אחת, בסדר יורד. כמה החלפות?",
      say="שאלה בסגנון מבחן: מריצים בִּילְד הִיפּ על המערך מחמש עשרה ועד אחת, בסדר יורד. כמה החלפות?",
      do=w.go("x", 0)),
    P("זה המקרה הגרוע: כל צומת גדול מכל מה שמתחתיו. לכן כל צומת יורד עד הסוף, עד עלה.", do=show("x-c1")),
    P("אז כל צומת עושה בדיוק כמו הגובה שלו. וצריך לסכום גבהים."),
    P("זה עץ מלא עם ארבע רמות. ברמה של גובה אחת יש ארבעה צמתים, בגובה שתיים שניים, ובגובה שלוש השורש.",
      do=show("x-c2")),
], stage=f'<div class="stack">{EXX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "יורד: כל צומת יורד עד עלה")
         + st.card("x-c2", "ex", "$4\\cdot1+2\\cdot2+1\\cdot3=11$"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן: התשובות", [
    P("ארבע ועוד ארבע ועוד שלוש: אחת עשרה החלפות.", do=show("x-ok-a")),
    P("עשרים ואחת זה שבעה צמתים פנימיים כפול שלוש רמות: חסם, אבל לא המספר.", do=show("x-n-b", "x-x-b")),
    P("חמש עשרה זה $n$, ואפס זה מה שקורה במערך ממוין **עולה**, שכבר ערימה.",
      say="חמש עשרה זה אֶן, ואפס זה מה שקורה במערך ממוין עולה, שכבר ערימה.",
      do=show("x-n-c", "x-x-c", "x-n-d", "x-x-d", "x-n-a")),
    P("גם במקרה הגרוע, אחת עשרה קטן מחמש עשרה: עוד הוכחה קטנה שהבנייה לינארית.", do=show("x-r"), hold=0.5),
], stage=f'<div class="stack">{EXY}</div>',
   panel=OPTS
         + st.card("x-r", "rule", "🔑 החלפות $\\le$ סכום הגבהים $<n$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: build-heap מריץ heapify-down מהצומת הפנימי האחרון ועד השורש.", do=show("r-1")),
    P("הסדר מלמטה למעלה חיוני: תתי העצים כבר ערימות.", do=show("r-2")),
    P("וצומת יורד לכל היותר לפי הגובה שלו. סכום הגבהים קטן מ-$n$, ולכן הבנייה לינארית.", do=show("r-3"),
      say="וצומת יורד לכל היותר לפי הגובה שלו. סכום הגבהים קטן מאֶן, ולכן הבנייה לינארית."),
    P("ברמה הבאה נשנה מפתח בתוך ערימה, ונמחק איבר מאמצע המערך. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$\\sum_h \\frac{n}{2^{h+1}}\\cdot h = O(n)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $i=\\lfloor n/2\\rfloor-1,\\dots,0$: down")
         + st.card("r-2", "rule", "🔑 מלמטה למעלה, לא להפך")
         + st.card("r-3", "trap", "⚠️ לא $n\\log n$: רוב הצמתים כמעט לא זזים"))

VIDEO = Video("P04", "heaps", "build-heap ב-O(n)", [title, idea, ex1, ex2, exam, exam2, recap], bank={})
