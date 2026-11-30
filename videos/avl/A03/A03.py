# -*- coding: utf-8 -*-
"""A03 · הכנסה של מפתח אחד — video script (build: tools/video/vid.py A03).

Source: courses/avl/C03.js (lesson + goal). Exam anchor: 22S-B-Q2a, part א1 only (insert 15 into the pictured tree:
LR at 22, x = 17), an open question no guided quiz uses. Part א2 (delete 3) is not solved here.
Worked examples are new trees: insert 5 into 50(30(20(10,.),40),70(60,80)) (three ancestors reach |B|=2, only the
lowest, 20, is fixed: LL) and insert 77 into 40(20(10,30),70(60,80(75,90))) (RL at 70 with x = 75, an old key; the
new key ends up under y).
Avoided on purpose: every C03 quiz case (7 into 20(10(5,.),30) = the lesson, 50 into 20(10,30(.,40)), 28 into
15(10,30(25,40)), 3 into 20(10(5,.),30(25,40)), 25 into 20(10,30)) and the "at most one rotation" question is only
stated as the lesson's reason, after the examples.
Every tree, factor and rotation is computed with ref_avl (w_avl.op) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A


def ids(pfx, kind, keys):
    return [f"{pfx}-{kind}-{k}" for k in keys]


# ---------------------------------------------------------------- examples (verified)
T1 = "50(30(20(10,.),40),70(60,80))"
S1, R1, F1 = w.op(T1, "insert", 5)
P1 = S1[0]["tree"]
B1 = w.hb(P1)
assert A.is_avl(w.tree(T1)) and R1 == [("LL", 20)]
assert {k for k, (_, b) in B1.items() if abs(b) >= 2} == {20, 30, 50} and B1[10][1] == 1
assert A.fmt(F1) == "50(30(10(5,20),40),70(60,80))"
assert A.true_height(F1) == A.true_height(w.tree(T1)) == 3          # the rotation gives back the old height
assert A.true_height(w.tree("20(10,.)")) == 1 and B1[20][0] == 2 and w.hb(F1)[10][0] == 1   # z's subtree: 1 -> 2 -> 1
assert w.hb(F1)[30][1] == 1 and w.hb(F1)[50][1] == 1

T2 = "40(20(10,30),70(60,80(75,90)))"
S2, R2, F2 = w.op(T2, "insert", 77)
P2 = S2[0]["tree"]
B2 = w.hb(P2)
assert A.is_avl(w.tree(T2)) and R2 == [("RL", 70)]
assert {k for k, (_, b) in B2.items() if abs(b) >= 2} == {70, 40}
assert B2[60][0] == 0 and B2[80][0] == 2 and B2[75][1] == -1 and B2[80][1] == 1 and B2[70][1] == -2
assert [s["kind"] for s in S2] == ["placed", "before", "mid", "after", "final"]
assert A.fmt(S2[2]["tree"]) == "40(20(10,30),70(60,75(.,80(77,90))))"
assert A.fmt(F2) == "40(20(10,30),75(70(60,.),80(77,90)))"

# exam 22S-B-Q2a part a1: the pictured tree, insert 15
Q = BANK["22S-B-Q2a"]
assert Q["contextId"] == "22S-B-c2" and "$Z=22$" in Q["solution"] and "$X=17$" in Q["solution"]
TX = "8(3(.,6),22(13(10,17),25))"                                   # read off images/exams/22S-B-Q2a-fig.png
SX, RX, FX = w.op(TX, "insert", 15)
PX = SX[0]["tree"]
BX = w.hb(PX)
assert A.is_avl(w.tree(TX)) and RX == [("LR", 22)]
assert BX[13][0] == 2 and BX[25][0] == 0 and BX[8][1] == -2
assert {k for k, (_, b) in BX.items() if abs(b) >= 2} == {22, 8} and BX[13][1] == -1 and BX[17][1] == 1
assert A.fmt(SX[2]["tree"]) == "8(3(.,6),22(17(13(10,15),.),25))"
assert A.fmt(FX) == "8(3(.,6),17(13(10,15),22(.,25)))"              # = the official drawing

# ---------------------------------------------------------------- stage parts
K1 = A.inorder(F1)
FR1 = w.frames("f1", [
    (w.tree_svg("f1a", P1, keys=K1, step=118, hidden=(5,), tags={20: "z", 10: "y", 5: "x"}, rows=5), "מכניסים $5$"),
    (w.tree_svg("f1b", F1, keys=K1, step=118, bf="shown", hl=(10,), rows=5), "אחרי LL סביב $20$"),
])
K2 = A.inorder(F2)
FR2 = w.frames("f2", [
    (w.tree_svg("f2a", P2, keys=K2, step=105, hidden=(77,), tags={70: "z", 80: "y", 75: "x"}, rows=5),
     "מכניסים $77$"),
    (w.tree_svg("f2b", S2[2]["tree"], keys=K2, step=105, bf="shown", hl=(75,), rows=5), "שלב 1: ימינה סביב $80$"),
    (w.tree_svg("f2c", F2, keys=K2, step=105, bf="shown", hl=(75,), rows=5), "שלב 2: שמאלה סביב $70$"),
])
KX = A.inorder(FX)
FRX = w.frames("fx", [
    (w.tree_svg("fxa", PX, keys=KX, step=105, hidden=(15,), tags={22: "z", 13: "y", 17: "x"}, rows=5),
     "מכניסים $15$"),
    (w.tree_svg("fxb", SX[2]["tree"], keys=KX, step=105, bf="shown", hl=(17,), rows=5), "שלב 1: שמאלה סביב $13$"),
    (w.tree_svg("fxc", FX, keys=KX, step=105, bf="shown", hl=(17,), rows=5), "שלב 2: ימינה סביב $22$"),
])
FRY = w.frames("fy", [
    (w.tree_svg("fyb", SX[2]["tree"], keys=KX, step=105, bf="shown", hl=(17,), rows=5), "שלב 1: שמאלה סביב $13$"),
    (w.tree_svg("fyc", FX, keys=KX, step=105, bf="shown", hl=(17,), rows=5), "שלב 2: ימינה סביב $22$"),
])
FIG = st.raster("fig", "images/exams/22S-B-Q2a-fig.png", 190, (562, 592))

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכניס מפתח אחד לעץ AVL."),
    P("נראה איפה הוא נתלה, איך מוצאים את הצומת שצריך לתקן, ואיזה עץ מתקבל."),
    P("ובסוף נפתור סעיף אמיתי ממבחן, עם גלגול כפול.", hold=0.4),
], stage='<div class="kicker">A03 · עצי AVL</div><h1>הכנסה של מפתח אחד</h1>'
         '<p>הכנסה רגילה לעץ חיפוש, ואז עלייה לשורש: הצומת הראשון שמופר מקבל גלגול, ושם עוצרים.</p>', layout="title")

idea = Scene("idea", "המתכון", [
    P("הכנסה לעץ AVL מתחילה כמו בכל עץ חיפוש: יורדים מהשורש, ותולים את המפתח החדש כעלה.", do=show("i-1")),
    P("אחר כך עולים מהעלה החדש לכיוון השורש, ומעדכנים בכל צומת גובה וגורם איזון.", do=show("i-2")),
    P("בצומת **הראשון** בדרך למעלה שבו ההפרש הוא שתיים, זה $z$. מזהים את $y$ ואת $x$, ומגלגלים.", do=show("i-3")),
    P("ואחרי התיקון הזה עוצרים. נראה עוד מעט למה.", do=show("i-4"), hold=0.4),
], stage='<div class="stack"><div class="card plain" style="font-size:46px">עלה חדש ← עלייה לשורש ← תיקון $z$</div></div>',
   panel=st.card("i-1", "ex", "1. הכנסה רגילה לעץ חיפוש")
         + st.card("i-2", "ex", "2. עולים לשורש ומעדכנים $h$ ו-$B$")
         + st.card("i-3", "rule", "🔑 3. הצומת הנמוך ביותר עם $|B|=2$ הוא $z$")
         + st.card("i-4", "ex", "4. אחרי התיקון עוצרים"))

ex1 = Scene("ex1", "הנמוך ביותר", [
    P("מכניסים $5$ לעץ הזה. $5$ קטן מכולם, ולכן יורדים שמאלה עד הסוף, ונתלים מתחת ל-$10$.",
      do=show(*ids("f1a", "n", [5]), *ids("f1a", "e", [5]))),
    P("עכשיו עולים ומעדכנים. $10$ קיבל ילד שמאלי: גורם איזון אחת, תקין.",
      do=show(*ids("f1a", "b", [5, 10, 40, 60, 80, 70]))),
    P("$20$: שמאל בגובה אחת, ימין חסר. גורם איזון שתיים. זה הצומת הראשון שמופר.",
      do=show("f1a-b-20", "f1a-bad-20", "a-1")),
    P("אבל תסתכלו גם למעלה: גם $30$ וגם השורש $50$ קיבלו עכשיו שתיים.", do=show("f1a-b-30", "f1a-b-50")),
    P("את מי מתקנים? רק את הנמוך ביותר, $20$. הוא $z$.", do=show("f1a-t-20", "a-r")),
    P("הילד הכבד $10$ נוטה שמאלה, וגם $z$ נוטה שמאלה: קו ישר, LL. גלגול ימינה סביב $20$.",
      do=show("f1a-t-10", "f1a-t-5")),
    P("$10$ עולה, עם $5$ משמאלו ו-$20$ מימינו.", do=hide("f1-f0") + show("f1-f1")),
    P("והפלא: גם $30$ וגם $50$ חזרו להיות תקינים, בלי שנגענו בהם.", do=show("a-2"), hold=0.3),
    P("למה? תת העץ של $z$ היה בגובה אחת לפני ההכנסה. ההכנסה הגדילה אותו לשתיים, והגלגול החזיר אותו לאחת."),
    P("אז מבחינת כל מי שמעליו, שום דבר לא השתנה, ואין מה להמשיך לתקן.", do=show("a-t"), hold=0.4),
], stage=FR1,
   panel=st.card("a-1", "ex", "$B(20)=2$: הראשון בדרך למעלה")
         + st.card("a-r", "rule", "🔑 מתקנים רק את הנמוך ביותר")
         + st.card("a-2", "ex", "$30$ ו-$50$ חוזרים ל-$1$ בעצמם")
         + st.card("a-t", "trap", "⚠️ לא מגלגלים סביב השורש רק כי הוא נראה כבד"))

ex2 = Scene("ex2", "גלגול כפול", [
    P("עץ שני: מכניסים $77$. גדול מ-$40$, קטן מ-$80$, גדול מ-$75$. לכן נתלה מימין ל-$75$.",
      do=show(*ids("f2a", "n", [77]), *ids("f2a", "e", [77]))),
    P("עולים: $75$ מקבל מינוס אחת, ו-$80$ מקבל אחת. עד כאן תקין.",
      do=show(*ids("f2a", "b", [77, 75, 90, 80, 60, 10, 30, 20]))),
    P("$70$: שמאל בגובה אפס, ימין בגובה שתיים. מינוס שתיים. זה $z$.",
      do=show("f2a-b-70", "f2a-bad-70", "f2a-t-70")),
    P("השורש $40$ מופר גם הוא, אבל לא נוגעים בו: $70$ נמוך יותר.", do=show("f2a-b-40", "b-1")),
    P("הילד הכבד $80$, מימין, נוטה **שמאלה**: זיגזג, RL. והנכד $x$ הוא $75$, לא המפתח החדש.",
      do=show("f2a-t-80", "f2a-t-75", "b-2")),
    P("גלגול ראשון: ימינה סביב $80$.", do=hide("f2-f0") + show("f2-f1")),
    P("גלגול שני: שמאלה סביב $70$. עכשיו $75$ בראש תת העץ.", do=hide("f2-f1") + show("f2-f2")),
    P("ו-$77$, הילד של $75$, עבר להיות ילד שמאלי של $80$. וגם השורש חזר להיות מאוזן.", do=show("b-r"), hold=0.3),
    P("המלכודת: להניח שהמפתח החדש הוא תמיד $x$. כאן $x$ הוא מפתח ישן, והחדש רק עבר מקום.", do=show("b-t"),
      hold=0.4),
], stage=FR2,
   panel=st.card("b-1", "ex", "$B(70)=-2$ וגם $B(40)=-2$: מתקנים את $70$")
         + st.card("b-2", "ex", "$y=80$, $B(y)=1$: RL, $x=75$")
         + st.card("b-r", "rule", "🔑 $75$ עולה; $77$ עובר אל $80$")
         + st.card("b-t", "trap", "⚠️ $x$ הוא לא בהכרח המפתח החדש"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>סעיף א1: ציירו את העץ המתקבל אחרי הכנסת המפתח $15$ '
        'לעץ ה-AVL שבתמונה.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: נתון עץ AVL בתמונה, ומכניסים את המפתח $15$.", do=show("fig")),
    P("משמאל ציירנו את אותו עץ. $15$ גדול מ-$8$, קטן מ-$22$, גדול מ-$13$ וקטן מ-$17$.",
      do=show(*ids("fxa", "n", [15]), *ids("fxa", "e", [15]))),
    P("לכן הוא נתלה כילד שמאלי של $17$.", do=show(*ids("fxa", "b", [15, 10, 6, 3, 25]))),
    P("עולים: $17$ מקבל אחת, ו-$13$ מקבל מינוס אחת. תקין.", do=show("fxa-b-17", "fxa-b-13")),
    P("$22$: שמאל בגובה שתיים, ימין בגובה אפס. גורם איזון שתיים: $z$ הוא $22$.",
      do=show("fxa-b-22", "fxa-bad-22", "fxa-t-22", "x-1")),
    P("גם השורש $8$ מופר, מינוס שתיים. אבל $22$ נמוך יותר, ולכן מתקנים אותו.", do=show("fxa-b-8")),
    P("הילד הכבד $13$ נוטה **ימינה**: זיגזג, LR. הנכד $x$ הוא $17$.", do=show("fxa-t-13", "fxa-t-17", "x-2")),
], stage=FRX,
   panel=STEM + FIG.replace('class="raster"', 'class="raster h"')
         + st.card("x-1", "ex", "$B(22)=2$, וגם $B(8)=-2$")
         + st.card("x-2", "ex", "$y=13$, $B(y)=-1$: LR, $x=17$"))

exam2 = Scene("exam2", "שאלה ממבחן: שני גלגולים", [
    P("גלגול ראשון: שמאלה סביב $13$. עכשיו $17$ מעל $13$."),
    P("גלגול שני: ימינה סביב $22$. $17$ עולה, עם $13$ משמאלו ו-$22$ מימינו.", do=hide("fy-f0") + show("fy-f1")),
    P("ו-$15$ נשאר ילד ימני של $13$. כל גורמי האיזון תקינים, גם בשורש.", do=show("x-r"), hold=0.3),
    P("המלכודת: גלגול יחיד ימינה סביב $22$. אז $17$ נשאר תלוי מתחת ל-$22$ בצד הלא נכון, והעץ עדיין לא מאוזן.",
      do=show("x-t")),
    P("וגם לא מגלגלים סביב השורש $8$. אחרי הגלגול הנכון הוא תקין בעצמו.", hold=0.5),
], stage=FRY,
   panel=st.card("x-r", "rule", "🔑 $17$ עולה במקום $22$")
         + st.card("x-t", "trap", "⚠️ זיגזג: לא גלגול יחיד"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: תולים את המפתח כעלה, כמו בעץ חיפוש, ועולים לשורש.", do=show("r-1")),
    P("הצומת **הנמוך ביותר** שבו ההפרש שתיים הוא $z$. גם אם יש מעליו עוד צמתים מופרים.", do=show("r-2")),
    P("גלגול אחד מחזיר את תת העץ לגובה שהיה לו לפני ההכנסה, ולכן כל מי שמעליו מתאזן בעצמו.", do=show("r-3")),
    P("ברמה הבאה נכניס רצף שלם של מפתחות. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="card plain" style="font-size:46px">עלה חדש ← עלייה ← תיקון הנמוך ביותר</div></div>',
   panel=st.card("r-1", "rule", "🔑 עלה חדש, ואז עולים")
         + st.card("r-2", "rule", "🔑 $z$ = הנמוך ביותר עם $|B|=2$")
         + st.card("r-3", "trap", "⚠️ אחרי הגלגול עוצרים"))

VIDEO = Video("A03", "avl", "הכנסה של מפתח אחד", [title, idea, ex1, ex2, exam, exam2, recap], bank={"22S-B-Q2a": None})
