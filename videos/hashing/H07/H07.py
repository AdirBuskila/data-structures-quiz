# -*- coding: utf-8 -*-
"""H07 · גיבוב קוקייה: שתי טבלאות וגירושים — video script (build: tools/video/vid.py H07).

Source: courses/hashing/C07.js (lesson + goal). Exam anchor: 24S-A-Q11 (cuckoo, m=11, h1=x mod 11,
h2=floor(x/11) mod 11, insert 13, 17, 20, 24, 39, 88, 28: which keys end in T2 -> 17, 24, 39), outside every quiz.
Its siblings 24S-A-Q42 / 24S-A-Q32 (same keys, other questions) are not shown; the boss item 24B-A-Q42 and its
variants 24B-A-Q37..41 (keys 3, 105, 67, 100, 75, 53, 6) are avoided.
Worked examples are new, with the course functions m=5, h1=x mod 5, h2=floor(x/5) mod 5: insert 1, 26, 41 (inserting
41 evicts 26, which evicts 1, which evicts 41 itself into T2[3]: three evictions); then 1, 26, 51 (three keys with
the same two cells: the evictions return to the starting state after six moves, a cycle -> rehash).
Avoided on purpose: every C07 quiz case (3, 8, 13, 18; 12, 7, 22, 17; the cycle 11, 12, 32, 6 then 7; "2 cells").
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_hashing as w
from hashing import sim

# ---------------------------------------------------------------- worked examples (m = 5)
f1 = lambda x: x % 5
f2 = lambda x: (x // 5) % 5
A1, A2, TRA = sim.cuckoo_build(5, f1, f2, [1, 26, 41])
assert A1 == [None, 1, None, None, None] and A2 == [26, None, None, 41, None]
assert TRA[2][1:3] == (True, 3)
assert TRA[2][3] == [(41, 1, 1, 26), (26, 2, 0, 1), (1, 1, 1, 41), (41, 2, 3, None)]
assert (f1(26), f2(26), f2(1), f2(41)) == (1, 0, 0, 3)
B1, B2, TRB = sim.cuckoo_build(5, f1, f2, [1, 26, 51], limit=12)
assert TRB[2][1] is False                                    # never settles
CYC = TRB[2][3]
assert CYC[6] == CYC[0] and CYC[:6] == [(51, 1, 1, 26), (26, 2, 0, 1), (1, 1, 1, 51), (51, 2, 0, 26),
                                        (26, 1, 1, 1), (1, 2, 0, 51)]
assert {f1(x) for x in (1, 26, 51)} == {1} and {f2(x) for x in (1, 26, 51)} == {0}   # three keys, two cells

# ---------------------------------------------------------------- exam 24S-A-Q11 (m = 11)
g1 = lambda x: x % 11
g2 = lambda x: (x // 11) % 11
KX = [13, 17, 20, 24, 39, 88, 28]
X1, X2, TRX = sim.cuckoo_build(11, g1, g2, KX)
assert sorted(k for k in X2 if k is not None) == [17, 24, 39]
assert sorted(k for k in X1 if k is not None) == [13, 20, 28, 88]
assert [t[2] for t in TRX] == [0, 0, 0, 1, 3, 0, 1]
assert TRX[4][3] == [(39, 1, 6, 17), (17, 2, 1, 13), (13, 1, 2, 24), (24, 2, 2, None)]
Q = BANK["24S-A-Q11"]
assert Q["correctId"] == "b" and [o["value"] for o in Q["options"] if o["id"] == "b"] == ["17,24,39"]


def cells_seen(trs, m):
    """keys that ever sit in each cell of T1 / T2 during the given traces"""
    c1, c2 = {}, {}
    for tr in trs:
        for cur, side, c, old in tr:
            (c1 if side == 1 else c2).setdefault(c, [])
            d = c1 if side == 1 else c2
            if cur not in d[c]:
                d[c].append(cur)
    return c1, c2


def move(p1, p2, ev):
    """one move of a trace: cur goes into its cell (ring), the old key leaves that cell"""
    cur, side, c, old = ev
    p = p1 if side == 1 else p2
    acts = show(f"{p}-hl-{c}", f"{p}-v-{c}-{cur}")
    if old is not None:
        acts = hide(f"{p}-v-{c}-{old}") + acts
    return acts


def rings_off(p1, p2, m):
    return hide(*[f"{p}-hl-{c}" for p in (p1, p2) for c in range(m)])


CA1, CA2 = cells_seen([t[3] for t in TRA], 5)
TA1 = w.table("a1", 5, cells=CA1, label="$T_1$", cw=96)
TA2 = w.table("a2", 5, cells=CA2, label="$T_2$", cw=96)
CB1, CB2 = cells_seen([t[3] for t in TRB[:2]] + [CYC], 5)
TB1 = w.table("b1", 5, init={1: 26}, cells=CB1, label="$T_1$", cw=96)
TB2 = w.table("b2", 5, init={0: 1}, cells=CB2, label="$T_2$", cw=96)
CX1, CX2 = cells_seen([t[3] for t in TRX], 11)
TX1 = w.table("x1", 11, cells=CX1, label="$T_1$", cw=74)
TX2 = w.table("x2", 11, cells=CX2, label="$T_2$", cw=74)
SX = w.keys_strip("kx", KX)
OPTS = [(o["id"], "$" + o["value"].replace(",", ",\\ ") + "$") for o in Q["options"]]
MC = st.options("q", OPTS)

ev = lambda n, j: TRA[n][3][j]
mx = lambda n, j: TRX[n][3][j]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את גיבוב הקוקייה: שתי טבלאות, ומפתחות שמגרשים זה את זה."),
    P("נעקוב אחרי שרשרת גירושים, נזהה מעגל, ונפתור שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">H07 · טבלאות גיבוב</div><h1>גיבוב קוקייה: שתי טבלאות וגירושים</h1>'
         '<p>להכניס מפתחות בגיבוב קוקייה, לעקוב אחרי שרשרת הגירושים, ולזהות מעגל שמחייב rehash.</p>',
   layout="title")

idea = Scene("idea", "שני מקומות", [
    P("בגיבוב קוקייה יש שתי טבלאות, $T_1$ ו-$T_2$, ושתי פונקציות גיבוב.", do=show("i-1"),
      say="בגיבוב קוקייה יש שתי טבלאות, טִי אחת וטִי שתיים, ושתי פונקציות גיבוב."),
    P("לכל מפתח יש בדיוק שני מקומות אפשריים: תא אחד בטבלה הראשונה, ותא אחד בשנייה.", do=show("i-2")),
    P("לכן חיפוש בודק שני תאים בלבד, גם במקרה הגרוע. זה כל היופי של השיטה."),
    P("הכנסה: המפתח החדש תמיד נכנס לטבלה הראשונה. אם שם יושב מישהו, **החדש מנצח**, והישן מגורש.",
      do=show("i-r")),
    P("המגורש עובר לטבלה **השנייה**, לתא של הפונקציה שלה. אם גם שם מישהו, הוא מגורש בחזרה לראשונה, וכן הלאה.",
      do=show("i-t")),
    P("עוצרים כשמפתח מגורש מגיע לתא ריק.", hold=0.4),
], stage='<div class="stack"><div class="hs-fn">$h_1(x)=x \\bmod m \\qquad h_2(x)=\\lfloor x/m \\rfloor \\bmod m$</div>'
         '<div class="hs-cap">הפונקציות של הקורס</div></div>',
   panel=st.card("i-1", "plain", "שתי טבלאות $T_1, T_2$, שתי פונקציות")
         + st.card("i-2", "rule", "🔑 מקומות: $T_1[h_1(x)]$ או $T_2[h_2(x)]$")
         + st.card("i-r", "rule", "🔑 החדש נכנס ל-$T_1$; הישן מגורש")
         + st.card("i-t", "trap", "⚠️ המגורש עובר לטבלה השנייה, בפונקציה שלה"))

ex1 = Scene("ex1", "שרשרת גירושים", [
    P("טבלאות בגודל חמש. $h_1$ היא השארית בחלוקה בחמש, ו-$h_2$ היא הערך השלם של $x$ חלקי חמש, מודולו חמש.",
      say="טבלאות בגודל חמש. אֵייץ' אחת היא השארית בחלוקה בחמש, ואֵייץ' שתיים היא הערך השלם של אִקְס חלקי חמש, "
          "מוֹד חמש.", do=show("a1", "a2")),
    P("$1$ נכנס לתא אחת בטבלה הראשונה.", do=move("a1", "a2", ev(0, 0))),
    P("$26$ גם נותן שארית אחת. הוא מנצח ונכנס, ו-$1$ מגורש.", do=rings_off("a1", "a2", 5) + move("a1", "a2", ev(1, 0))),
    P("$1$ עובר לטבלה השנייה: אחת חלקי חמש זה אפס, אז תא אפס. ריק, ונגמר.",
      do=rings_off("a1", "a2", 5) + move("a1", "a2", ev(1, 1))),
    P("עכשיו $41$. גם הוא נותן שארית אחת, אז הוא מגרש את $26$.",
      do=rings_off("a1", "a2", 5) + move("a1", "a2", ev(2, 0))),
    P("$26$ חלקי חמש זה חמש, ומודולו חמש זה אפס. הוא עובר לתא אפס בטבלה השנייה, ומגרש את $1$.",
      say="26 חלקי חמש זה חמש, ומוֹד חמש זה אפס. הוא עובר לתא אפס בטבלה השנייה, ומגרש את 1.",
      do=rings_off("a1", "a2", 5) + move("a1", "a2", ev(2, 1))),
    P("$1$ חוזר לטבלה הראשונה, לתא אחת, ומגרש את... $41$, שרק עכשיו הגיע!",
      do=rings_off("a1", "a2", 5) + move("a1", "a2", ev(2, 2))),
    P("$41$ חלקי חמש זה שמונה, ומודולו חמש זה שלוש. תא שלוש בטבלה השנייה ריק, והשרשרת נגמרת.",
      say="41 חלקי חמש זה שמונה, ומוֹד חמש זה שלוש. תא שלוש בטבלה השנייה ריק, והשרשרת נגמרת.",
      do=rings_off("a1", "a2", 5) + move("a1", "a2", ev(2, 3)) + show("e-1")),
    P("שלושה גירושים. ושימו לב: המפתח החדש סיים דווקא בטבלה השנייה. אז לא מנחשים, עוקבים אחרי כל צעד.",
      do=show("e-2"), hold=0.4),
], stage=f'<div class="hs-stack">{TA1}{TA2}</div>',
   panel=st.card("e-1", "ex", "$41$ מגרש את $26$, $26$ את $1$, $1$ את $41$")
         + st.card("e-2", "trap", "⚠️ החדש יכול לסיים ב-$T_2$"))

cycle = Scene("cycle", "מעגל", [
    P("נחזור למצב שלפני $41$, ונכניס במקומו את $51$.", do=show("b1", "b2")),
    P("$51$ נותן שארית אחת, ו-$51$ חלקי חמש זה עשר, כלומר אפס. בדיוק אותם שני מקומות כמו של $1$ ו-$26$.",
      do=show("y-1")),
    P("$51$ מגרש את $26$. $26$ מגרש את $1$ בטבלה השנייה. $1$ מגרש את $51$. $51$ עובר לטבלה השנייה ומגרש את $26$.",
      do=move("b1", "b2", CYC[0]) + move("b1", "b2", CYC[1]) + move("b1", "b2", CYC[2])
      + move("b1", "b2", CYC[3])),
    P("$26$ מגרש את $1$, ו-$1$ מגרש את $51$. ואחרי שישה צעדים, חזרנו בדיוק למצב שבו התחלנו.",
      do=rings_off("b1", "b2", 5) + move("b1", "b2", CYC[4]) + move("b1", "b2", CYC[5]) + show("y-2")),
    P("זה מעגל: שלושה מפתחות, ורק שני תאים שהם יכולים לשבת בהם. אין תא ריק שיעצור את השרשרת."),
    P("במצב כזה עושים rehash: בוחרים פונקציות חדשות, או טבלאות גדולות יותר, ומכניסים הכול מחדש.",
      do=rings_off("b1", "b2", 5) + show("y-r"), hold=0.4),
], stage=f'<div class="hs-stack">{TB1}{TB2}</div>',
   panel=st.card("y-1", "ex", "$1, 26, 51$: כולם $T_1[1]$ או $T_2[0]$")
         + st.card("y-2", "trap", "⚠️ אחרי שישה צעדים: אותו מצב")
         + st.card("y-r", "rule", "🔑 מעגל ⟸ rehash"))

STEM = ('<div class="qstem hs-q"><span class="qid">24S-A-Q11</span>קוקייה עם $h_1(x)=x \\bmod 11$, '
        '$h_2(x)=\\lfloor x/11 \\rfloor \\bmod 11$. מכניסים $13,17,20,24,39,88,28$. אילו ערכים יהיו ב-$T_2$?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: טבלאות בגודל אחת עשרה, שבעה מפתחות. אילו מהם יהיו בסוף בטבלה השנייה?",
      do=show("x1", "x2")),
    P("$13$, $17$ ו-$20$ נכנסים לטבלה הראשונה בלי בעיה: לתאים שתיים, שש ותשע.",
      do=move("x1", "x2", mx(0, 0)) + move("x1", "x2", mx(1, 0)) + move("x1", "x2", mx(2, 0))),
    P("$24$ נותן שתיים ומגרש את $13$. $13$ חלקי אחת עשרה זה אחת, אז הוא עובר לתא אחת בטבלה השנייה.",
      do=rings_off("x1", "x2", 11) + move("x1", "x2", mx(3, 0)) + move("x1", "x2", mx(3, 1))),
    P("$39$ נותן שש ומגרש את $17$. $17$ הולך לתא אחת בטבלה השנייה, ומגרש משם את $13$.",
      do=rings_off("x1", "x2", 11) + move("x1", "x2", mx(4, 0)) + move("x1", "x2", mx(4, 1))),
    P("$13$ חוזר לתא שתיים בטבלה הראשונה, ומגרש את $24$. ו-$24$ הולך לתא שתיים בטבלה השנייה, שריק.",
      do=rings_off("x1", "x2", 11) + move("x1", "x2", mx(4, 2)) + move("x1", "x2", mx(4, 3))),
    P("$88$ מתחלק באחת עשרה, ונכנס לתא אפס. ו-$28$ נותן שש, ומגרש את $39$ לתא שלוש בטבלה השנייה.",
      do=rings_off("x1", "x2", 11) + move("x1", "x2", mx(5, 0)) + move("x1", "x2", mx(6, 0))
      + move("x1", "x2", mx(6, 1)) + show("q-opts")),
    P("בטבלה השנייה: $17$, $24$ ו-$39$.", do=rings_off("x1", "x2", 11) + show("q-ok-b")),
    P("המלכודת: לשכוח ש-$13$ חזר לטבלה הראשונה, ולסמן תשובה שכוללת אותו. גירוש יכול להחזיר מפתח אחורה.",
      do=show("q-x-a", "q-x-c", "q-x-d"), hold=0.5),
], stage=f'<div class="hs-stack">{TX1}{TX2}{MC}</div>',
   panel=STEM)

recap = Scene("recap", "סיכום", [
    P("לסיכום: לכל מפתח שני מקומות, אחד בכל טבלה, ולכן חיפוש בודק שני תאים.", do=show("r-1")),
    P("המפתח החדש נכנס לטבלה הראשונה ומנצח. המגורש עובר לטבלה השנייה, לתא של הפונקציה שלה.", do=show("r-2")),
    P("וכשהגירושים חוזרים על עצמם, זה מעגל, ועושים rehash. ברמה הבאה: מבחן הגמר. בהצלחה!", do=show("r-3"),
      hold=0.6),
], stage='<div class="stack"><div class="hs-fn">$T_1[h_1(x)] \\quad | \\quad T_2[h_2(x)]$</div></div>',
   panel=st.card("r-1", "rule", "🔑 שני מקומות: חיפוש בשני תאים")
         + st.card("r-2", "rule", "🔑 החדש מנצח; המגורש לטבלה השנייה")
         + st.card("r-3", "trap", "⚠️ מעגל ⟸ rehash"))

VIDEO = Video("H07", "hashing", "גיבוב קוקייה: שתי טבלאות וגירושים", [title, idea, ex1, cycle, exam, recap],
              bank={"24S-A-Q11": "b"})
