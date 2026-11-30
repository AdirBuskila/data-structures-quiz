# -*- coding: utf-8 -*-
"""P07 · ערימה d-ארית ועובדות מבנה — video script (build: tools/video/vid.py P07).

Source: courses/heaps/C07.js (lesson + goal). Exam anchor: 22B-B-Q2a (a min-heap holding 1..63 in A[1..63]: in which
cells can 62 sit? — exactly the leaves 32..63), which no guided quiz uses. The exam numbers from 1; the video says so.
Worked examples are new: a ternary min-heap of 13 keys (children of 2, parent of 11, height 2 vs 3 for n=14) and the
height/comparison trade-off for n=1000 with d=2 vs d=10. The exam is illustrated on the 15-key analogue (14 in
A[1..15]) and checked exhaustively for 7 keys (6 sits exactly in the leaves 4..7).
Avoided on purpose: every C07 quiz case (parent of 14 for d=3, children of 4 for d=4, height of a 100-key 4-ary heap,
the cost question as asked, min nodes for height 5, where the smallest of a 7-key max-heap can sit).
Every index, height and placement is computed below with the course checker (heaps/heap.py).
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
T = [1, 4, 2, 6, 9, 5, 7, 3, 8, 10, 11, 12, 13]
assert all(T[H.dary_parent(i, 3)] <= T[i] for i in range(1, len(T)))          # a ternary min-heap
assert H.dary_children(2, 3, len(T)) == [7, 8, 9] and H.dary_parent(11, 3) == 3
assert H.dary_children(0, 3) == [1, 2, 3]
assert H.dary_height(13, 3) == 2 and H.dary_height(14, 3) == 3 and 1 + 3 + 9 == 13
assert H.dary_height(1000, 2) == 9 and H.dary_height(1000, 10) == 3
UP = {2: 9, 10: 3}
DOWN = {2: 2 * 9, 10: 10 * 3}
assert DOWN == {2: 18, 10: 30}

# exam 22B-B-Q2a
Q = BANK["22B-B-Q2a"]
assert "62" in Q["question"] and "63" in Q["question"]
n = 63
INTERNAL = [i for i in range(1, n + 1) if 2 * i <= n]                         # 1-based
assert INTERNAL == list(range(1, 32)) and all(2 * i + 1 <= n for i in INTERNAL)  # every internal node has 2 children
assert sum(1 for v in range(1, n + 1) if v > 62) == 1                          # only 63 is larger than 62
for leaf in range(32, 64):                                                     # every leaf is possible: a witness
    other = 63 if leaf != 63 else 62
    a = [0] * (n + 1)
    a[leaf], a[other] = 62, 63
    rest = iter(range(1, 62))
    for i in range(1, n + 1):
        if i not in (leaf, other):
            a[i] = next(rest)
    assert H.is_heap(a[1:]) and sorted(a[1:]) == list(range(1, 64))
CELLS7 = set()
for p in itertools.permutations(range(1, 8)):                                  # 7 keys, exhaustive
    if H.is_heap(list(p)):
        CELLS7.add(p.index(6) + 1)
assert CELLS7 == {4, 5, 6, 7}
A15 = list(range(1, 16))                                                       # 15 keys: 14 sits in a leaf
W15 = A15[:]
W15[13], W15[8] = W15[8], W15[13]                                              # 14 in A[9] (1-based), 9 in A[14]
assert H.is_heap(W15) and W15.index(14) + 1 == 9
BAD15 = A15[:]
BAD15[3], BAD15[13] = 14, 4                                                    # 14 in internal A[4]
assert not H.is_heap(BAD15)

KT = dict(idx=True, d=3, gap=130, w=980, r=28, fs=26, cell=56)
FT = [w.S(T, cap="ערימה טרינרית, $13$ איברים"),
      w.S(T, {0: "new", 1: "cmp", 2: "cmp", 3: "cmp"}, "הבנים של $0$: $1,2,3$"),
      w.S(T, {2: "new", 7: "cmp", 8: "cmp", 9: "cmp"}, "הבנים של $2$: $7,8,9$"),
      w.S(T, {11: "new", 3: "ok"}, "האב של $11$: $3$")]
EX1 = w.frames("a", FT, 520, **KT)
K15 = dict(idx=True, base=1, gap=100, w=900, r=27, fs=24, cell=52)
FX = [w.S(BAD15, {3: "bad", 7: "bad", 8: "bad"}, "$14$ בצומת פנימי: צריך שני בנים גדולים ממנו"),
      w.S(W15, {8: "ok"}, "$14$ בעלה: ערימה תקינה"),
      w.S(A15, {i: "ok" for i in range(7, 15)}, "העלים: $8..15$")]
EXX = w.frames("x", FX, 560, **K15)
EXY = w.frames("y", FX[1:], 560, **K15)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכליל את הערימה: לכל צומת יכולים להיות $d$ בנים, ולא רק שניים.",
      say="בסרטון הזה נכליל את הערימה: לכל צומת יכולים להיות דִּי בנים, ולא רק שניים."),
    P("נחשב אינדקסים וגובה, ונראה מה עולה יותר ומה פחות כש-$d$ גדל.",
      say="נחשב אינדקסים וגובה, ונראה מה עולה יותר ומה פחות כשדִּי גדל."),
    P("ובסוף שאלה ממבחן: איפה בערימה יכול לשבת מפתח מסוים.", hold=0.4),
], stage='<div class="kicker">P07 · ערימות</div><h1>ערימה $d$-ארית ועובדות מבנה</h1>'
         '<p>אותו מערך, רמה אחרי רמה, עם עד $d$ בנים לכל צומת. ומי יכול לשבת איפה.</p>', layout="title")

idea = Scene("idea", "עד d בנים", [
    P("בערימה $d$-ארית לכל צומת עד $d$ בנים. עם $d$ שווה שתיים זו הערימה הרגילה.",
      say="בערימה דִּי ארית לכל צומת עד דִּי בנים. עם דִּי שווה שתיים זו הערימה הרגילה."),
    P("היא עדיין עץ כמעט שלם, ונשמרת במערך מאינדקס אפס, רמה אחרי רמה.", do=show("i-c1")),
    P("הבנים של $i$ הם $d$ כפול $i$ ועוד אחת, ועוד שתיים, וכך הלאה עד $d$ כפול $i$ ועוד $d$.",
      say="הבנים של אַיי הם דִּי כפול אַיי ועוד אחת, ועוד שתיים, וכך הלאה עד דִּי כפול אַיי ועוד דִּי.",
      do=show("i-c2")),
    P("והאב: $i$ פחות אחת, חלקי $d$, מעוגל למטה.", do=show("i-c3"),
      say="והאב: אַיי פחות אחת, חלקי דִּי, מעוגל למטה."),
    P("בדיקת שפיות: עם $d=2$ חוזרים לנוסחאות שאנחנו מכירים.", do=show("i-r"),
      say="בדיקת שפיות: עם דִּי שווה שתיים חוזרים לנוסחאות שאנחנו מכירים.", hold=0.4),
], stage='<div class="stack"><div class="bigmath">$d\\,i+1,\\ \\dots,\\ d\\,i+d$</div>'
         '<div class="bigmath">$\\left\\lfloor \\frac{i-1}{d}\\right\\rfloor$</div></div>',
   panel=st.card("i-c1", "ex", "מערך מאינדקס $0$, רמה אחרי רמה")
         + st.card("i-c2", "rule", "🔑 בנים: $d\\,i+1..d\\,i+d$")
         + st.card("i-c3", "rule", "🔑 אב: $\\lfloor (i-1)/d\\rfloor$")
         + st.card("i-r", "ex", "$d=2$: $2i+1,2i+2$ ו-$\\lfloor (i-1)/2\\rfloor$"))

ex1 = Scene("ex1", "ערימה טרינרית", [
    P("זו ערימת מינימום טרינרית, עם שלושה עשר איברים. לכל צומת עד שלושה בנים.", do=w.go("a", 0)),
    P("הבנים של השורש: שלוש כפול אפס ועוד אחת, שתיים, ושלוש. כלומר אחת, שתיים ושלוש.", do=w.go("a", 1)),
    P("הבנים של אינדקס $2$: שלוש כפול שתיים ועוד אחת, זה שבע, ואחריו שמונה ותשע.", do=w.go("a", 2)),
    P("והאב של אינדקס $11$: עשר חלקי שלוש זה שלוש ושליש, ומעגלים לשלוש.", do=w.go("a", 3)),
    P("ובדיקה הפוכה: הבנים של שלוש הם עשר, אחת עשרה ושתים עשרה. אחת עשרה ביניהם.", do=show("a-c1")),
    P("והגובה: אחת ועוד שלוש ועוד תשע זה שלושה עשר. שלוש רמות מלאות, גובה שתיים.", do=show("a-c2")),
    P("איבר אחד נוסף כבר פותח רמה חדשה: עם ארבעה עשר איברים הגובה שלוש.", do=show("a-t"), hold=0.4),
], stage=f'<div class="stack">{EX1}</div>',
   panel=st.card("a-c1", "ex", "בדיקה: הבנים של $3$ הם $10,11,12$")
         + st.card("a-c2", "rule", "🔑 $1+3+9=13$: גובה $2$")
         + st.card("a-t", "trap", "⚠️ $n=14$: גובה $3$"))

TAB = ('<table class="delta" dir="ltr" style="font-size:32px"><thead><tr><th>$n=1000$</th><th>$d=2$</th>'
       '<th>$d=10$</th></tr></thead><tbody>'
       f'<tr><th>גובה</th><td>${UP[2]}$</td><td>${UP[10]}$</td></tr>'
       f'<tr><th>למעלה: השוואה לרמה</th><td>${UP[2]}$</td><td>${UP[10]}$</td></tr>'
       f'<tr><th>למטה: $d$ לרמה</th><td>${DOWN[2]}$</td><td>${DOWN[10]}$</td></tr></tbody></table>')
ex2 = Scene("ex2", "מה משתנה כש-d גדל", [
    P("למה בכלל לקחת $d$ גדול? כי העץ נהיה נמוך יותר.", say="למה בכלל לקחת דִּי גדול? כי העץ נהיה נמוך יותר."),
    P("עם אלף איברים: ערימה בינארית בגובה תשע. ערימה עם עשרה בנים לכל צומת, בגובה שלוש בלבד.",
      do=show("b-tab")),
    P("בעלייה, כמו בהכנסה, משווים רק לאב, השוואה אחת לכל רמה. אז עץ נמוך עדיף: שלוש מול תשע.",
      do=show("b-c1")),
    P("אבל בירידה, כמו בהוצאה, צריך למצוא את הבן הקטן מבין $d$ בנים. זה בערך $d$ השוואות לכל רמה.",
      say="אבל בירידה, כמו בהוצאה, צריך למצוא את הבן הקטן מבין דִּי בנים. זה בערך דִּי השוואות לכל רמה.",
      do=show("b-c2")),
    P("ואז עשר השוואות כפול שלוש רמות זה שלושים, מול שמונה עשרה בערימה הבינארית.", do=show("b-t")),
    P("אז $d$ גדול מקצר את העלייה ומאט את הירידה. בוחרים לפי הפעולה הנפוצה.",
      say="אז דִּי גדול מקצר את העלייה ומאט את הירידה. בוחרים לפי הפעולה הנפוצה.", hold=0.4),
], stage=f'<div class="stack"><div id="b-tab" class="h">{TAB}</div></div>',
   panel=st.card("b-c1", "rule", "🔑 עלייה: השוואה אחת לרמה")
         + st.card("b-c2", "rule", "🔑 ירידה: הבן הקטן מבין $d$")
         + st.card("b-t", "trap", "⚠️ עץ נמוך לא תמיד מהיר יותר"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>ערימת <b>מינימום</b> מכילה את $1..63$, כל אחד פעם '
        'אחת, במערך $A[1..63]$. באילו תאים יכול להופיע הערך $62$?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: ערימת מינימום עם המספרים מאחת עד שישים ושלוש, במערך שממוספר **מאחת**."),
    P("באילו תאים יכול לשבת שישים ושתיים, השני הכי גדול?"),
    P("שישים ושלוש זה שתיים בחזקת שש פחות אחת: עץ שלם. לכל צומת פנימי יש **שני** בנים.", do=show("x-c1")),
    P("בערימת מינימום שני הבנים גדולים מהאב. אילו שישים ושתיים היה בצומת פנימי, היו לו שני בנים גדולים ממנו.",
      do=w.go("x", 0)),
    P("אבל יש רק מספר אחד גדול משישים ושתיים: שישים ושלוש. אז זה בלתי אפשרי.", do=show("x-c2")),
    P("כאן רואים את זה בקטן, עם חמישה עשר איברים: ארבע עשרה בצומת פנימי שובר את הערימה."),
], stage=f'<div class="stack">{EXX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "$63=2^6-1$: לכל פנימי שני בנים")
         + st.card("x-c2", "rule", "🔑 רק $63$ גדול מ-$62$: לא בצומת פנימי"))

exam2 = Scene("exam2", "שאלה ממבחן: העלים", [
    P("ובעלה? שמים את שישים ושתיים בעלה שבוחרים, את שישים ושלוש בעלה אחר, ואת השאר בסדר עולה.",
      do=show("x-c3")),
    P("כל אב מקבל מספר קטן מבניו, אז זו ערימה תקינה. וזה עובד לכל עלה.", do=w.go("y", 1)),
    P("והעלים בעץ של שישים ושלוש, במספור מאחת, הם התאים שלושים ושתיים עד שישים ושלוש.", do=show("x-r")),
    P("המלכודת: לחשוב ששישים ושתיים חייב להיות בתא שישים ושתיים או שישים ושלוש. ערימה לא ממוינת.",
      do=show("x-t")),
    P("בדקנו את כל הבנייה בסימולציה, ובקטן, עם שבעה איברים, את כל חמשת אלפים ארבעים הסידורים.", hold=0.5),
], stage=f'<div class="stack">{EXY}</div>',
   panel=st.card("x-c3", "ex", "בכל עלה: $62$ שם, $63$ בעלה אחר, השאר עולה")
         + st.card("x-r", "rule", "🔑 התאים $32$ עד $63$, כל העלים")
         + st.card("x-t", "trap", "⚠️ לא רק התאים האחרונים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בערימה $d$-ארית הבנים של $i$ הם $d$ כפול $i$ ועוד אחת עד $d$, והאב מחלקים ב-$d$.",
      say="לסיכום: בערימה דִּי ארית הבנים של אַיי הם דִּי כפול אַיי ועוד אחת עד דִּי, והאב מחלקים בדִּי.",
      do=show("r-1")),
    P("$d$ גדול: עץ נמוך, עלייה זולה, וירידה יקרה.", say="דִּי גדול: עץ נמוך, עלייה זולה, וירידה יקרה.",
      do=show("r-2")),
    P("ומפתח שצריך שני בנים גדולים ממנו, ואין כאלה, חייב לשבת בעלה.", do=show("r-3")),
    P("ברמה הבאה נשאל כמה מהר ערימה יכולה להיות בכלל. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$\\lfloor (i-1)/d\\rfloor$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בנים $d\\,i+1..d\\,i+d$ · אב $\\lfloor (i-1)/d\\rfloor$")
         + st.card("r-2", "rule", "🔑 $d$ גדול: עלייה זולה, ירידה יקרה")
         + st.card("r-3", "trap", "⚠️ פנימי צריך בנים גדולים ממנו"))

VIDEO = Video("P07", "heaps", "ערימה d-ארית ועובדות מבנה", [title, idea, ex1, ex2, exam, exam2, recap],
              bank={"22B-B-Q2a": None})
