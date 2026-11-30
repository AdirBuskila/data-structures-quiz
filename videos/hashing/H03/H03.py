# -*- coding: utf-8 -*-
"""H03 · חיפוש ומחיקה עם סימון "נמחק" — video script (build: tools/video/vid.py H03).

Source: courses/hashing/C03.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): linear probing,
m=8, h(k)=k mod 8, keys 14, 22, 6, 30, 7 inserted, then 22 deleted with a marker; count the cells of a search for 7
and of a failed search for 38, and find where 15 goes.
The plan's candidate 19B-B-Q6c was not used: it runs on the quadratic table of 19B-B-c6 (taught only in C04), and
H04 solves parts a and c of that question after quadratic probing is taught.
Worked example (new): m=11, h(k)=k mod 11, keys 23, 34, 12, 4, 45, 9; searches for 45 (5 cells), 56 (6, miss),
15 (3, miss); deleting 34 by emptying the cell vs. with a marker; inserting 67 onto the marker.
Avoided on purpose: every C03 quiz case (the m=10 table 15, 25, 35, 6 with searches for 35 and 45, deleting 25,
inserting 45, alpha=0.3 after a deletion). Every count below comes from the course simulator (sim.Open).
"""
import copy
from vid import P, Scene, Video, show, hide
import stage as st
import w_hashing as w
from hashing import sim

D = w.DEL

# ---------------------------------------------------------------- worked example (m = 11)
M1 = 11
p1 = sim.linear(lambda k: k % M1, M1)
O1, R1 = sim.build(M1, p1, [23, 34, 12, 4, 45, 9])
assert O1.t == [None, 23, 34, 12, 4, 45, None, None, None, 9, None]
assert O1.search(45) == (True, 5) and O1.search(56) == (False, 6) and O1.search(15) == (False, 3)
A = copy.deepcopy(O1)
A.delete(34, mark=False)
assert A.search(45) == (False, 2)                                   # emptying the cell breaks the search for 45
B = copy.deepcopy(O1)
B.delete(34)
assert B.t[2] == sim.DELETED and B.search(45) == (True, 5)          # with the marker: still 5 cells
assert B.insert(67) == (2, 1)                                       # 67 (home 1) reuses the marked cell


def path(o, k):
    """cells a search for k examines (stops at an empty cell or at k; passes over markers)"""
    out = []
    for i in range(o.m):
        c = o.probe(k, i)
        out.append(c)
        if o.t[c] is None or o.t[c] == k:
            break
    return out


assert path(O1, 45) == [1, 2, 3, 4, 5] and path(O1, 56) == [1, 2, 3, 4, 5, 6] and path(O1, 15) == [4, 5, 6]
assert path(A, 45) == [1, 2] and path(B, 45) == [1, 2, 3, 4, 5]

# ---------------------------------------------------------------- exam-style question (m = 8), original
M2 = 8
p2 = sim.linear(lambda k: k % M2, M2)
O2, R2 = sim.build(M2, p2, [14, 22, 6, 30, 7])
assert O2.t == [6, 30, 7, None, None, None, 14, 22]
O2.delete(22)
assert O2.t[7] == sim.DELETED
assert path(O2, 7) == [7, 0, 1, 2] and O2.search(7) == (True, 4)          # (א)
assert path(O2, 38) == [6, 7, 0, 1, 2, 3] and O2.search(38) == (False, 6)  # (ב)
E2 = copy.deepcopy(O2)
assert E2.insert(15) == (7, 0)                                               # (ג) home 7 holds a marker: free
assert sum(1 for x in O2.t if x not in (None, sim.DELETED)) == 4


def tags_for(searches):
    """one tag per examined cell, numbered 1, 2, … in the order of the search: (cell, 's<n>c<j>')"""
    t = {}
    for n, cells in enumerate(searches):
        for j, c in enumerate(cells):
            t[(c, f"s{n}c{j}")] = str(j + 1)
    return t


def look(pfx, n, cells, found=None, stop=None):
    """show the rings and numbers of search n; found: the cell that holds the key (green); stop: an empty cell (red)"""
    acts = []
    for j, c in enumerate(cells):
        acts += show(f"{pfx}-hl-{c}", f"{pfx}-t-{c}-s{n}c{j}")
    if found is not None:
        acts += show(f"{pfx}-ok-{found}")
    if stop is not None:
        acts += show(f"{pfx}-x-{stop}")
    return acts


def unlook(pfx, n, cells, found=None, stop=None):
    acts = []
    for j, c in enumerate(cells):
        acts += hide(f"{pfx}-hl-{c}", f"{pfx}-t-{c}-s{n}c{j}")
    if found is not None:
        acts += hide(f"{pfx}-ok-{found}")
    if stop is not None:
        acts += hide(f"{pfx}-x-{stop}")
    return acts


S1 = [path(O1, 45), path(O1, 56), path(O1, 15), path(A, 45), path(B, 45)]
INIT1 = {i: k for i, k in enumerate(O1.t) if k is not None}
TB1 = w.table("t1", M1, init=INIT1, tags=tags_for(S1[:3]), cw=80)
TB1B = w.table("u1", M1, init=INIT1, cells={2: [34, D, 67]}, tags=tags_for(S1), cw=80)
TBR = w.table("r0", 4, init={0: 23, 1: D, 2: 45}, cw=100)
S2 = [path(O2, 7), path(O2, 38)]
INIT2 = {i: k for i, k in enumerate(O2.t) if k is not None}
TB2 = w.table("t2", M2, init=INIT2, cells={7: [D, 15]}, tags=tags_for(S2), cw=92)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחפש מפתחות בטבלה של כתובת פתוחה, ונספור כמה תאים כל חיפוש בודק."),
    P("ואז נראה למה אסור פשוט לרוקן תא כשמוחקים, ומה עושים במקום.", hold=0.4),
], stage='<div class="kicker">H03 · טבלאות גיבוב</div><h1>חיפוש ומחיקה עם סימון "נמחק"</h1>'
         '<p>לספור תאים בחיפוש מוצלח וכושל, ולהסביר למה מחיקה בכתובת פתוחה חייבת להשאיר סימון.</p>',
   layout="title")

search = Scene("search", "חיפוש", [
    P("לפנינו טבלה בגודל אחת עשרה, בגיבוב לינארי עם $h(k)=k \\bmod 11$. הוכנסו אליה שישה מפתחות.",
      do=show("t1")),
    P("חיפוש הולך בדיוק בסדרת הבדיקות של ההכנסה. בכל תא יש שלוש אפשרויות.", do=show("s-r")),
    P("התא מחזיק את המפתח: מצאנו. התא מחזיק מפתח אחר: ממשיכים. והתא ריק: המפתח לא בטבלה, ועוצרים."),
    P("נחפש את $45$. הבית שלו הוא אחת, ושם יושב $23$. ממשיכים: $34$, $12$, $4$, ורק בתא חמש מוצאים את $45$.",
      do=look("t1", 0, S1[0], found=5)),
    P("חמישה תאים נבדקו, כולל התא שבו מצאנו אותו.", do=show("s-a")),
    P("עכשיו $56$, שלא נמצא בטבלה. גם הבית שלו הוא אחת. עוברים על אחת עד חמש, ובתא שש, הריק, עוצרים.",
      do=unlook("t1", 0, S1[0], found=5) + look("t1", 1, S1[1], stop=6)),
    P("שישה תאים. בקורס סופרים גם את התא הריק שבו עצרנו.", do=show("s-b")),
    P("ולמה מותר לעצור בתא ריק? אילו $56$ היה בטבלה, ההכנסה שלו הייתה עוצרת בתא הריק הזה, או לפניו."),
    P("ועוד חיפוש כושל: $15$, שהבית שלו ארבע. ארבע, חמש, ובתא שש עוצרים. שלושה תאים.",
      do=unlook("t1", 1, S1[1], stop=6) + look("t1", 2, S1[2], stop=6) + show("s-c")),
    P("כלומר חיפוש כושל עולה יותר כשהוא מתחיל עמוק בתוך רצף תפוס.", do=unlook("t1", 2, S1[2], stop=6),
      hold=0.4),
], stage=f'<div class="hs-stack">{TB1}</div>',
   panel=st.card("s-r", "rule", "🔑 המפתח: נמצא. מפתח אחר: ממשיכים. תא ריק: עוצרים")
         + st.card("s-a", "ex", "חיפוש $45$: $1,2,3,4,5$, חמישה תאים")
         + st.card("s-b", "ex", "חיפוש $56$: $1,\\dots,6$, שישה תאים כולל הריק")
         + st.card("s-c", "ex", "חיפוש $15$: $4,5,6$, שלושה תאים"))

delete = Scene("delete", "מחיקה", [
    P("עכשיו נמחק את $34$. הדרך הטבעית: לרוקן את התא שלו, תא שתיים.", do=show("u1") + hide("u1-v-2-34")),
    P("ונחפש שוב את $45$. מתחילים בתא אחת, $23$, ממשיכים לתא שתיים, והוא ריק.",
      do=look("u1", 3, S1[3], stop=2)),
    P("תא ריק פירושו שהמפתח לא בטבלה. החיפוש עוצר אחרי שני תאים ואומר שאין $45$. אבל $45$ יושב בתא חמש!",
      do=show("d-t")),
    P("מה קרה? כש-$45$ הוכנס, תא שתיים היה תפוס, ולכן הוא המשיך הלאה. ריקון התא שבר את השרשרת."),
    P("הפתרון: במחיקה משאירים בתא סימן מיוחד, **נמחק**.", do=unlook("u1", 3, S1[3], stop=2)
      + show("u1-v-2-DEL", "d-r")),
    P("חיפוש מתייחס לתא מסומן כאל תא תפוס: לא עוצר בו, וממשיך הלאה."),
    P("חיפוש $45$ עכשיו: אחת, שתיים המסומן, שלוש, ארבע, חמש. שוב חמישה תאים, והוא נמצא.",
      do=look("u1", 4, S1[4], found=5) + show("d-a")),
    P("ומה עם הכנסה? בשבילה תא מסומן הוא תא פנוי. נכניס את $67$, שהבית שלו אחת.",
      do=unlook("u1", 4, S1[4], found=5)),
    P("תא אחת תפוס. תא שתיים מסומן, ולכן $67$ נכנס אליו. לא צריך להמשיך עד תא שש.",
      do=show("u1-hl-1", "u1-x-1", "u1-hl-2", "u1-ok-2") + hide("u1-v-2-DEL") + show("u1-v-2-67", "d-i")),
    P("ועוד דבר: גורם העומס סופר רק מפתחות אמיתיים. תאים מסומנים לא נספרים, אבל הם עדיין מאריכים חיפושים.",
      do=hide("u1-hl-1", "u1-x-1", "u1-hl-2", "u1-ok-2"), hold=0.4),
], stage=f'<div class="hs-stack">{TB1B}</div>',
   panel=st.card("d-t", "trap", "⚠️ ריקון תא $2$: חיפוש $45$ נעצר בו ונכשל")
         + st.card("d-r", "rule", "🔑 מוחקים עם סימון \"נמחק\": החיפוש עובר דרכו")
         + st.card("d-a", "ex", "עם הסימון: חיפוש $45$ שוב חמישה תאים")
         + st.card("d-i", "rule", "🔑 הכנסה רשאית להשתמש בתא מסומן"))

STEM = ('<div class="qstem hs-q"><span class="qid">בסגנון מבחן</span>גיבוב לינארי בגודל $m=8$ עם $h(k)=k \\bmod 8$. '
        'הוכנסו $14, 22, 6, 30, 7$, ואז נמחק $22$ עם סימון. (א) כמה תאים נבדקים בחיפוש $7$? '
        '(ב) ובחיפוש $38$? (ג) לאיזה תא ייכנס $15$?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. טבלה בגודל שמונה, חמישה מפתחות, ואז מחקו את $22$ עם סימון. זו הטבלה.", do=show("t2")),
    P("אגב, $22$ היה בתא שבע: הבית שלו שש, ו-$14$ כבר ישב שם. ושימו לב ש-$6$, $30$ ו-$7$ עטפו לתחילת הטבלה."),
    P("סעיף א: חיפוש $7$. הבית שלו שבע, ושם הסימון. לא עוצרים!", do=show("t2-hl-7", "t2-t-7-s0c0")),
    P("ממשיכים, עם עטיפה: אפס, אחת, ובתא שתיים נמצא $7$. ארבעה תאים.",
      do=look("t2", 0, S2[0], found=2) + show("x-a")),
    P("סעיף ב: $38$ נותן שארית שש. שש, שבע המסומן, אפס, אחת, שתיים, ותא שלוש ריק. שישה תאים.",
      do=unlook("t2", 0, S2[0], found=2) + look("t2", 1, S2[1], stop=3) + show("x-b")),
    P("סעיף ג: $15$ נותן שארית שבע. התא מסומן, כלומר פנוי להכנסה, ולכן $15$ נכנס לתא שבע.",
      do=unlook("t2", 1, S2[1], stop=3) + hide("t2-v-7-DEL") + show("t2-v-7-15", "t2-ok-7", "x-c")),
    P("המלכודת בסעיף א: לעצור בתא המסומן ולענות שאין $7$. סימון לא עוצר חיפוש.", do=show("x-t1")),
    P("ובסעיף ג: לדלג על התא המסומן ולחפש תא ריק לגמרי. הכנסה כן משתמשת בו.", do=show("x-t2"), hold=0.5),
], stage=f'<div class="hs-stack">{TB2}</div>',
   panel=STEM
         + st.card("x-a", "rule", "א. $7,0,1,2$: ארבעה תאים")
         + st.card("x-b", "rule", "ב. $6,7,0,1,2,3$: שישה תאים")
         + st.card("x-c", "rule", "ג. $15$ נכנס לתא $7$ המסומן")
         + st.card("x-t1", "trap", "⚠️ חיפוש לא עוצר בתא מסומן")
         + st.card("x-t2", "trap", "⚠️ הכנסה כן משתמשת בתא מסומן"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חיפוש הולך בסדרת הבדיקות, עד שמוצא את המפתח או עד תא ריק. סופרים גם את התא האחרון.",
      do=show("r-1")),
    P("מחיקה לא מרוקנת את התא. היא משאירה סימון נמחק.", do=show("r-2")),
    P("חיפוש עובר דרך תא מסומן, והכנסה רשאית להשתמש בו.", do=show("r-3")),
    P("ברמה הבאה: גיבוב ריבועי, וקפיצות שגדלות. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$\\text{empty} \\Rightarrow \\text{stop}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 חיפוש: עד המפתח או עד תא ריק (נספר)")
         + st.card("r-2", "rule", "🔑 מחיקה: סימון \"נמחק\", לא ריקון")
         + st.card("r-3", "trap", "⚠️ חיפוש עובר דרך הסימון; הכנסה משתמשת בו"))

VIDEO = Video("H03", "hashing", "חיפוש ומחיקה עם סימון \"נמחק\"", [title, search, delete, exam, recap], bank={})
