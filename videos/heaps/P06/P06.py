# -*- coding: utf-8 -*-
"""P06 · Heapsort ויישומי תור עדיפויות — video script (build: tools/video/vid.py P06).

Source: courses/heaps/C06.js (lesson + goal). Exam anchor: 22S-C-Q4a (report all keys > x of a max-heap in O(m),
m = number of keys reported), which no guided quiz uses. The video runs it on its own max-heap
[40,31,35,20,28,12,33,8,15,26,3,10] with x=25 (not the bank's step example [50,40,30,20,10,25,5], x=35).
Worked example is new: heapsort of [6,2,9,4,7,1,5] (build-max-heap [9,7,6,4,2,1,5], then all six rounds).
Avoided on purpose: every C06 quiz case ([4,10,3,5,1,8] build / one round / three rounds, the time-and-memory
question as asked, merging k sorted arrays, the k smallest); the video does not state heapsort's total running time.
Every array and count is computed below with the course checker (heaps/heap.py via w_heaps).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
IN = [6, 2, 9, 4, 7, 1, 5]
BUILT, ROUNDS = w.heapsort_rounds(IN)
assert BUILT == [9, 7, 6, 4, 2, 1, 5] and H.is_heap(BUILT, mx=True)
assert [a for a, _ in ROUNDS] == [[7, 5, 6, 4, 2, 1, 9], [6, 5, 1, 4, 2, 7, 9], [5, 4, 1, 2, 6, 7, 9],
                                  [4, 2, 1, 5, 6, 7, 9], [2, 1, 4, 5, 6, 7, 9], [1, 2, 4, 5, 6, 7, 9]]
for a, size in ROUNDS:
    assert H.is_heap(a[:size], mx=True) and a[size:] == sorted(IN)[size:]   # heap part + sorted tail
assert len(ROUNDS) == len(IN) - 1
SB, RB, PB = w.steps_build(IN, mx=True)
assert RB.a == BUILT

# exam 22S-C-Q4a
Q = BANK["22S-C-Q4a"]
assert "O(m)" in Q["question"] and Q["kind"] == "algorithm"
M = [40, 31, 35, 20, 28, 12, 33, 8, 15, 26, 3, 10]
X = 25
assert H.is_heap(M, mx=True)
VIS, OUT = [], []


def visit(i):
    if i >= len(M):
        return
    VIS.append(i)
    if M[i] <= X:
        return
    OUT.append(M[i])
    visit(2 * i + 1)
    visit(2 * i + 2)


visit(0)
assert sorted(OUT) == sorted(v for v in M if v > X) and len(OUT) == 6            # exactly the keys > 25
STOP = [i for i in VIS if M[i] <= X]
assert STOP == [3, 10, 5] and len(VIS) == 9 <= 2 * len(OUT) + 1                 # 9 visits, bound 2m+1 = 13
assert all(M[(i - 1) // 2] > X for i in STOP)                                    # every stop is a child of a reported key

KW = dict(idx=True, gap=100, w=760)
FA = [w.S(IN, cap="הקלט"), w.S(BUILT, {i: "ok" for i in range(7)}, "אחרי build-max-heap")]
EX1 = w.frames("a", FA, 520, **KW)
FB = [w.S(BUILT, {0: "new", 6: "new"}, "הערימה: $7$ תאים. השורש $9$ יתחלף עם האחרון")]
for k, (a, size) in enumerate(ROUNDS):
    hl = {0: "new", size - 1: "new"} if size > 1 else {}
    cap = f"סיבוב ${k + 1}$: ערימה של ${size}$ תאים" if size > 1 else "ממוין!"
    FB.append(w.S(a, hl, cap, size=size))
FB[-1]["hl"] = {i: "ok" for i in range(7)}
EX2 = w.frames("b", FB, 520, **KW)
FX = [w.S(M, cap=f"ערימת מקסימום, $x={X}$"),
      w.S(M, {i: ("ok" if M[i] > X else "bad") for i in VIS}, "ירוק: מוחזר · אדום: עוצרים · השאר: לא נוגעים")]
EXX = w.frames("x", FX, 540, idx=True, gap=100, w=860)
EXY = w.frames("y", FX[1:], 540, idx=True, gap=100, w=860)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמיין מערך בעזרת ערימה, בתוך המערך עצמו."),
    P("נריץ heapsort סיבוב אחרי סיבוב, ואחר כך נשתמש בתכונת הערימה כדי לשלוף רק את מה שצריך."),
    P("ובסוף אלגוריתם ממבחן, שרץ בזמן שתלוי בגודל הפלט בלבד.", hold=0.4),
], stage='<div class="kicker">P06 · ערימות</div><h1>Heapsort ויישומי תור עדיפויות</h1>'
         '<p>ערימת מקסימום, המקסימום לסוף, מקטינים ומתקנים. ותכונת הערימה כגזם לחיפוש.</p>', layout="title")

CODE = ('<div id="i-code" class="card ex h" style="direction:ltr;text-align:left;font-family:Consolas,monospace;'
        'font-size:27px;white-space:pre;line-height:1.5">heapsort(A):\n  build_max_heap(A)\n'
        '  for end from n-1 down to 1:\n    swap(A[0], A[end])\n    down(A, end, 0)    # heap size = end</div>')
idea = Scene("idea", "המקסימום לסוף", [
    P("heapsort ממיין בעזרת ערימת **מקסימום**: כל אב גדול מבניו, והגדול בשורש."),
    P("שלב ראשון: build-max-heap על כל המערך.", do=show("i-code", "i-c1")),
    P("ואז חוזרים שוב ושוב: מחליפים את השורש, המקסימום, עם האיבר האחרון של הערימה.", do=show("i-c2")),
    P("המקסימום נמצא עכשיו במקומו הסופי, בסוף. מקטינים את הערימה באחד, והוא כבר לא חלק ממנה.",
      do=show("i-c3")),
    P("ומריצים heapify-down מהשורש, רק בתוך החלק הקצר.", do=show("i-c4")),
    P("למה מקסימום ולא מינימום? כי הגדול הולך לסוף המערך, ובסוף מקבלים סדר עולה, בלי מערך נוסף.",
      do=show("i-t"), hold=0.4),
], stage=f'<div class="stack">{CODE}</div>',
   panel=st.card("i-c1", "rule", "🔑 שלב 1: build-max-heap")
         + st.card("i-c2", "rule", "🔑 מחליפים שורש עם אחרון")
         + st.card("i-c3", "ex", "הערימה קטנה באחד; הסוף ממוין")
         + st.card("i-c4", "rule", "🔑 heapify-down רק בחלק הקצר")
         + st.card("i-t", "trap", "⚠️ ערימת מקסימום, כדי לקבל סדר עולה במקום"))

ex1 = Scene("ex1", "בניית ערימת מקסימום", [
    P("נמיין את המערך הזה, עם שבעה איברים.", do=w.go("a", 0)),
    P("קודם build-max-heap: הצמתים הפנימיים הם שתיים, אחת ואפס, וכל אחד יורד עם הבן **הגדול**."),
    P("אינדקס $2$: תשע גדול מאחת, ותשע עולה. אינדקס $1$: שבע עולה מעל שתיים.",
      say="אינדקס שתיים: הערך תשע, ותשע הוא הבן הגדול. ואינדקס אחת: שבע עולה מעל שתיים."),
    P("ובשורש, שש יורד מתחת לתשע. התוצאה: ערימת מקסימום, עם תשע בשורש.", do=w.go("a", 1) + show("a-c1")),
    P("שימו לב: ערימת מקסימום עדיין לא ממוינת. שש באינדקס $2$, וחמש מתחתיו בסוף.", do=show("a-t"),
      hold=0.4),
], stage=f'<div class="stack">{EX1}</div>',
   panel=st.card("a-c1", "ex", "$[9,7,6,4,2,1,5]$")
         + st.card("a-t", "trap", "⚠️ ערימה אינה מערך ממוין"))
# exact narration of the build: index 2 holds 9 already? recheck the claim against the checker
assert IN[2] == 9 and IN[5] == 1 and IN[6] == 5 and PB[0] == (2, 0)              # index 2: 9 already above 1 and 5
ex1.phrases[2] = P("אינדקס $2$: תשע כבר גדול משני בניו. אינדקס $1$: שבע גדול משתיים, ועולה.",
                   say="אינדקס שתיים: תשע כבר גדול משני בניו. אינדקס אחת: שבע גדול משתיים, ועולה.")
assert PB[1] == (1, 1) and PB[2][0] == 0

ex2 = Scene("ex2", "הסיבובים", [
    P("עכשיו הסיבובים. תשע מתחלף עם חמש, האחרון.", do=w.go("b", 0)),
    P("תשע בסוף, מחוץ לערימה. חמש בשורש יורד עם הבן הגדול, שבע. סיבוב אחד.", do=w.go("b", 1)),
    P("סיבוב שני: שבע מתחלף עם אחת, ואחת יורד מתחת לשש. עכשיו שבע ותשע בסוף.", do=w.go("b", 2)),
    P("סיבוב שלישי: שש יוצא לסוף, וחמש עולה לשורש.", do=w.go("b", 3)),
    P("וכך הלאה: חמש, אחר כך ארבע, ואחר כך שתיים.", do=w.go("b", 4) + w.go("b", 5)),
    P("אחרי שישה סיבובים נשאר איבר אחד, והוא הכי קטן. המערך ממוין.", do=w.go("b", 6) + show("b-c1")),
    P("הקו הצהוב מפריד בין הערימה לחלק הממוין. אחרי כל סיבוב הוא זז צעד שמאלה.", do=show("b-c2")),
    P("המלכודת: לשכוח להקטין את הערימה. אז heapify-down מחזיר את המקסימום מהסוף פנימה.", do=show("b-t"),
      hold=0.4),
], stage=f'<div class="stack">{EX2}</div>',
   panel=st.card("b-c1", "ex", "$n-1=6$ סיבובים")
         + st.card("b-c2", "rule", "🔑 אחרי $j$ סיבובים, $j$ הגדולים בסוף")
         + st.card("b-t", "trap", "⚠️ heapify-down רק עד הקו"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונה ערימת מקסימום בגודל $n$ ומספר $x$. '
        'כתבו אלגוריתם שמחזיר את האיברים הגדולים מ-$x$ בזמן $O(m)$, כש-$m$ מספר האיברים המוחזרים.</div>')
VCODE = ('<div class="card ex" style="direction:ltr;text-align:left;font-family:Consolas,monospace;font-size:25px;'
         'white-space:pre;line-height:1.45">VISIT(i):\n  if i &gt;= n or A[i] &lt;= x: return\n'
         '  output A[i]\n  VISIT(2i+1);  VISIT(2i+2)</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: בערימת מקסימום, להחזיר את כל האיברים שגדולים מ-$x$, בזמן $O(m)$.",
      say="שאלה ממבחן: בערימת מקסימום, להחזיר את כל האיברים שגדולים מאִקְס, בזמן אוֹ של אֶם."),
    P("ו-$m$ הוא מספר האיברים שמחזירים. כלומר, אסור לעבור על כל המערך.",
      say="ואֶם הוא מספר האיברים שמחזירים. כלומר, אסור לעבור על כל המערך.", do=w.go("x", 0)),
    P("הרעיון: בערימת מקסימום, כל צאצא קטן או שווה לאב שלו.", do=show("x-c1")),
    P("לכן אם צומת קטן או שווה ל-$x$, כל תת העץ שלו קטן או שווה ל-$x$. לא נכנסים אליו.",
      say="לכן אם צומת קטן או שווה לאִקְס, כל תת העץ שלו קטן או שווה לאִקְס. לא נכנסים אליו."),
    P("אז סורקים מהשורש לעומק, ונכנסים רק לצמתים שגדולים מ-$x$.",
      say="אז סורקים מהשורש לעומק, ונכנסים רק לצמתים שגדולים מאִקְס.", do=show("x-code")),
], stage=f'<div class="stack">{EXX}</div>',
   panel=STEM
         + f'<div id="x-code" class="h">{VCODE}</div>'
         + st.card("x-c1", "rule", "🔑 צומת $\\le x$: כל תת העץ $\\le x$"))

exam2 = Scene("exam2", "שאלה ממבחן: הדוגמה והזמן", [
    P("בדוגמה שלנו $x$ הוא עשרים וחמש. מחזירים שישה איברים, ועוצרים בשלושה צמתים: עשרים, שתים עשרה ושלוש.",
      say="בדוגמה שלנו אִקְס הוא עשרים וחמש. מחזירים שישה איברים, ועוצרים בשלושה צמתים: עשרים, שתים עשרה ושלוש.",
      do=[]),
    P("ולשלושת הצמתים התחתונים, שמונה, חמש עשרה ועשר, בכלל לא מגיעים."),
    P("למה זה $O(m)$? כל צומת שמבקרים בו הוא השורש, או בן של צומת שהוחזר.",
      say="למה זה אוֹ של אֶם? כל צומת שמבקרים בו הוא השורש, או בן של צומת שהוחזר.", do=show("x-c2")),
    P("לכל צומת שהוחזר יש עד שני בנים. אז הביקורים הם לכל היותר פעמיים $m$ ועוד אחת.",
      say="לכל צומת שהוחזר יש עד שני בנים. אז הביקורים הם לכל היותר פעמיים אֶם ועוד אחת."),
    P("כאן: תשעה ביקורים, ופעמיים שש ועוד אחת זה שלוש עשרה.", do=show("x-c3")),
    P("והנכונות: לכל איבר גדול מ-$x$ כל האבות שלו גדולים ממנו, ולכן הסריקה מגיעה אליו.",
      say="והנכונות: לכל איבר גדול מאִקְס כל האבות שלו גדולים ממנו, ולכן הסריקה מגיעה אליו."),
    P("המלכודת: לסרוק את כל המערך ולסנן. זה נכון, אבל זה $O(n)$, לא $O(m)$.", do=show("x-t"),
      say="המלכודת: לסרוק את כל המערך ולסנן. זה נכון, אבל זה אוֹ של אֶן, לא אוֹ של אֶם.", hold=0.5),
], stage=f'<div class="stack">{EXY}</div>',
   panel=st.card("x-c2", "rule", "🔑 ביקורים $\\le 2m+1$")
         + st.card("x-c3", "ex", "$m=6$: $9$ ביקורים $\\le 13$")
         + st.card("x-t", "trap", "⚠️ סריקת כל המערך: $O(n)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: heapsort בונה ערימת מקסימום, ומעביר שוב ושוב את המקסימום לסוף.", do=show("r-1")),
    P("אחרי כל החלפה מקטינים את הערימה, ומתקנים רק את החלק הקצר. הכול בתוך המערך.", do=show("r-2")),
    P("ותכונת הערימה היא גזם: צומת קטן מהסף, וכל מה שמתחתיו קטן ממנו.", do=show("r-3")),
    P("ברמה הבאה נעבור לערימות עם יותר משני בנים. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$\\text{swap}(A[0],A[end]),\\ \\text{down}(0)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 build-max-heap, ואז המקסימום לסוף")
         + st.card("r-2", "rule", "🔑 מקטינים את הערימה בכל סיבוב")
         + st.card("r-3", "trap", "⚠️ גוזמים תת עץ שהשורש שלו לא עובר את הסף"))

VIDEO = Video("P06", "heaps", "Heapsort ויישומי תור עדיפויות", [title, idea, ex1, ex2, exam, exam2, recap],
              bank={"22S-C-Q4a": None})
