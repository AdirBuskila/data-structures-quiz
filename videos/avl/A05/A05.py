# -*- coding: utf-8 -*-
"""A05 · מחיקה מעץ AVL — video script (build: tools/video/vid.py A05).

Source: courses/avl/C05.js (lesson + goal). Exam anchor: 22B-B-Q1b (delete the root 34 of the pictured tree with the
successor rule: 42 goes up, RR at 51, then LR at the root, 22 on top), an open question no guided quiz uses. Part a
(22B-B-Q1a) is not touched.
Worked examples are new trees: delete the two-child root 40 of 40(20(10,30),60(50,70(.,80))) (successor 50, then RR
at 60; with the predecessor there would be no rotation at all) and delete the leaf 80 of
50(30(20(10,.),40(.,45)),70(.,80)) (z = 50, y = 30 with B(y)=0: single LL; the double one would leave 30 at 2).
Avoided on purpose: every C05 quiz/lesson case (delete 20 from 20(10(5,15),30(25,40)), delete 10 from
20(10,30(25,40)), delete 30 from 20(10(5,15),30)).
Every tree, factor and rotation is computed with ref_avl (w_avl.op) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A

# ---------------------------------------------------------------- examples (verified)
T1 = "40(20(10,30),60(50,70(.,80)))"
S1, R1, F1 = w.op(T1, "delete", 40)
assert A.is_avl(w.tree(T1)) and R1 == [("RR", 60)]
assert A.fmt(S1[0]["tree"]) == "50(20(10,30),60(.,70(.,80)))" and A.fmt(F1) == "50(20(10,30),70(60,80))"
H1 = w.hb(S1[0]["tree"])
assert H1[60] == (2, -2) and H1[70][1] == -1 and H1[50][1] == -1 and {k for k, (_, b) in H1.items() if abs(b) > 1} == {60}
_, RP, FP = w.op(T1, "delete", 40, pred=True)
assert RP == [] and A.fmt(FP) == "30(20(10,.),60(50,70(.,80)))"            # the predecessor: another tree, no rotation

T2 = "50(30(20(10,.),40(.,45)),70(.,80))"
S2, R2, F2 = w.op(T2, "delete", 80)
assert A.is_avl(w.tree(T2)) and R2 == [("LL", 50)]
H2 = w.hb(S2[0]["tree"])
assert H2[50] == (3, 2) and H2[30] == (2, 0) and H2[20][0] == 1 and H2[40][0] == 1 and H2[70][0] == 0
assert A.fmt(F2) == "30(20(10,.),50(40(.,45),70))" and A.true_height(F2) == A.true_height(w.tree(T2)) == 3
DBL = w.copy(S2[0]["tree"])
DBL.l = A.rot_left(DBL.l)
DBL = A.rot_right(DBL)
assert A.fmt(DBL) == "40(30(20(10,.),.),50(45,70))" and w.hb(DBL)[30][1] == 2      # LR here: still not AVL

# exam 22B-B-Q1b: the pictured tree, delete the root (successor)
Q = BANK["22B-B-Q1b"]
assert Q["contextId"] == "22B-B-c1" and "42" in Q["solution"]
TX = "34(12(5(3,.),22(20(15,.),28)),51(42,64(.,87)))"                    # read off images/exams/22B-B-c1.png
SX, RX, FX = w.op(TX, "delete", 34)
assert A.is_avl(w.tree(TX)) and RX == [("RR", 51), ("LR", 42)]
assert [s["kind"] for s in SX] == ["placed", "before", "after", "before", "mid", "after", "final"]
PX = SX[0]["tree"]
assert A.fmt(PX) == "42(12(5(3,.),22(20(15,.),28)),51(.,64(.,87)))"
HP = w.hb(PX)
assert HP[51] == (2, -2) and HP[64][1] == -1 and HP[42][1] == 1                  # root still fine before the 1st fix
AX = SX[2]["tree"]
HA = w.hb(AX)
assert A.fmt(AX) == "42(12(5(3,.),22(20(15,.),28)),64(51,87))" and HA[42] == (4, 2) and HA[12][1] == -1
assert HA[12][0] == 3 and HA[64][0] == 1 and HA[5][0] == 1 and HA[22][0] == 2
assert A.fmt(SX[4]["tree"]) == "42(22(12(5(3,.),20(15,.)),28),64(51,87))"
assert A.fmt(FX) == "22(12(5(3,.),20(15,.)),42(28,64(51,87)))" and A.true_height(FX) == 3
assert "22( 12( 5(3,.), 20(15,.) ), 42( 28, 64(51,87) ) )" in Q["solution"]

# ---------------------------------------------------------------- stage parts
K1 = A.inorder(w.tree(T1))
k1 = dict(keys=K1, step=125, rows=4, bf="shown")
FR1 = w.frames("f1", [
    (w.tree_svg("f1a", w.tree(T1), hl=(40,), **k1), "מוחקים את $40$"),
    (w.tree_svg("f1b", S1[0]["tree"], bad=(60,), tags={60: "z", 70: "y"}, **k1), "העוקב $50$ עלה"),
    (w.tree_svg("f1c", F1, hl=(70,), **k1), "RR סביב $60$"),
])
K2 = A.inorder(w.tree(T2))
k2 = dict(keys=K2, step=118, rows=4, bf="shown")
FR2 = w.frames("f2", [
    (w.tree_svg("f2a", w.tree(T2), hl=(80,), **k2), "מוחקים את $80$"),
    (w.tree_svg("f2b", S2[0]["tree"], bad=(50,), tags={50: "z", 30: "y"}, **k2), "$B(50)=2$, $B(30)=0$"),
    (w.tree_svg("f2c", F2, hl=(30,), **k2), "גלגול יחיד: LL סביב $50$"),
    (w.tree_svg("f2d", DBL, bad=(30,), **k2), "גלגול כפול: $B(30)=2$"),
])
KX = A.inorder(w.tree(TX))
kx = dict(keys=KX, step=78, rows=5, bf="shown", dy=96)
FRX = w.frames("fx", [
    (w.tree_svg("fxa", w.tree(TX), hl=(34, 42), **kx), "מוחקים את השורש $34$"),
    (w.tree_svg("fxb", PX, bad=(51,), tags={51: "z", 64: "y"}, **kx), "$42$ עלה; $B(51)=-2$"),
    (w.tree_svg("fxc", AX, bad=(42,), tags={42: "z", 12: "y", 22: "x"}, **kx), "אחרי RR: $B(42)=2$"),
    (w.tree_svg("fxd", SX[4]["tree"], hl=(22,), **kx), "LR, שלב 1: שמאלה סביב $12$"),
    (w.tree_svg("fxe", FX, hl=(22,), **kx), "LR, שלב 2: ימינה סביב $42$"),
])
FRY = w.frames("fy", [
    (w.tree_svg("fyc", AX, bad=(42,), tags={42: "z", 12: "y", 22: "x"}, **kx), "אחרי RR: $B(42)=2$"),
    (w.tree_svg("fyd", SX[4]["tree"], hl=(22,), **kx), "LR, שלב 1: שמאלה סביב $12$"),
    (w.tree_svg("fye", FX, hl=(22,), **kx), "LR, שלב 2: ימינה סביב $42$"),
])
FRZ = w.frames("fz", [(w.tree_svg("fze", FX, hl=(22,), **kx), "העץ הסופי")])
FIG = st.raster("fig", "images/exams/22B-B-c1.png", 250, (852, 607)).replace('class="raster"', 'class="raster h"')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמחק מפתחות מעץ AVL."),
    P("נראה איך מוחקים צומת עם שני ילדים, ומה עושים כשהילד הכבד מאוזן לגמרי."),
    P("ובסוף נמחק את השורש של עץ ממבחן, וניתקל בשני גלגולים.", hold=0.4),
], stage='<div class="kicker">A05 · עצי AVL</div><h1>מחיקה מעץ AVL</h1>'
         '<p>מחיקה רגילה מעץ חיפוש, עם החלפה בעוקב, ואז עלייה לשורש ותיקון של כל צומת שמופר.</p>', layout="title")

idea = Scene("idea", "המתכון", [
    P("מחיקה מתחילה כמו בעץ חיפוש. עלה פשוט מסירים. לצומת עם ילד אחד, הילד תופס את מקומו.", do=show("i-1")),
    P("ולצומת עם שני ילדים: מחליפים אותו ב**עוקב**, המפתח הקטן ביותר בתת העץ הימני, ומוחקים את העוקב ממקומו.",
      do=show("i-2")),
    P("בקורס הזה מחליפים בעוקב ולא בקודם. זו לא החלטה של טעם: העץ שמתקבל תלוי בבחירה.", do=show("i-t")),
    P("אחר כך עולים מהמקום שממנו נמחק צומת עד השורש, ובכל צומת שבו ההפרש שתיים מגלגלים.", do=show("i-3")),
    P("וההבדל מהכנסה: במחיקה **לא עוצרים** אחרי גלגול. ממשיכים לבדוק עד השורש.", do=show("i-4"), hold=0.4),
], stage='<div class="stack"><div class="card plain" style="font-size:46px">מחיקה ← עלייה לשורש ← תיקון בכל מקום</div></div>',
   panel=st.card("i-1", "ex", "עלה: מסירים; ילד אחד: הוא עולה")
         + st.card("i-2", "rule", "🔑 שני ילדים: העוקב = המינימום מימין")
         + st.card("i-t", "trap", "⚠️ עוקב, לא קודם")
         + st.card("i-3", "ex", "עולים ובודקים כל צומת בדרך")
         + st.card("i-4", "rule", "🔑 אחרי גלגול ממשיכים למעלה"))

ex1 = Scene("ex1", "שני ילדים", [
    P("מוחקים את השורש $40$. יש לו שני ילדים, אז מחפשים את העוקב.", do=show("a-1")),
    P("הולכים צעד אחד ימינה, ל-$60$, ואז שמאלה עד הסוף: $50$. זה המפתח הקטן ביותר שגדול מ-$40$."),
    P("$50$ נכתב בשורש, והעלה $50$ נמחק ממקומו.", do=hide("f1-f0") + show("f1-f1")),
    P("עולים מהמקום שבו $50$ היה. $60$ נשאר בלי ילד שמאלי, ומימינו $70$ בגובה אחת. מינוס שתיים.",
      do=show("f1b-t-60", "a-2")),
    P("הילד הכבד $70$ נוטה ימינה, כמו $z$: RR. גלגול שמאלה סביב $60$.", do=show("f1b-t-70")),
    P("$70$ עולה, עם $60$ ו-$80$. ממשיכים לשורש: שמאל בגובה אחת, ימין בגובה אחת. תקין.",
      do=hide("f1-f1") + show("f1-f2", "a-r")),
    P("ומה אם היינו מחליפים בקודם, $30$? היה יוצא עץ אחר, וללא גלגול בכלל.", do=show("a-t"), hold=0.3),
    P("לכן חשוב לעבוד לפי הכלל של הקורס: עוקב.", hold=0.4),
], stage=FR1,
   panel=st.card("a-1", "ex", "העוקב של $40$: ימינה פעם אחת, ואז שמאלה עד הסוף")
         + st.card("a-2", "ex", "$B(60)=-1-1=-2$, $B(70)=-1$")
         + st.card("a-r", "rule", "🔑 RR סביב $60$; השורש $50$")
         + st.card("a-t", "trap", "⚠️ עם קודם: עץ אחר, בלי גלגול"))

ex2 = Scene("ex2", "ילד מאוזן", [
    P("עכשיו מוחקים את העלה $80$. פשוט מסירים אותו.", do=hide("f2-f0") + show("f2-f1")),
    P("$70$ נשאר עלה. ובשורש $50$: שמאל בגובה שתיים, ימין בגובה אפס. גורם איזון שתיים.", do=show("b-1")),
    P("הילד הכבד הוא $30$. אבל תסתכלו עליו: שני הילדים שלו באותו גובה, אחת. גורם האיזון שלו **אפס**.",
      do=show("b-2")),
    P("בהכנסה זה לא יכול לקרות, אבל במחיקה כן. ומה עושים? גלגול **יחיד**, כאילו זה קו ישר: LL.",
      do=show("b-r")),
    P("$30$ עולה לשורש, ו-$40$, הילד הימני שלו, עובר להיות הילד השמאלי של $50$.",
      do=hide("f2-f1") + show("f2-f2")),
    P("כל הגורמים תקינים. ושימו לב: הגובה נשאר שלוש. הוא לא ירד, ולכן אין מה להמשיך לתקן למעלה.",
      do=show("b-3"), hold=0.3),
    P("ואם היינו עושים גלגול כפול, LR? $40$ היה עולה, ו-$30$ היה נשאר עם גורם שתיים.",
      do=hide("f2-f2") + show("f2-f3", "b-t")),
    P("לכן כשהילד הכבד מאוזן, תמיד גלגול יחיד.", do=hide("f2-f3") + show("f2-f2"), hold=0.4),
], stage=FR2,
   panel=st.card("b-1", "ex", "$B(50)=2-0=2$")
         + st.card("b-2", "ex", "$B(30)=1-1=0$")
         + st.card("b-r", "rule", "🔑 $B(y)=0$: גלגול יחיד")
         + st.card("b-3", "ex", "הגובה לא ירד: עוצרים")
         + st.card("b-t", "trap", "⚠️ כפול כאן: $B(30)=2$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>איך נראה העץ שבתמונה אחרי מחיקת הערך בשורשו? '
        '(מחיקה מצומת עם שני ילדים: החלפה בעוקב)</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: נתון העץ שבתמונה, ומוחקים את הערך שבשורש, $34$.", do=show("fig")),
    P("ל-$34$ שני ילדים. העוקב: ימינה ל-$51$, ושמאלה עד הסוף. זה $42$.", do=show("x-1")),
    P("$42$ עובר לשורש, והעלה $42$ נמחק מתחת ל-$51$.", do=hide("fx-f0") + show("fx-f1")),
    P("עולים מ-$51$: אין לו ילד שמאלי, ומימינו $64$ בגובה אחת. מינוס שתיים.", do=show("fxb-t-51", "fxb-t-64")),
    P("$64$ נוטה ימינה: RR. גלגול שמאלה סביב $51$, ו-$64$ עולה עם $51$ ו-$87$.",
      do=hide("fx-f1") + show("fx-f2", "x-2")),
], stage=FRX,
   panel=STEM + FIG
         + st.card("x-1", "ex", "העוקב של $34$: $42$")
         + st.card("x-2", "ex", "RR סביב $51$"))

exam2 = Scene("exam2", "שאלה ממבחן: עולים לשורש", [
    P("במחיקה לא עוצרים. תת העץ הימני ירד מגובה שתיים לגובה אחת, ועכשיו בשורש: שמאל שלוש, ימין אחת. שתיים.",
      do=show("fyc-t-42", "x-3")),
    P("הילד הכבד $12$: שמאל בגובה אחת, ימין בגובה שתיים. הוא נוטה **ימינה**: זיגזג, LR, ו-$x$ הוא $22$.",
      do=show("fyc-t-12", "fyc-t-22")),
    P("שמאלה סביב $12$.", do=hide("fy-f0") + show("fy-f1")),
    P("ימינה סביב $42$. $22$ עולה לשורש. $20$ עובר אל $12$, ו-$28$ עובר אל $42$.",
      do=hide("fy-f1") + show("fy-f2", "x-r"), hold=0.3),
], stage=FRY,
   panel=st.card("x-3", "ex", "$B(42)=3-1=2$, $B(12)=-1$")
         + st.card("x-r", "rule", "🔑 LR סביב $42$: השורש $22$"))

exam3 = Scene("exam3", "שאלה ממבחן: מלכודות", [
    P("העץ הסופי: $22$ בשורש, בגובה שלוש, וכל הגורמים תקינים. שני גלגולים במחיקה אחת.", hold=0.3),
    P("מלכודת ראשונה: לעצור אחרי הגלגול סביב $51$, ולהשאיר שורש עם גורם שתיים.", do=show("x-t1")),
    P("מלכודת שנייה: גלגול יחיד ימינה סביב השורש. כי $12$ נוטה ימינה, זה חייב להיות כפול.", do=show("x-t2"),
      hold=0.5),
], stage=FRZ,
   panel=st.card("x-t1", "trap", "⚠️ לא עוצרים אחרי גלגול")
         + st.card("x-t2", "trap", "⚠️ $12$ נוטה ימינה: כפול"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: צומת עם שני ילדים מוחלף בעוקב, המינימום של תת העץ הימני.", do=show("r-1")),
    P("אחרי המחיקה עולים עד השורש, ומתקנים כל צומת מופר. גם אחרי גלגול ממשיכים.", do=show("r-2")),
    P("וכשהילד הכבד מאוזן, גורם אפס, עושים גלגול יחיד.", do=show("r-3")),
    P("ברמה הבאה נשאל כמה צמתים לפחות יש בעץ AVL בגובה נתון. נתראה שם.", hold=0.6),
], stage=f'<div class="stack">{w.tree_svg("rz", FX, bf="shown", step=70)}</div>',
   panel=st.card("r-1", "rule", "🔑 שני ילדים: עוקב")
         + st.card("r-2", "rule", "🔑 עולים עד השורש, גם אחרי גלגול")
         + st.card("r-3", "trap", "⚠️ $B(y)=0$: גלגול יחיד"))

VIDEO = Video("A05", "avl", "מחיקה מעץ AVL", [title, idea, ex1, ex2, exam, exam2, exam3, recap], bank={"22B-B-Q1b": None})
