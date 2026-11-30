# -*- coding: utf-8 -*-
"""P02 · הכנסה ו-heapify-up — video script (build: tools/video/vid.py P02).

Source: courses/heaps/C02.js (lesson + goal). Exam anchor: 22S-B-Q1c (true/false: inserting into a min-heap of size n
is Θ(1) in the best case — true), which no guided quiz uses.
Worked examples are new: insert 3 into [2,6,4,9,7,5,8,12,10] (2 swaps), then insert 1 into the result (up to the
root: 3 swaps = height of the new tree), the worst case for n=31 (5 swaps), and for the exam insert 20 (0 swaps).
Avoided on purpose: every C02 quiz case (the heap [3,8,5,10,9,6,7] with 4 or 1, n=15 worst case, the buggy
comparison, the sequence 5,3,8,1,9,2).
Every array, swap count and bound is computed below with the course checker (heaps/heap.py via w_heaps).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
H9 = [2, 6, 4, 9, 7, 5, 8, 12, 10]
S1, R1 = w.steps_insert(H9, 3)
assert R1.swaps == 2 and R1.a == [2, 3, 4, 9, 6, 5, 8, 12, 10, 7]
assert [s["a"] for s in S1][1] == [2, 6, 4, 9, 3, 5, 8, 12, 10, 7]
S2, R2 = w.steps_insert(R1.a, 1)
assert R2.swaps == 3 == H.height(len(R2.a)) and R2.a[0] == 1                 # a new minimum climbs to the root
for n in (10, 31):                                                           # worst case = height of the NEW tree
    h = H.Heap(list(range(2, n + 2)))
    h.insert(1)
    assert h.swaps == H.height(n + 1)
assert H.height(32) == 5 and H.height(31) == 4                               # n=31: 5, not 4
SX, RX = w.steps_insert(R2.a, 20)
assert RX.swaps == 0 and RX.cmps == 1 and RX.a[-1] == 20                     # best case: one comparison, no swap
assert H.Heap.parent(len(R2.a)) == 5 and R2.a[5] == 5

Q = BANK["22S-B-Q1c"]
assert Q["verdict"] is True and "Θ(1)" in Q["question"].replace("\\Theta", "Θ")

KW = dict(idx=True, gap=96, w=860)
F1 = [w.S(H9, cap="הערימה לפני ההכנסה")] + S1 + [w.S(R1.a, {1: "ok", 0: "ok"}, "$2\\le 3$: עוצרים")]
F1[1]["cap"] = "$3$ נכנס בסוף, באינדקס $9$"
F1[2]["cap"] = "$3<7$: מחליפים"
F1[3]["cap"] = "$3<6$: מחליפים"
EX1 = w.frames("a", F1, 570, **KW)
F2 = S2
F2[0]["cap"] = "$1$ נכנס באינדקס $10$"
F2[1]["cap"] = "$1<6$: מחליפים"
F2[2]["cap"] = "$1<3$: מחליפים"
F2[3]["cap"] = "$1<2$: מחליפים, והגענו לשורש"
EX2 = w.frames("b", F2, 570, **KW)
FX = [w.S(R2.a, cap="הערימה מהדוגמה")] + SX + [w.S(RX.a, {11: "ok", 5: "ok"}, "$5\\le 20$: עוצרים מיד")]
FX[1]["cap"] = "$20$ נכנס באינדקס $11$"
EXX = w.frames("x", FX, 570, **KW)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכניס איברים לערימת מינימום."),
    P("נראה איך האיבר החדש עולה למקומו, החלפה אחרי החלפה, ונספור כמה החלפות יכולות להיות."),
    P("ובסוף נכריע בטענה של נכון או לא נכון ממבחן.", hold=0.4),
], stage='<div class="kicker">P02 · ערימות</div><h1>הכנסה ו-heapify-up</h1>'
         '<p>מוסיפים בסוף המערך ומעלים את האיבר כל עוד הוא קטן מהאב שלו.</p>', layout="title")

CODE = ('<div id="i-code" class="card ex h" style="direction:ltr;text-align:left;font-family:Consolas,monospace;font-size:27px;'
        'white-space:pre;line-height:1.5">Insert(A, x):\n  A.append(x);  i = len(A) - 1\n'
        '  while i &gt; 0 and A[(i-1)//2] &gt; A[i]:\n    swap(A[i], A[(i-1)//2])\n    i = (i-1)//2</div>')
idea = Scene("idea", "שני שלבים", [
    P("איך מכניסים איבר לערימה, בלי להרוס את הצורה ובלי להרוס את הסדר?"),
    P("שלב ראשון: שמים אותו בתא הפנוי הראשון, בסוף המערך. כך העץ נשאר כמעט שלם.", do=show("i-c1")),
    P("אבל אולי הוא קטן מהאב שלו, וזו הפרה. אז מתקנים כלפי מעלה.", do=show("i-code")),
    P("שלב שני, heapify-up: כל עוד האיבר קטן מהאב שלו, מחליפים ביניהם, ועולים צעד.", do=show("i-c2")),
    P("עוצרים כשהאב קטן או שווה לו, או כשהגענו לשורש.", do=show("i-c3")),
    P("שימו לב: משווים רק לאב הישיר. לא לאח, ולא לאף צומת אחר בעץ.", do=show("i-t"), hold=0.4),
], stage=f'<div class="stack">{CODE}</div>',
   panel=st.card("i-c1", "rule", "🔑 שלב 1: מוסיפים בסוף המערך")
         + st.card("i-c2", "rule", "🔑 שלב 2: קטן מהאב? מחליפים ועולים")
         + st.card("i-c3", "ex", "עוצרים: אב $\\le$ איבר, או בשורש")
         + st.card("i-t", "trap", "⚠️ משווים רק לאב, לא לאחים"))

ex1 = Scene("ex1", "דוגמה: הכנסת 3", [
    P("זו ערימת מינימום עם תשעה איברים. נכניס אליה את שלוש.", do=w.go("a", 0)),
    P("שלוש נכנס לתא הפנוי הראשון, אינדקס $9$. האב שלו הוא אינדקס $4$, עם הערך שבע.", do=w.go("a", 1)),
    P("שלוש קטן משבע, אז מחליפים. עכשיו שלוש באינדקס $4$.", do=w.go("a", 2)),
    P("האב החדש הוא אינדקס $1$, עם הערך שש. שלוש קטן משש: מחליפים שוב.", do=w.go("a", 3)),
    P("עכשיו האב הוא השורש, שתיים. שתיים קטן משלוש, אז עוצרים.", do=w.go("a", 4)),
    P("סך הכול שתי החלפות, ושימו לב לעץ ולמערך יחד: כל החלפה מזיזה שני תאים במערך.", do=show("a-c1")),
    P("והמלכודת: להמשיך להשוות אחרי שהאב כבר קטן יותר. ברגע שהאב קטן או שווה, הסדר מעליו כבר תקין.",
      do=show("a-t"), hold=0.4),
], stage=f'<div class="stack">{EX1}</div>',
   panel=st.card("a-c1", "ex", "הכנסת $3$: שתי החלפות")
         + st.card("a-t", "trap", "⚠️ האב קטן או שווה? עוצרים מיד"))

ex2 = Scene("ex2", "המקרה הגרוע", [
    P("כמה החלפות יכולות להיות לכל היותר? נכניס איבר שקטן מכולם: אחת.", do=w.go("b", 0)),
    P("אחת נכנס באינדקס $10$, וקטן מהאב שש. מחליפים.", do=w.go("b", 1)),
    P("קטן גם משלוש, מחליפים. וקטן גם משתיים, מחליפים, ומגיעים לשורש.", do=w.go("b", 2)),
    P("שלוש החלפות. עלינו מהרמה התחתונה עד השורש, וזה בדיוק גובה העץ.", do=w.go("b", 3) + show("b-c1")),
    P("ולכן הכנסה עולה לכל היותר את הגובה, כלומר לוג $n$: $O(\\log n)$.", do=show("b-r"),
      say="ולכן הכנסה עולה לכל היותר את הגובה, כלומר לוג אֶן: אוֹ של לוג אֶן."),
    P("אבל זהירות: גובה של איזה עץ? של העץ **אחרי** ההכנסה.", do=show("b-t")),
    P("למשל בערימה עם שלושים ואחד איברים כל הרמות מלאות, והגובה ארבע."),
    P("האיבר החדש פותח רמה חדשה, באינדקס שלושים ואחת. בעץ של שלושים ושניים הגובה חמש.", do=show("b-c2")),
    P("אז מינימום חדש עושה חמש החלפות, לא ארבע.", hold=0.4),
], stage=f'<div class="stack">{EX2}</div>',
   panel=st.card("b-c1", "ex", "$1$ עלה עד השורש: $3$ החלפות")
         + st.card("b-r", "rule", "🔑 החלפות $\\le$ גובה העץ: $O(\\log n)$")
         + st.card("b-t", "trap", "⚠️ הגובה של העץ <b>אחרי</b> ההכנסה")
         + st.card("b-c2", "ex", "$n=31$: עד $\\lfloor\\log_2 32\\rfloor=5$ החלפות"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נכון או לא נכון: הכנסת איבר חדש לערימת מינימום '
        'בגודל $n$ היא בסיבוכיות $\\Theta(1)$ במקרה הטוב.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("טענה ממבחן: הכנסת איבר לערימת מינימום בגודל $n$ היא תטא של אחת במקרה הטוב. נכון או לא?",
      say="טענה ממבחן: הכנסת איבר לערימת מינימום בגודל אֶן היא תטא של אחת במקרה הטוב. נכון או לא?"),
    P("ראינו שבמקרה הגרוע ההכנסה עולה לוג $n$. אבל השאלה היא על המקרה **הטוב**.",
      say="ראינו שבמקרה הגרוע ההכנסה עולה לוג אֶן. אבל השאלה היא על המקרה הטוב.", do=w.go("x", 0)),
    P("מתי heapify-up עוצר מיד? כשהאיבר החדש גדול או שווה לאב שלו."),
    P("נכניס עשרים לערימה מהדוגמה. הוא נכנס באינדקס $11$, והאב שלו הוא אינדקס $5$, עם חמש.",
      do=w.go("x", 1)),
    P("חמש קטן מעשרים, ולכן עוצרים: השוואה אחת, אפס החלפות.", do=w.go("x", 2) + show("x-c1")),
    P("וזה לא תלוי בגודל הערימה: לכל $n$ אפשר להכניס איבר גדול מכולם, והעבודה קבועה.",
      say="וזה לא תלוי בגודל הערימה: לכל אֶן אפשר להכניס איבר גדול מכולם, והעבודה קבועה.", do=show("x-c2")),
    P("ולמטה מקבוע אי אפשר, כי צריך לפחות לכתוב את האיבר. לכן במקרה הטוב זה בדיוק תטא של אחת."),
    P("התשובה: הטענה **נכונה**.", do=show("x-v")),
    P("המלכודת: לענות לוג $n$ כי \"הכנסה לערימה היא לוגריתמית\". זה המקרה הגרוע, לא הטוב.",
      say="המלכודת: לענות לוג אֶן, כי הכנסה לערימה היא לוגריתמית. זה המקרה הגרוע, לא הטוב.",
      do=show("x-t"), hold=0.5),
], stage=f'<div class="stack">{EXX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "הכנסת $20$: השוואה אחת, $0$ החלפות")
         + st.card("x-c2", "rule", "🔑 איבר גדול מאביו: עבודה קבועה, לכל $n$")
         + '<div id="x-v" class="verdict ok h">נכון ✓</div>'
         + st.card("x-t", "trap", "⚠️ $\\Theta(\\log n)$ הוא המקרה הגרוע"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מכניסים בסוף המערך, ומעלים את האיבר כל עוד הוא קטן מהאב שלו.", do=show("r-1")),
    P("עוצרים ברגע שהאב קטן או שווה, או בשורש.", do=show("r-2")),
    P("מספר ההחלפות הוא לכל היותר הגובה של העץ החדש, ובמקרה הטוב אין אף החלפה.", do=show("r-3")),
    P("ברמה הבאה נעשה את הכיוון ההפוך: נוציא את המינימום. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$O(\\log n)\\ \\text{worst},\\quad \\Theta(1)\\ \\text{best}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בסוף המערך, ואז heapify-up")
         + st.card("r-2", "rule", "🔑 משווים רק לאב, ועוצרים כשהוא $\\le$")
         + st.card("r-3", "trap", "⚠️ מקסימום החלפות: הגובה של העץ <b>החדש</b>"))

VIDEO = Video("P02", "heaps", "הכנסה ו-heapify-up", [title, idea, ex1, ex2, exam, recap], bank={"22S-B-Q1c": None})
