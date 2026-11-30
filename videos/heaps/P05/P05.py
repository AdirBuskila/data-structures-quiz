# -*- coding: utf-8 -*-
"""P05 · שינוי מפתח ומחיקה מאינדקס — video script (build: tools/video/vid.py P05).

Source: courses/heaps/C05.js (lesson + goal). Exam anchor: 19B-B-Q4a (true/false: in a min-heap of n=2^m keys,
changing A[2^r] needs max{r, m-r} swaps — true as the worst case; the bank's note says the same), which no guided
quiz uses. The exam numbers the array from 1, as the official solution does; the video says so.
Worked examples are new: in [3,7,5,9,8,10,6,12,11,15] decrease A[8]=11 to 4 (up, 2 swaps) and increase the root to 13
(down, 2 swaps); in [1,9,2,10,11,3,4,12,13,14,15,5] Delete(4) (the last element 5 goes UP) and Delete(2) (5 goes
DOWN). Exam illustration: m=4, A[k]=10k (1-based), change A[2] to 999 (3 = m-r swaps), to 5 (1 = r swap), to 15 (0).
Avoided on purpose: every C05 quiz case ([2,5,3,8,6,7,9,10] decrease, [2,5,3,8,6,7,9] increase the root,
[1,8,2,9,10,3,4] delete index 3, the up-and-down question as asked, search by value, n=15 leaf decrease).
Every array and swap count is computed below with the course checker (heaps/heap.py via w_heaps).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
K = [3, 7, 5, 9, 8, 10, 6, 12, 11, 15]
SA, RA = w.steps_change(K, 8, 4)
assert RA.a == [3, 4, 5, 7, 8, 10, 6, 12, 9, 15] and RA.swaps == 2
SB, RB = w.steps_change(K, 0, 13)
assert RB.a == [5, 7, 6, 9, 8, 10, 13, 12, 11, 15] and RB.swaps == 2
D = [1, 9, 2, 10, 11, 3, 4, 12, 13, 14, 15, 5]
SC, RC = w.steps_delete(D, 4)
assert RC.a == [1, 5, 2, 10, 9, 3, 4, 12, 13, 14, 15] and RC.swaps == 1 and RC.log[0][1] == (4, 1)  # up
only_down = list(D[:-1])
only_down[4] = 5
assert not H.is_heap(only_down)                                              # forgetting "up" breaks the heap
SD, RD = w.steps_delete(D, 2)
assert RD.a == [1, 9, 3, 10, 11, 5, 4, 12, 13, 14, 15] and RD.swaps == 1 and RD.log[0][1] == (2, 5)  # down

# exam 19B-B-Q4a: brute force the claim for small m (1-based index 2^r is 0-based 2^r - 1)
Q = BANK["19B-B-Q4a"]
assert Q["verdict"] is True and "max" in Q["question"]
for m in range(1, 6):
    n = 2 ** m
    base = [10 * k for k in range(1, n + 1)]
    for r in range(0, m + 1):
        i = 2 ** r - 1
        worst = 0
        for v in [-1, 5, 15, 10 * n + 999] + [10 * k + 5 for k in range(n)]:
            h = H.Heap(list(base))
            h.change_key(i, v)
            assert h.is_heap() and h.swaps <= max(r, m - r)
            worst = max(worst, h.swaps)
        assert worst == max(r, m - r), (m, r)                                 # reached by an extreme new key
A16 = [10 * k for k in range(1, 17)]
SX1, RX1 = w.steps_change(A16, 1, 999)
assert RX1.swaps == 3 == 4 - 1
SX2, RX2 = w.steps_change(A16, 1, 5)
assert RX2.swaps == 1
SX3, RX3 = w.steps_change(A16, 1, 15)
assert RX3.swaps == 0                                                        # a small change: no swap at all

KW = dict(idx=True, gap=96, w=860)
FA = [w.S(K, cap="הערימה")] + SA[0:]
FA[1]["cap"] = "$A[8]$ יורד מ-$11$ ל-$4$"
FA[2]["cap"] = "$4<9$: מחליפים"
FA[3]["cap"] = "$4<7$: מחליפים. $3\\le 4$: עוצרים"
FB = SB
FB[0]["cap"] = "השורש עולה מ-$3$ ל-$13$"
FB[1]["cap"] = "הבן הקטן $5$: מחליפים"
FB[2]["cap"] = "הבן הקטן $6$: מחליפים. עלה"
EX1 = w.frames("a", FA, 570, **KW)
EX1b = w.frames("b", [w.S(K, cap="שוב הערימה המקורית")] + FB, 570, **KW)
FC = SC + [w.S(only_down, {4: "bad", 1: "bad"}, "רק heapify-down: $5$ נשאר מתחת ל-$9$")]
FC[0]["cap"] = "מוחקים את אינדקס $4$ (הערך $11$)"
FC[1]["cap"] = "האחרון, $5$, תופס את מקומו"
FC[2]["cap"] = "$5<9$: עולה"
FC = [FC[0], FC[1], FC[3], FC[2]]
FD = SD
FD[0]["cap"] = "מוחקים את אינדקס $2$ (הערך $2$)"
FD[1]["cap"] = "$5$ תופס את מקומו. האב $1$ קטן ממנו"
FD[2]["cap"] = "הבן הקטן $3$: $5$ יורד"
EX2 = w.frames("c", FC + FD, 570, **KW)
KX = dict(idx=True, base=1, gap=84, w=900, r=26, fs=22, cell=50)
FX = [w.S(A16, {1: "new"}, "$n=16=2^4$, ממוספר מ-$1$. התא $A[2]$"),
      w.S(A16, {1: "new", 3: "cmp", 7: "cmp", 15: "cmp"}, "מתחתיו המסלול $2,4,8,16$: עד $3$ רמות"),
      w.S(RX1.a, {i: "swap" for i in (1, 3, 7, 15)}, "$A[2]=999$: יורד $3$ רמות"),
      w.S(RX2.a, {0: "swap", 1: "swap"}, "$A[2]=5$: עולה רמה אחת"),
      w.S(RX3.a, {1: "ok"}, "$A[2]=15$: אין אף החלפה")]
EXX = w.frames("x", FX, 590, **KX)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשנה ערך בתוך ערימה, ונמחק איבר מאמצע המערך."),
    P("נראה מתי מתקנים כלפי מעלה, מתי כלפי מטה, ולמה במחיקה מריצים את שניהם."),
    P("ובסוף נכריע בטענה ממבחן על מספר ההחלפות.", hold=0.4),
], stage='<div class="kicker">P05 · ערימות</div><h1>שינוי מפתח ומחיקה מאינדקס</h1>'
         '<p>קטן? עולה. גדל? יורד. ובמחיקה, האחרון תופס את המקום ובודקים את שני הכיוונים.</p>', layout="title")

idea = Scene("idea", "שינוי מפתח", [
    P("נניח שאנחנו יודעים את האינדקס $i$ של איבר, ומשנים את הערך שלו. מה יכול להישבר?",
      say="נניח שאנחנו יודעים את האינדקס אַיי של איבר, ומשנים את הערך שלו. מה יכול להישבר?"),
    P("בערימת מינימום: אם הערך **קטן**, הוא אולי קטן מהאב שלו. אז מריצים heapify-up.", do=show("i-c1")),
    P("ואם הערך **גדל**, הוא אולי גדול מהבנים שלו. אז מריצים heapify-down.", do=show("i-c2")),
    P("בערימת מקסימום הכול הפוך: הגדלה עולה, והקטנה יורדת.", do=show("i-c3")),
    P("בכל מקרה זה לכל היותר גובה העץ, כלומר $O(\\log n)$.",
      say="בכל מקרה זה לכל היותר גובה העץ, כלומר אוֹ של לוג אֶן.", do=show("i-r")),
    P("וזהירות: צריך לדעת את האינדקס. חיפוש ערך בערימה עובר על כל המערך.", do=show("i-t"), hold=0.4),
], stage='<div class="stack"><div class="bigmath">$A[i]\\downarrow\\ \\Rightarrow\\ \\text{up}(i)$</div>'
         '<div class="bigmath">$A[i]\\uparrow\\ \\Rightarrow\\ \\text{down}(i)$</div></div>',
   panel=st.card("i-c1", "rule", "🔑 מינימום, הערך קטן: heapify-up")
         + st.card("i-c2", "rule", "🔑 מינימום, הערך גדל: heapify-down")
         + st.card("i-c3", "ex", "במקסימום: הפוך")
         + st.card("i-r", "rule", "🔑 עלות: גובה העץ")
         + st.card("i-t", "trap", "⚠️ בלי אינדקס, מציאת הערך היא סריקה"))

ex1 = Scene("ex1", "הקטנה והגדלה", [
    P("ערימת מינימום עם עשרה איברים. נקטין את $A[8]$, שהוא אחת עשרה, לארבע.", do=w.go("a", 0),
      say="ערימת מינימום עם עשרה איברים. נקטין את אֵיי במקום שמונה, שהוא אחת עשרה, לארבע."),
    P("ארבע במקום אחת עשרה. הבנים שלו, אם היו, גדולים ממנו בטוח. רק מול האב אולי יש בעיה.",
      do=w.go("a", 1)),
    P("האב הוא תשע. ארבע קטן, אז מחליפים ועולים.", do=w.go("a", 2)),
    P("האב הבא הוא שבע: מחליפים שוב. ואז השורש שלוש, קטן מארבע, ועוצרים.", do=w.go("a", 3) + show("a-c1")),
    P("עכשיו נחזור לערימה המקורית, ונגדיל דווקא את השורש, משלוש לשלוש עשרה.", do=show("b-f-0")),
    P("שלוש עשרה גדול מהבנים. יורדים עם הבן הקטן: חמש.", do=w.go("b", 1) + w.go("b", 2)),
    P("והבנים החדשים עשר ושש. הקטן שש, מחליפים. עכשיו הוא עלה.", do=w.go("b", 3) + show("a-c2")),
    P("הקטנה עלתה, והגדלה ירדה. ומי שמתקן לכיוון הלא נכון, לא מזיז כלום ומשאיר הפרה.", do=show("a-t"),
      hold=0.4),
], stage=f'<div class="stack" style="position:relative">{EX1}</div>',
   panel=st.card("a-c1", "ex", "$11\\to4$: עלה, שתי החלפות")
         + st.card("a-c2", "ex", "$3\\to13$: ירד, שתי החלפות")
         + st.card("a-t", "trap", "⚠️ הכיוון נקבע לפי הקטנה או הגדלה"))
# the root-increase frames share the spot of the first example: hide the first example when they start
ex1.stage = f'<div class="stack"><div class="hp-frames" style="height:570px"><div class="hp-frame">{EX1}</div>' \
            f'<div class="hp-frame">{EX1b}</div></div></div>'
ex1.phrases[4].do = hide("a-f-3") + show("b-f-0")

ex2 = Scene("ex2", "מחיקה מאינדקס", [
    P("עכשיו מחיקה של איבר מאינדקס $i$, לא דווקא מהשורש.", do=w.go("c", 0),
      say="עכשיו מחיקה של איבר מאינדקס אַיי, לא דווקא מהשורש."),
    P("כמו בהוצאת מינימום: האיבר האחרון תופס את מקומו, והמערך מתקצר באחד.", do=show("c-c1")),
    P("נמחק את אינדקס $4$, הערך אחת עשרה. האחרון הוא חמש, והוא נכנס לאינדקס $4$.", do=w.go("c", 1)),
    P("מי שמריץ רק heapify-down, כמו בהוצאה, רואה שחמש קטן מהבנים ועוצר.", do=w.go("c", 2)),
    P("אבל חמש קטן מהאב שלו, תשע. זו הפרה! חמש הגיע מענף אחר של העץ.", do=show("c-t")),
    P("הפעם הוא צריך לעלות: מחליפים עם תשע, והערימה תקינה.", do=w.go("c", 3)),
    P("ועכשיו מחיקה אחרת מאותה ערימה: אינדקס $2$, הערך שתיים.", do=w.go("c", 4)),
    P("שוב חמש תופס את המקום. מול האב אחת הוא בסדר, אבל הוא גדול מהבן שלוש: הפעם הוא יורד.",
      do=w.go("c", 5) + w.go("c", 6)),
    P("אז במחיקה מריצים גם heapify-up וגם heapify-down. לכל היותר אחד מהם באמת יזיז את האיבר.",
      do=show("c-r"), hold=0.4),
], stage=f'<div class="stack">{EX2}</div>',
   panel=st.card("c-c1", "rule", "🔑 האחרון תופס את מקום $i$")
         + st.card("c-t", "trap", "⚠️ רק down לא מספיק: $5$ מתחת ל-$9$")
         + st.card("c-r", "rule", "🔑 מריצים up וגם down, לכל היותר אחד פועל"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>$A$ ערימת מינימום עם $n=2^m$ מספרים. אחרי שינוי '
        'המפתח $A[2^r]$ ($0\\le r\\le m$) נדרשות $\\max\\{r,m-r\\}$ החלפות כדי לתקן. נכון או לא נכון?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("טענה ממבחן: בערימה עם שתיים בחזקת אֶם איברים, משנים את המפתח בתא שתיים בחזקת אָר."),
    P("הטענה: התיקון דורש מקסימום של אָר, ושל אֶם פחות אָר, החלפות. נכון או לא?"),
    P("שימו לב: כאן המערך ממוספר מאחת, כמו בפתרון הרשמי. ניקח $m=4$, כלומר שש עשרה איברים.",
      say="שימו לב: כאן המערך ממוספר מאחת, כמו בפתרון הרשמי. ניקח אֶם שווה ארבע, כלומר שש עשרה איברים.",
      do=w.go("x", 0)),
    P("במספור מאחת, התא שתיים בחזקת אָר הוא הקצה השמאלי של רמה אָר. כאן $r=1$, התא $A[2]$.",
      say="במספור מאחת, התא שתיים בחזקת אָר הוא הקצה השמאלי של רמה אָר. כאן אָר שווה אחת, התא אֵיי במקום שתיים."),
    P("אם הערך קטן, הוא עולה, לכל היותר אָר רמות, עד השורש.", do=show("x-c1")),
    P("ואם הערך גדל, הוא יורד. מתחתיו המסלול השמאלי, ארבע, שמונה, שש עשרה: אֶם פחות אָר רמות.",
      do=w.go("x", 1) + show("x-c2")),
    P("נבדוק: נשנה את $A[2]$ לתשע מאות תשעים ותשע. הוא יורד שלוש רמות, בדיוק אֶם פחות אָר.",
      say="נבדוק: נשנה את אֵיי במקום שתיים לתשע מאות תשעים ותשע. הוא יורד שלוש רמות, בדיוק אֶם פחות אָר.",
      do=w.go("x", 2)),
    P("לחמש: הוא עולה רמה אחת, וזה אָר. והוא אף פעם לא זז גם למעלה וגם למטה.", do=w.go("x", 3)),
    P("אז הטענה נכונה, כחסם למקרה הגרוע.", do=show("x-v")),
    P("אבל המלכודת: זה לא מספר מדויק. שינוי לחמש עשרה לא מזיז כלום, אפס החלפות.", do=w.go("x", 4) + show("x-t")),
    P("בדקנו בסימולציה לכל אֶם עד חמש ולכל אָר: הגרוע ביותר יוצא בדיוק המקסימום של השניים.", hold=0.5),
], stage=f'<div class="stack">{EXX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "קטן: עולה, עד $r$ רמות")
         + st.card("x-c2", "ex", "גדל: יורד, עד $m-r$ רמות")
         + '<div id="x-v" class="verdict ok h">נכון, כחסם עליון ✓</div>'
         + st.card("x-t", "trap", "⚠️ שינוי קטן: אפילו $0$ החלפות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בערימת מינימום, הקטנת מפתח עולה, והגדלת מפתח יורדת.", do=show("r-1")),
    P("במחיקה מאינדקס, האחרון תופס את המקום, ומריצים את שני הכיוונים.", do=show("r-2")),
    P("ומספר ההחלפות חסום בגובה: עד השורש למעלה, או עד העלה למטה.", do=show("r-3")),
    P("ברמה הבאה נמיין מערך בעזרת ערימה. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$\\text{Delete}(i):\\ A[i]\\leftarrow A[n-1]$</div></div>',
   panel=st.card("r-1", "rule", "🔑 קטן: up · גדל: down")
         + st.card("r-2", "rule", "🔑 Delete: האחרון למקום, up וגם down")
         + st.card("r-3", "trap", "⚠️ חסם על ההחלפות, לא מספר מדויק"))

VIDEO = Video("P05", "heaps", "שינוי מפתח ומחיקה מאינדקס", [title, idea, ex1, ex2, exam, recap],
              bank={"19B-B-Q4a": None})
