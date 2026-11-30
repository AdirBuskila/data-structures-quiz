# -*- coding: utf-8 -*-
"""H05 · גיבוב כפול ופונקציית צעד תקינה — video script (build: tools/video/vid.py H05).

Source: courses/hashing/C05.js (lesson + goal). Exam anchor: 23B-B-Q3a (H(k,i)=(k+i·k^2) mod 7, insert
9, 2, 5, 4, 3, 8, 1 into an empty table of size 7 if possible; final table 1, 8, 9, 3, 4, 5, 2), outside every quiz.
Its part b (23B-B-Q3b, keys divisible by 7 get step 0) is only mentioned in one sentence as the reason the exam says
"if possible".
Worked examples are new: m=13, h1=k mod 13, h2=1+(k mod 11), keys 5, 18, 31, 44, 13 (three keys share home 5 and
leave with different steps; 13 collides with 18, a key of another home); step functions for m=12: k mod 11 (can be 0),
2(k mod 6)+1 (odd, yet step 3 or 9 shares a divisor with 12: 12/3=4 cells), 1+6(k mod 2) (steps 1 and 7: valid).
Avoided on purpose: every C05 quiz case (m=11 with 3,14,25,36; m=10 with step 5; m=15 with step 6; the m=16 and m=11
step MCQs; cells 4 and 9 of m=10) and the boss items 24S-A-Q9 / 24B-A-Q35 / 21B-B-Q1e (no m=13/14 option lists, no
m=20 with step 9, no keys 7,1,6,16,...). Also avoided 25B-A-Q4a/b (m=10, step 5: a twin of C05-Q2/Q6).
"""
from math import gcd
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_hashing as w
from hashing import sim

# ---------------------------------------------------------------- worked example (m = 13)
M1 = 13
K1 = [5, 18, 31, 44, 13]
h2 = lambda k: 1 + k % 11
d1 = sim.double(lambda k: k % M1, h2, M1)
O1, R1 = sim.build(M1, d1, K1)
T1, ST1 = w.open_trace(M1, d1, K1)
assert O1.t == T1 and O1.show() == {0: 18, 2: 31, 3: 13, 5: 5, 6: 44}
assert [h2(k) for k in (18, 31, 44, 13)] == [8, 10, 1, 3]
assert (5 + 8) % 13 == 0 and (5 + 10) % 13 == 2 and (5 + 1) % 13 == 6 and (0 + 3) % 13 == 3
assert R1 == [(5, 0), (0, 1), (2, 1), (6, 1), (3, 1)]
assert all(gcd(h2(k), 13) == 1 and h2(k) != 0 for k in range(10000))       # prime m: every step 1..11 is fine

# ---------------------------------------------------------------- step functions for m = 12
M2 = 12
cells = lambda s: M2 // gcd(s, M2)
assert all(len(sim.reach(lambda k, i, s=s: (i * s) % M2, 0, M2)) == cells(s) for s in range(1, M2))
fa = lambda k: k % 11
fb = lambda k: 2 * (k % 6) + 1
fc = lambda k: 1 + 6 * (k % 2)
assert fa(22) == 0                                                  # step 0: never moves
assert {fb(k) for k in range(100)} == {1, 3, 5, 7, 9, 11} and fb(1) == 3 and cells(3) == 4 and cells(9) == 4
assert {fc(k) for k in range(100)} == {1, 7} and cells(1) == cells(7) == 12   # valid
assert all(len(sim.reach(sim.double(lambda k: k % M2, fc, M2), k, M2)) == 12 for k in range(500))

# ---------------------------------------------------------------- exam 23B-B-Q3a
H = lambda k, i: (k + i * k * k) % 7
KX = [9, 2, 5, 4, 3, 8, 1]
TX, STX = w.open_trace(7, H, KX)
assert TX == [1, 8, 9, 3, 4, 5, 2]
assert [len(p) - 1 for _, p, _ in STX] == [0, 1, 0, 0, 0, 0, 6]       # 2: one collision, 1: six
assert 2 * 2 % 7 == 4 and (2 + 4) % 7 == 6 and 1 * 1 % 7 == 1 and 9 * 9 % 7 == 4
assert [c for _, c, _ in STX[6][1]] == [1, 2, 3, 4, 5, 6, 0]
assert all((k * k) % 7 != 0 for k in KX) and (14 * 14) % 7 == 0           # multiples of 7: step 0 (part b)
sol = BANK["23B-B-Q3a"]["solution"]
assert "| 1 | 8 | 9 | 3 | 4 | 5 | 2 |" in sol


def cells_of(steps):
    out = {}
    for k, _, fin in steps:
        out.setdefault(fin, []).append(k)
    return out


TB1 = w.table("t1", M1, cells=cells_of(ST1), tags=w.probe_tags(ST1), cw=70)
S1 = w.keys_strip("k1", K1)
TBX = w.table("tx", 7, cells=cells_of(STX), tags=w.probe_tags(STX), cw=100)
SX = w.keys_strip("kx", KX)


def step(pfx, steps, n, strip):
    on, _ = w.probe_do(pfx, steps[n], n)
    acts = []
    if n:
        _, clr = w.probe_do(pfx, steps[n - 1], n - 1)
        acts += clr + hide(f"{strip}-k-{n - 1}") + show(f"{strip}-d-{n - 1}")
    return acts + on + show(f"{strip}-k-{n}")


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד גיבוב כפול: הקפיצה תלויה במפתח עצמו, ולכן מפתחות עם אותו תא בית מתפזרים."),
    P("ונבין מתי פונקציית הצעד תקינה, ומתי היא משאירה מפתחות בחוץ.", hold=0.4),
], stage='<div class="kicker">H05 · טבלאות גיבוב</div><h1>גיבוב כפול ופונקציית צעד תקינה</h1>'
         '<p>להכניס מפתחות בגיבוב כפול, ולקבוע אם פונקציית צעד תקינה: שאינה אפס ושהצעד זר לגודל הטבלה.</p>',
   layout="title")

idea = Scene("idea", "שתי פונקציות", [
    P("בגיבוב כפול יש שתי פונקציות. הראשונה נותנת את תא הבית, והשנייה את גודל הצעד.", do=show("i-f")),
    P("בניסיון $i$ מוסיפים לתא הבית $i$ צעדים, ועושים מודולו $m$.",
      say="בניסיון אַיי מוסיפים לתא הבית אַיי צעדים, ועושים מוֹד אֶם.", do=show("i-1")),
    P("בגיבוב לינארי הצעד הוא תמיד אחת. כאן כל מפתח קופץ בצעד שלו, ולכן לא נוצר אשכול משותף.", do=show("i-2")),
    P("וחשוב: את הצעד מחשבים מהמפתח **שמכניסים**, ולא מהמפתח שכבר יושב בתא.", do=show("i-t"), hold=0.4),
], stage='<div class="stack"><div class="bigmath">$h(k,i)=\\bigl(h_1(k)+i\\cdot h_2(k)\\bigr) \\bmod m$</div></div>',
   panel=st.card("i-f", "rule", "🔑 $h_1$: תא הבית. $h_2$: גודל הצעד")
         + st.card("i-1", "plain", "ניסיון $i$: הבית ועוד $i$ צעדים, $\\bmod m$")
         + st.card("i-2", "ex", "לכל מפתח צעד משלו: אין אשכול משותף")
         + st.card("i-t", "trap", "⚠️ הצעד של המפתח המוכנס, לא של היושב"))

ex1 = Scene("ex1", "דוגמה: גודל 13", [
    P("טבלה בגודל שלוש עשרה. תא הבית: מודולו שלוש עשרה. והצעד: אחת ועוד השארית בחלוקה באחת עשרה.",
      do=show("t1", "k1", "e-f")),
    P("$5$ נכנס לתא חמש.", do=step("t1", ST1, 0, "k1")),
    P("$18$ גם מגיע לחמש. הצעד שלו: אחת ועוד שבע, שמונה. חמש ועוד שמונה הם שלוש עשרה, כלומר תא אפס.",
      do=step("t1", ST1, 1, "k1")),
    P("$31$ גם מגיע לחמש, אבל הצעד שלו עשר. חמש ועוד עשר, חמש עשרה, מודולו שלוש עשרה זה תא שתיים.",
      say="31 גם מגיע לחמש, אבל הצעד שלו עשר. חמש ועוד עשר, חמש עשרה, מוֹד שלוש עשרה זה תא שתיים.",
      do=step("t1", ST1, 2, "k1")),
    P("ו-$44$, שמתחלק באחת עשרה, מקבל צעד אחת, ונכנס לתא שש.", do=step("t1", ST1, 3, "k1")),
    P("שלושה מפתחות עם אותו בית, ושלושה כיוונים שונים. בגיבוב לינארי כולם היו נדחסים לשש, שבע ושמונה.",
      do=show("e-1")),
    P("ועכשיו $13$, עם בית אפס. שם יושב $18$. הצעד נקבע לפי $13$: אחת ועוד שתיים, שלוש. הוא נכנס לתא שלוש.",
      do=step("t1", ST1, 4, "k1") + show("e-2")),
    P("לא הצעד של $18$, שהיה שמונה. המפתח שמחפש מקום הוא זה שקובע את הצעד.", hold=0.4),
], stage=f'<div class="hs-stack">{S1}{TB1}</div>',
   panel=st.card("e-f", "plain", "$h_1(k)=k \\bmod 13$, $h_2(k)=1+(k \\bmod 11)$")
         + st.card("e-1", "ex", "בית $5$: צעדים $8,10,1$, תאים $0,2,6$")
         + st.card("e-2", "rule", "🔑 $13$: צעד $h_2(13)=3$, תא $3$"))

valid = Scene("valid", "צעד תקין", [
    P("מתי פונקציית צעד תקינה? כשסדרת הבדיקות של **כל** מפתח עוברת על כל תאי הטבלה.", do=show("v-r")),
    P("צעד $s$ בטבלה בגודל $m$ מבקר בדיוק ב-$m$ חלקי המחלק המשותף הגדול של $s$ ו-$m$ תאים.",
      say="צעד אֶס בטבלה בגודל אֶם מבקר בדיוק באֶם חלקי המחלק המשותף הגדול של אֶס ואֶם, תאים.",
      do=show("v-g")),
    P("לכן צריך שני תנאים: הצעד אף פעם לא אפס, והוא זר לגודל הטבלה.", do=show("v-2")),
    P("נבדוק שלוש הצעות לטבלה בגודל שתים עשרה. הראשונה: השארית בחלוקה באחת עשרה.", do=show("v-a")),
    P("למפתח $22$ היא נותנת אפס. צעד אפס לא זז מהתא, אז היא פסולה.", do=show("v-ax")),
    P("השנייה: פעמיים השארית בחלוקה בשש, ועוד אחת. הצעד תמיד אי-זוגי, ולכן זר לשתיים.", do=show("v-b")),
    P("אבל שתים עשרה מתחלק גם בשלוש. למפתח $1$ הצעד הוא שלוש, והוא מבקר רק בארבעה תאים. פסולה.",
      do=show("v-bx")),
    P("השלישית: אחת ועוד שש כפול השארית בחלוקה בשתיים. הצעדים הם רק אחת או שבע, ושניהם זרים לשתים עשרה. תקינה.",
      do=show("v-c")),
    P("ולכן בוחרים בדרך כלל גודל טבלה ראשוני: אז כל צעד מאחת ועד $m-1$ זר לו.",
      say="ולכן בוחרים בדרך כלל גודל טבלה ראשוני: אז כל צעד מאחת ועד אֶם פחות אחת, זר לו.", do=show("v-p"),
      hold=0.4),
], stage='<div class="stack"><div class="bigmath">$\\dfrac{m}{\\gcd(s,m)}$</div>'
         '<div class="hs-cap">מספר התאים שצעד $s$ מבקר בהם</div></div>',
   panel=st.card("v-r", "rule", "🔑 תקינה: כל מפתח מבקר בכל התאים")
         + st.card("v-2", "rule", "🔑 $h_2(k)\\ne 0$ וגם $\\gcd(h_2(k),m)=1$")
         + st.card("v-g", "plain", "צעד $s$: $m/\\gcd(s,m)$ תאים")
         + st.card("v-a", "ex", "$m=12$: $k \\bmod 11$ <span id=\"v-ax\" class=\"h\">✗ $h_2(22)=0$</span>")
         + st.card("v-b", "ex", "$2(k \\bmod 6)+1$ <span id=\"v-bx\" class=\"h\">✗ צעד $3$: $4$ תאים</span>")
         + st.card("v-c", "ex", "$1+6(k \\bmod 2)\\in\\{1,7\\}$ ✓")
         + st.card("v-p", "trap", "⚠️ $m$ ראשוני: כל צעד $1..m-1$ תקין"))

STEM = (f'<div class="qstem hs-q"><span class="qid">23B-B-Q3a</span>גיבוב כפול בטבלה בגודל $7$ עם '
        '$H(k,i)=(k+i\\cdot k^2) \\bmod 7$. אם אפשר, הכניסו לטבלה ריקה את $9, 2, 5, 4, 3, 8, 1$. '
        'אם אי אפשר, נמקו.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. כאן תא הבית הוא המפתח מודולו שבע, והצעד הוא המפתח בריבוע.",
      say="שאלה ממבחן. כאן תא הבית הוא המפתח מוֹד שבע, והצעד הוא המפתח בריבוע.", do=show("tx", "kx")),
    P("$9$ נותן שתיים ונכנס לתא שתיים. גם $2$ מגיע לשתיים, ותפוס.", do=step("tx", STX, 0, "kx")),
    P("הצעד של $2$: שתיים בריבוע, ארבע. שתיים ועוד ארבע, תא שש. פנוי.",
      do=step("tx", STX, 1, "kx") + show("z-1")),
    P("$5$, $4$ ו-$3$ נכנסים לתאי הבית שלהם. $8$ נותן אחת, ונכנס לתא אחת.",
      do=step("tx", STX, 2, "kx") + step("tx", STX, 3, "kx") + step("tx", STX, 4, "kx")
      + step("tx", STX, 5, "kx")),
    P("ועכשיו $1$. הבית שלו אחת, תפוס. והצעד: אחת בריבוע, כלומר אחת. זה מתנהג כמו גיבוב לינארי.",
      do=step("tx", STX, 6, "kx") + show("z-2")),
    P("שתיים, שלוש, ארבע, חמש, שש, כולם תפוסים. שש התנגשויות, ואחרי עטיפה הוא נכנס לתא אפס.", do=show("z-3")),
    P("אז ההכנסה אפשרית, והטבלה מתאפס עד שש: $1, 8, 9, 3, 4, 5, 2$.", do=show("z-a"),
      say="אז ההכנסה אפשרית, והטבלה מתא אפס עד שש: 1, 8, 9, 3, 4, 5, 2."),
    P("למה כתוב במבחן אם זה אפשרי? כי למפתח שמתחלק בשבע הצעד הוא אפס, ומפתח כזה היה נתקע. כאן אין כזה."),
    P("המלכודת: לחשב את הצעד לפי המפתח שכבר יושב בתא. ל-$1$ הצעד הוא אחת, ולא הצעד של $8$ שיושב בתא אחת.",
      do=show("z-t"), hold=0.5),
], stage=f'<div class="hs-stack">{SX}{TBX}</div>',
   panel=STEM
         + st.card("z-1", "ex", "$2$: צעד $2^2=4$, תא $(2+4) \\bmod 7=6$")
         + st.card("z-2", "ex", "$1$: צעד $1^2=1$")
         + st.card("z-3", "ex", "$1$: תאים $1,\\dots,6$ תפוסים, נכנס ל-$0$")
         + st.card("z-a", "rule", "🔑 הטבלה: $1,8,9,3,4,5,2$")
         + st.card("z-t", "trap", "⚠️ הצעד של המפתח המוכנס"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בגיבוב כפול הבית מהפונקציה הראשונה, והצעד מהשנייה, תמיד של המפתח שמכניסים.", do=show("r-1")),
    P("צעד תקין אף פעם לא אפס, וזר לגודל הטבלה. אחרת חלק מהתאים לא נגישים.", do=show("r-2")),
    P("הדרך הבטוחה: גודל טבלה ראשוני, וצעד בין אחת ל-$m-1$. ברמה הבאה נקרא טבלה לינארית לאחור. נתראה שם.",
      say="הדרך הבטוחה: גודל טבלה ראשוני, וצעד בין אחת לאֶם פחות אחת. ברמה הבאה נקרא טבלה לינארית לאחור. נתראה שם.",
      do=show("r-3"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$h(k,i)=\\bigl(h_1(k)+i\\cdot h_2(k)\\bigr) \\bmod m$</div></div>',
   panel=st.card("r-1", "rule", "🔑 הצעד: $h_2$ של המפתח המוכנס")
         + st.card("r-2", "rule", "🔑 $h_2\\ne 0$ ו-$\\gcd(h_2,m)=1$")
         + st.card("r-3", "trap", "⚠️ $m$ ראשוני: הדרך הבטוחה"))

VIDEO = Video("H05", "hashing", "גיבוב כפול ופונקציית צעד תקינה", [title, idea, ex1, valid, exam, recap],
              bank={"23B-B-Q3a": None})
