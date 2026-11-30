# -*- coding: utf-8 -*-
"""P03 · הוצאת מינימום ו-heapify-down — video script (build: tools/video/vid.py P03).

Source: courses/heaps/C03.js (lesson + goal). Exam anchor: 21S-A-Q5a (extract the maximum of the pictured max-heap,
then insert 8 back; draw both heaps), which no guided quiz uses. The figure is shown as the original raster first; the
animated tree is the same heap read off it, [8,5,7,4,1,6,3,2] (the bank's steps state this array too).
Worked examples are new: extract-min from [1,3,2,7,4,6,5,9,8,10] (the RIGHT child is the smaller one, 2 swaps down to a
leaf) and from [1,2,6,3,4,7,8,9,10,5] (stops at an internal node, 2 swaps).
Avoided on purpose: every C03 quiz case ([3,4,5,8,9,6,7,10], [2,7,3,8,9,5,4], three extractions from
[1,3,2,6,4,5,9,8,7], the buggy child choice, n=15 worst case).
Every array and swap count is computed below with the course checker (heaps/heap.py via w_heaps).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
E1 = [1, 3, 2, 7, 4, 6, 5, 9, 8, 10]
S1, R1, top1 = w.steps_extract(E1)
assert top1 == 1 and R1.swaps == 2 and R1.a == [2, 3, 5, 7, 4, 6, 10, 9, 8]
assert [x for _, x in R1.log] == [(0, 2), (2, 6)]                           # 10 goes right (2 < 3), then to 5
assert H.Heap.left(6) >= len(R1.a)                                           # index 6 is a leaf: the walk ends there
E2 = [1, 2, 6, 3, 4, 7, 8, 9, 10, 5]
S2, R2, top2 = w.steps_extract(E2)
assert top2 == 1 and R2.swaps == 2 and R2.a == [2, 3, 6, 5, 4, 7, 8, 9, 10]
assert [x for _, x in R2.log] == [(0, 1), (1, 3)]
assert H.Heap.left(3) < len(R2.a) and R2.a[3] < min(R2.a[7], R2.a[8])         # stops at index 3, which HAS children
# wrong habit: always the left child -> not a heap
bad = [10, 3, 2, 7, 4, 6, 5, 9, 8]
bad[0], bad[1] = bad[1], bad[0]
assert not H.is_heap(bad)

# exam 21S-A-Q5a: the max-heap of the figure, level by level
Q = BANK["21S-A-Q5a"]
CTX = "images/exams/21S-A-c5.png"
assert Q["contextId"] == "21S-A-c5"
MX = [8, 5, 7, 4, 1, 6, 3, 2]
assert H.is_heap(MX, mx=True)
SX1, RX1, topx = w.steps_extract(MX, mx=True)
assert topx == 8 and RX1.a == [7, 5, 6, 4, 1, 2, 3] and RX1.swaps == 2
SX2, RX2 = w.steps_insert(RX1.a, 8, mx=True)
assert RX2.a == [8, 7, 6, 5, 1, 2, 3, 4] and RX2.swaps == 3
assert RX2.a != MX                                                           # same keys, a different heap
assert "[7,5,6,4,1,2,3]" in str(Q["steps"]).replace(" ", "") and "[8,7,6,5,1,2,3,4]" in str(Q["steps"]).replace(" ", "")

KW = dict(idx=True, gap=96, w=860)
c = ["המינימום $1$ יוצא, והאחרון $10$ יעבור לשורש", "$10$ בשורש. הבנים: $3$ ו-$2$",
     "הקטן הוא $2$, הימני: מחליפים", "בנים $6$ ו-$5$: מחליפים עם $5$. עלה, סוף"]
for s, t in zip(S1, c):
    s["cap"] = t
EX1 = w.frames("a", S1, 570, **KW)
c = ["$1$ יוצא, $5$ יעבור לשורש", "$5$ בשורש. הבנים: $2$ ו-$6$", "מחליפים עם $2$. הבנים עכשיו: $3$ ו-$4$",
     "מחליפים עם $3$. הבנים: $9$ ו-$10$, גדולים: עוצרים"]
for s, t in zip(S2, c):
    s["cap"] = t
EX2 = w.frames("b", S2, 570, **KW)
c = ["המקסימום $8$ יוצא, האחרון $2$ עולה", "$2$ בשורש. הבנים: $5$ ו-$7$", "הגדול הוא $7$: מחליפים",
     "בנים $6$ ו-$3$: מחליפים עם $6$"]
for s, t in zip(SX1, c):
    s["cap"] = t
c = ["$8$ חוזר כעלה אחרון, באינדקס $7$", "$8>4$: מחליפים", "$8>5$: מחליפים", "$8>7$: מחליפים, בשורש"]
for s, t in zip(SX2, c):
    s["cap"] = t
FX = SX1 + SX2
RAST = st.raster("xr", CTX, 700, (882, 497))
EXX = w.frames("x", FX, 570, **KW).replace('style="height:570px">',
                                           f'style="height:570px"><div id="xr0" class="hp-frame">{RAST}</div>', 1)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נוציא את המינימום מערימה, ונתקן אותה כלפי מטה."),
    P("נראה למה מחליפים תמיד עם הבן הקטן, ומתי עוצרים."),
    P("ובסוף נפתור שאלה ממבחן על ערימת מקסימום.", hold=0.4),
], stage='<div class="kicker">P03 · ערימות</div><h1>הוצאת מינימום ו-heapify-down</h1>'
         '<p>האחרון עולה לשורש ויורד, בכל צעד עם הבן הקטן, עד שהוא קטן משני בניו.</p>', layout="title")

CODE = ('<div id="i-code" class="card ex h" style="direction:ltr;text-align:left;font-family:Consolas,monospace;'
        'font-size:26px;white-space:pre;line-height:1.5">down(A, n, i):\n  while 2*i+1 &lt; n:\n    c = 2*i+1\n'
        '    if c+1 &lt; n and A[c+1] &lt; A[c]: c += 1\n    if A[i] &lt;= A[c]: break\n'
        '    swap(A[i], A[c]);  i = c</div>')
idea = Scene("idea", "שלושה צעדים", [
    P("המינימום של ערימת מינימום נמצא בשורש. לקרוא אותו קל. אבל איך מוציאים אותו?"),
    P("אם פשוט מוחקים את השורש, נשאר חור, והעץ כבר לא כמעט שלם.", do=show("i-t1")),
    P("לכן: שומרים את השורש, ומעבירים לשורש את האיבר **האחרון** במערך. המערך קטן באחד.",
      do=show("i-c1")),
    P("עכשיו בשורש יש איבר גדול, כנראה. מתקנים כלפי מטה, וזה heapify-down.", do=show("i-code")),
    P("בכל צעד בוחרים את הבן **הקטן** מבין השניים. אם הצומת גדול ממנו, מחליפים ויורדים.",
      do=show("i-c2")),
    P("ועוצרים כשהצומת קטן או שווה לשני הבנים, או כשהוא כבר עלה.", do=show("i-c3")),
    P("למה דווקא הקטן? כי הבן שעולה נהיה האב של האח שלו. רק הקטן מבין השניים יכול לשבת מעל האח.",
      do=show("i-r"), hold=0.4),
], stage=f'<div class="stack">{CODE}</div>',
   panel=st.card("i-t1", "trap", "⚠️ לא מוחקים ולא מזיזים את המערך שמאלה")
         + st.card("i-c1", "rule", "🔑 האחרון עובר לשורש")
         + st.card("i-c2", "rule", "🔑 מחליפים עם הבן הקטן")
         + st.card("i-c3", "ex", "עוצרים: קטן משני הבנים, או עלה")
         + st.card("i-r", "rule", "🔑 הבן הקטן עולה, ונשאר קטן מאחיו"))

ex1 = Scene("ex1", "דוגמה: הבן הימני", [
    P("ערימת מינימום עם עשרה איברים. נוציא את המינימום, אחת.", do=w.go("a", 0)),
    P("האיבר האחרון הוא עשר, באינדקס $9$. הוא עובר לשורש, והמערך מתקצר.", do=w.go("a", 1)),
    P("לשורש שני בנים: שלוש משמאל, ושתיים מימין. הקטן הוא שתיים, **הימני**."),
    P("עשר גדול משתיים, אז מחליפים. עשר יורד לאינדקס $2$.", do=w.go("a", 2)),
    P("עכשיו הבנים שלו הם שש וחמש. הקטן הוא חמש, ומחליפים.", do=w.go("a", 3)),
    P("עשר הגיע לאינדקס $6$. אין לו בנים, הוא עלה, ולכן עוצרים. שתי החלפות.", do=show("a-c1")),
    P("המלכודת: להחליף תמיד עם הבן השמאלי. כאן זה היה מעלה את שלוש לשורש, מעל שתיים. וזו כבר לא ערימה.",
      do=show("a-t"), hold=0.4),
], stage=f'<div class="stack">{EX1}</div>',
   panel=st.card("a-c1", "ex", "הוצא $1$, שתי החלפות")
         + st.card("a-t", "trap", "⚠️ הבן הקטן, לא הבן השמאלי"))

ex2 = Scene("ex2", "עצירה באמצע", [
    P("עוד ערימה. נוציא שוב את המינימום, ונראה עצירה באמצע הדרך.", do=w.go("b", 0)),
    P("האחרון הוא חמש. הוא עובר לשורש.", do=w.go("b", 1)),
    P("הבנים שתיים ושש. הקטן שתיים, וחמש גדול ממנו: מחליפים.", do=w.go("b", 2)),
    P("עכשיו הבנים שלוש וארבע. הקטן שלוש, וחמש גדול ממנו: מחליפים.", do=w.go("b", 3)),
    P("חמש באינדקס $3$. יש לו בנים, תשע ועשר, אבל שניהם גדולים ממנו. אז עוצרים, גם בלי להגיע לעלה.",
      do=show("b-c1")),
    P("מספר ההחלפות הוא כמה רמות האיבר ירד. לכל היותר גובה העץ שנשאר אחרי ההוצאה.", do=show("b-r")),
    P("ולכן הוצאת מינימום עולה $O(\\log n)$, ובכל רמה שתי השוואות: בן מול בן, וצומת מול הקטן.",
      say="ולכן הוצאת מינימום עולה אוֹ של לוג אֶן, ובכל רמה שתי השוואות: בן מול בן, וצומת מול הקטן.",
      hold=0.4),
], stage=f'<div class="stack">{EX2}</div>',
   panel=st.card("b-c1", "ex", "$5$ נעצר באינדקס $3$: קטן מ-$9$ ומ-$10$")
         + st.card("b-r", "rule", "🔑 החלפות $\\le$ הגובה: $O(\\log n)$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונה ערימת מקסימום (בציור). ציירו את הערימה '
        'אחרי הוצאת המקסימום, ואת הערימה אחרי שמכניסים את $8$ מחדש.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: נתונה ערימת מקסימום. מוציאים את המקסימום, ואחר כך מכניסים אותו בחזרה."),
    P("זו ערימת **מקסימום**: כל אב גדול מבניו. אז כל ההשוואות מתהפכות.", do=show("x-c0")),
    P("נעתיק את הציור לעץ ולמערך. המקסימום שמונה בשורש, והאחרון הוא שתיים.",
      do=hide("xr0") + show("x-f-0")),
    P("שתיים עובר לשורש. הבנים שלו: חמש ושבע.", do=w.go("x", 1)),
    P("בערימת מקסימום מחליפים עם הבן **הגדול**: שבע. שתיים יורד.", do=w.go("x", 2)),
    P("הבנים החדשים שש ושלוש. הגדול שש, ושתיים קטן ממנו: מחליפים. זו הערימה הראשונה.",
      do=w.go("x", 3) + show("x-c1")),
    P("עכשיו מכניסים את שמונה בחזרה. הוא נכנס כעלה אחרון, ולא ישר לשורש.", do=w.go("x", 4)),
    P("שמונה גדול מהאב ארבע: מחליפים. גדול מחמש: מחליפים.", do=w.go("x", 5) + w.go("x", 6)),
    P("וגדול משבע: מחליפים, והוא בשורש. זו הערימה השנייה.", do=w.go("x", 7) + show("x-c2")),
    P("שימו לב: אותם מפתחות, אבל ערימה שונה מזו שבציור. וזה בסדר, שתיהן חוקיות.", do=show("x-r")),
    P("שתי מלכודות: להחליף עם הבן הקטן מתוך הרגל של ערימת מינימום, ולשים את שמונה ישר בשורש.",
      do=show("x-t"), hold=0.5),
], stage=f'<div class="stack">{EXX}</div>',
   panel=STEM
         + st.card("x-c0", "rule", "🔑 ערימת מקסימום: יורדים עם הבן הגדול")
         + st.card("x-c1", "ex", "אחרי הוצאה: $[7,5,6,4,1,2,3]$")
         + st.card("x-c2", "ex", "אחרי הכנסה: $[8,7,6,5,1,2,3,4]$")
         + st.card("x-r", "rule", "🔑 אותם מפתחות, ערימה אחרת")
         + st.card("x-t", "trap", "⚠️ לא הבן הקטן, ולא ישר לשורש"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מוציאים את השורש, ומעבירים אליו את האיבר האחרון.", do=show("r-1")),
    P("יורדים בכל צעד עם הבן הקטן, ובערימת מקסימום עם הגדול.", do=show("r-2")),
    P("ועוצרים כשהאיבר קטן משני הבנים, או בעלה.", do=show("r-3")),
    P("ברמה הבאה נבנה ערימה שלמה ממערך, בזמן לינארי. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$A[0]\\leftarrow A[n-1],\\ \\ \\text{down}(0)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 האחרון עובר לשורש")
         + st.card("r-2", "rule", "🔑 הבן הקטן (במקסימום: הגדול)")
         + st.card("r-3", "trap", "⚠️ עוצרים גם באמצע, כשאין הפרה"))

VIDEO = Video("P03", "heaps", "הוצאת מינימום ו-heapify-down", [title, idea, ex1, ex2, exam, recap],
              bank={"21S-A-Q5a": None})
