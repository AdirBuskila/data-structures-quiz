# -*- coding: utf-8 -*-
"""A02 · ארבעת הגלגולים — video script (build: tools/video/vid.py A02).

Source: courses/avl/C02.js (lesson + goal). Exam anchor: 21S-A-Q3b (given a pointer to a node with difference ±2, fix
the tree: choose the rotation by the heavy child's balance, B(y)=0 included, keep going up; O(log N)), an open question
no guided quiz uses. Part a (21S-A-Q3a) is the A01 anchor.
Worked examples are new trees: LL at 70 in 70(50(40(35,.),60),80) (the middle subtree 60 changes parent) and RL at 20 in
20(10,60(40(30,50),70)) (x = 40 brings both its children along). The exam demo tree 20(10,50(30(25,.),60(55,.))) has
B(y)=0: the single rotation balances it, the double one does not.
Avoided on purpose: every C02 quiz tree (10(5,20(15,30(.,40))), 40(20(10,30(25,.)),50), 10(5,40(30(25,.),45)),
50(30(20(10,.),.),60(55,70)) = the lesson tree) and the C02-Q6 step order is never recited as a list.
Every tree, factor and rotation is computed with ref_avl (w_avl.fix_all) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A

# ---------------------------------------------------------------- examples (verified)
S1, R1, F1 = w.fix_all("70(50(40(35,.),60),80)")
assert R1 == [("LL", 70)] and A.fmt(F1) == "50(40(35,.),70(60,80))"
B1 = w.hb(S1[0]["tree"])
assert B1[70][1] == 2 and B1[50][1] == 1 and B1[50][0] == 2 and B1[80][0] == 0
assert A.true_height(S1[0]["tree"]) == 3 and A.true_height(F1) == 2
S2, R2, F2 = w.fix_all("20(10,60(40(30,50),70))")
assert R2 == [("RL", 20)] and A.fmt(F2) == "40(20(10,30),60(50,70))"
assert [s["kind"] for s in S2] == ["placed", "before", "mid", "after", "final"]
assert A.fmt(S2[2]["tree"]) == "20(10,40(30,60(50,70)))"
B2 = w.hb(S2[0]["tree"])
assert B2[10][0] == 0 and B2[60][0] == 2 and B2[20][1] == -2 and B2[60][1] == 1 and A.true_height(S2[0]["tree"]) == 3 and A.true_height(F2) == 2

# exam 21S-A-Q3b: the B(y)=0 case — single rotation works, the double one does not
Q = BANK["21S-A-Q3b"]
assert "$O(\\log N)$" in Q["solution"] and "שיווין" in Q["solution"]
SX, RX, FX = w.fix_all("20(10,50(30(25,.),60(55,.)))")
BX = w.hb(SX[0]["tree"])
assert BX[20][1] == -2 and BX[50][1] == 0 and RX == [("RR", 20)] and A.fmt(FX) == "50(20(10,30(25,.)),60(55,.))"
DBL = w.tree("20(10,50(30(25,.),60(55,.)))")
DBL.r = A.rot_right(DBL.r)
DBL = A.rot_left(DBL)
assert A.fmt(DBL) == "30(20(10,25),50(.,60(55,.)))" and not A.is_avl(DBL) and w.hb(DBL)[50][1] == -2
# the rule of the solution on every small case: with B(z)=±2, single rotation iff B(y) has z's sign or is 0
for text in ["20(10,50(30(25,.),60(55,.)))", "70(50(40(35,.),60),80)", "20(10,60(40(30,50),70))"]:
    assert A.is_avl(w.fix_all(text)[2])

# ---------------------------------------------------------------- stage parts
K1 = A.inorder(F1)
FR1 = w.frames("f1", [
    (w.tree_svg("f1a", S1[0]["tree"], keys=K1, step=120, bf="shown", bad=(70,), tags={70: "z", 50: "y", 40: "x"},
                hl=(), rows=4), "לפני: $B(70)=2$"),
    (w.tree_svg("f1b", F1, keys=K1, step=120, bf="shown", hl=(50,), rows=4), "אחרי גלגול ימינה סביב $70$"),
])
K2 = A.inorder(F2)
FR2 = w.frames("f2", [
    (w.tree_svg("f2a", S2[0]["tree"], keys=K2, step=118, bf="shown", bad=(20,), tags={20: "z", 60: "y", 40: "x"},
                rows=4), "לפני: $B(20)=-2$"),
    (w.tree_svg("f2b", S2[2]["tree"], keys=K2, step=118, bf="shown", hl=(40,), rows=4), "שלב 1: ימינה סביב $60$"),
    (w.tree_svg("f2c", F2, keys=K2, step=118, bf="shown", hl=(40,), rows=4), "שלב 2: שמאלה סביב $20$"),
])
KX = A.inorder(FX)


def frx(pfx):
    return w.frames(pfx, [
        (w.tree_svg(pfx + "a", SX[0]["tree"], keys=KX, step=118, bf="shown", bad=(20,), rows=4), "$B(20)=-2$, $B(50)=0$"),
        (w.tree_svg(pfx + "b", FX, keys=KX, step=118, bf="shown", hl=(50,), rows=4), "גלגול יחיד שמאלה: מאוזן"),
        (w.tree_svg(pfx + "c", DBL, keys=KX, step=118, bf="shown", bad=(50,), rows=4), "גלגול כפול: $B(50)=-2$"),
    ])


FRX = frx("fx")
FRY = frx("fy")

CASES = ('<table class="delta" dir="rtl"><thead><tr><th>$B(z)$</th><th>$B(y)$</th><th>שם</th><th>גלגול</th></tr></thead><tbody>'
         '<tr><td>$2$</td><td>$1$</td><td>LL</td><td>ימינה סביב $z$</td></tr>'
         '<tr><td>$-2$</td><td>$-1$</td><td>RR</td><td>שמאלה סביב $z$</td></tr>'
         '<tr><td>$2$</td><td>$-1$</td><td>LR</td><td>שמאלה סביב $y$, ימינה סביב $z$</td></tr>'
         '<tr><td>$-2$</td><td>$1$</td><td>RL</td><td>ימינה סביב $y$, שמאלה סביב $z$</td></tr></tbody></table>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לתקן צומת שהאיזון בו הופר, בעזרת גלגולים."),
    P("נראה איך בוחרים אחד מארבעה גלגולים, ואיך מבצעים אותו בפועל."),
    P("ובסוף נפתור סעיף ממבחן שבו צריך לתאר את התיקון באופן כללי.", hold=0.4),
], stage='<div class="kicker">A02 · עצי AVL</div><h1>ארבעת הגלגולים</h1>'
         '<p>מי מופר, לאיזה צד נוטה הילד הכבד, ואיזה גלגול מחזיר את האיזון.</p>', layout="title")

idea = Scene("idea", "שלושה צמתים", [
    P("כשבצומת הפרש הגבהים הוא שתיים, מתקנים אותו ב**גלגול**: שינוי של כמה מצביעים, בזמן קבוע."),
    P("גלגול שומר על סדר החיפוש. הסדר של המפתחות משמאל לימין לא משתנה."),
    P("שלושה צמתים משחקים תפקיד. $z$ הוא הצומת הנמוך ביותר שבו האיזון מופר.", do=show("i-z")),
    P("$y$ הוא הילד **הכבד** של $z$, הילד בצד הגבוה יותר. ו-$x$ הוא הילד של $y$ באותו כיוון שאליו $y$ נוטה.",
      do=show("i-y")),
    P("השם של הגלגול: האות הראשונה היא הצד של $y$ מתחת ל-$z$, והשנייה הצד של $x$ מתחת ל-$y$.", do=show("cases")),
    P("שתי אותיות זהות, כמו LL או RR, הן קו ישר. מספיק גלגול אחד, סביב $z$.", do=show("i-r1")),
    P("שתי אותיות שונות, כמו LR או RL, הן זיגזג. צריך שני גלגולים: קודם סביב $y$, ואז סביב $z$.",
      do=show("i-r2"), hold=0.4),
], stage=f'<div id="cases" class="h">{CASES}</div>',
   panel=st.card("i-z", "ex", "$z$: הצומת הנמוך ביותר עם $|B|=2$")
         + st.card("i-y", "ex", "$y$: הילד הכבד של $z$; $x$: הנכד")
         + st.card("i-r1", "rule", "🔑 אותיות זהות: קו ישר, גלגול יחיד")
         + st.card("i-r2", "rule", "🔑 אותיות שונות: זיגזג, גלגול כפול"))

ex1 = Scene("ex1", "גלגול ימינה", [
    P("עץ ראשון. עוברים על גורמי האיזון, והנמוך ביותר שמופר הוא $70$: שמאל בגובה שתיים, ימין בגובה אפס.",
      say="עץ ראשון. עוברים על גורמי האיזון, והנמוך ביותר שמופר הוא שבעים: שמאל בגובה שתיים, ימין בגובה אפס."),
    P("אז $z$ הוא $70$. הילד הכבד הוא $50$, וגורם האיזון שלו אחת: הוא נוטה שמאלה.", do=show("f1a-t-70", "f1a-t-50")),
    P("שמאלה ואז שוב שמאלה: קו ישר, LL. גלגול אחד, ימינה סביב $70$.", do=show("f1a-t-40", "a-1")),
    P("בגלגול ימינה, $50$ עולה למקום של $70$, ו-$70$ יורד להיות הילד הימני שלו.",
      do=hide("f1-f0") + show("f1-f1")),
    P("ומה עם $60$, שהיה הילד הימני של $50$? המקום הזה תפוס עכשיו על ידי $70$.", do=show("a-2")),
    P("אז $60$ עובר להיות הילד **השמאלי** של $70$. וזה מתאים: הוא גדול מ-$50$ וקטן מ-$70$."),
    P("ובעץ החדש כל גורמי האיזון תקינים. הגובה ירד משלוש לשתיים.", do=show("a-r"), hold=0.3),
    P("המלכודת: לשכוח את $60$, או לחבר אותו למקום הלא נכון. תמיד בודקים שהסדר משמאל לימין נשמר.",
      do=show("a-t"), hold=0.4),
], stage=FR1,
   panel=st.card("a-1", "ex", "$z=70$, $y=50$, $B(y)=1$: LL")
         + st.card("a-2", "ex", "הילד הימני של $y$ עובר להיות ילד שמאלי של $z$")
         + st.card("a-r", "rule", "🔑 LL: גלגול ימינה סביב $z$, ו-$y$ עולה")
         + st.card("a-t", "trap", "⚠️ תת העץ האמצעי מחליף אב"))

ex2 = Scene("ex2", "זיגזג", [
    P("עץ שני. כאן $20$ מופר: שמאל בגובה אפס, ימין בגובה שתיים. גורם האיזון מינוס שתיים.",
      do=show("f2a-t-20")),
    P("הילד הכבד הוא $60$, מימין. אבל גורם האיזון שלו **אחת**: הוא נוטה שמאלה.", do=show("f2a-t-60", "b-1")),
    P("ימינה ואז שמאלה: זיגזג, RL. והנכד $x$ הוא $40$, הילד השמאלי של $60$.", do=show("f2a-t-40")),
    P("גלגול ראשון: ימינה סביב $y$, כלומר סביב $60$. עכשיו $40$ למעלה, והזיגזג הפך לקו ישר.",
      do=hide("f2-f0") + show("f2-f1")),
    P("גלגול שני: שמאלה סביב $z$, כלומר סביב $20$. ו-$40$ עולה לראש תת העץ.", do=hide("f2-f1") + show("f2-f2")),
    P("שימו לב לילדים של $40$: $30$ עבר להיות ילד ימני של $20$, ו-$50$ ילד שמאלי של $60$.", do=show("b-2")),
    P("בסוף הנכד $x$ הוא השורש, והוא האמצעי מבין שלושת המפתחות: $20$, $40$ ו-$60$.", do=show("b-r"), hold=0.3),
    P("המלכודת: לעשות כאן גלגול יחיד שמאלה. אז $40$ נשאר באמצע הדרך, והעץ עדיין לא מאוזן.", do=show("b-t"),
      hold=0.4),
], stage=FR2,
   panel=st.card("b-1", "ex", "$B(z)=-2$, $B(y)=1$: RL")
         + st.card("b-2", "ex", "$30$ עובר ל-$20$, $50$ עובר ל-$60$")
         + st.card("b-r", "rule", "🔑 בגלגול כפול הנכד $x$ עולה למעלה")
         + st.card("b-t", "trap", "⚠️ זיגזג לא מתקנים בגלגול יחיד"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתון מצביע לצומת שבו ההפרש $\\pm2$, בלי לדעת איך '
        'הגיע לשם. תארו אלגוריתם שמתקן את העץ ל-AVL, ומהו זמן הריצה?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: מקבלים מצביע לצומת שבו הפרש הגבהים הוא שתיים או מינוס שתיים."),
    P("ולא יודעים איך הגיע למצב הזה: אולי מהכנסה, אולי ממחיקה. צריך לתקן את העץ, ולתת זמן ריצה."),
    P("התשובה היא הטבלה שראינו. אם גורם האיזון של $z$ מינוס שתיים, בודקים את הילד הימני.", do=show("x-1")),
    P("נוטה ימינה, מינוס אחת: גלגול יחיד שמאלה. נוטה שמאלה, אחת: גלגול כפול, ימינה ואז שמאלה."),
    P("ואם $z$ בשתיים, אותו דבר בתמונת מראה, עם הילד השמאלי.", do=show("x-2")),
    P("אבל יש מקרה חמישי, כי לא יודעים מאיפה הגענו: הילד הכבד **מאוזן**, עם גורם אפס.", do=show("x-3")),
], stage=FRX,
   panel=STEM
         + st.card("x-1", "ex", "$B(z)=-2$: $B(y)=-1$ ← RR; $B(y)=1$ ← RL")
         + st.card("x-2", "ex", "$B(z)=2$: $B(y)=1$ ← LL; $B(y)=-1$ ← LR")
         + st.card("x-3", "rule", "🔑 $B(y)=0$: גלגול יחיד"))

exam2 = Scene("exam2", "שאלה ממבחן: הילד המאוזן", [
    P("בעץ הזה $z$ הוא $20$, והילד $50$ מאוזן. גלגול יחיד שמאלה נותן עץ תקין.", do=hide("fy-f0") + show("fy-f1")),
    P("וגלגול כפול? $50$ נשאר עם מינוס שתיים. לכן כשהילד מאוזן, עושים גלגול **יחיד**.",
      do=hide("fy-f1") + show("fy-f2", "x-t1")),
    P("ועוד דבר: אחרי התיקון ממשיכים לעלות לשורש, ובודקים כל צומת בדרך. הגובה אולי ירד, ושם עלול להיווצר הפרש.",
      do=hide("fy-f2") + show("fy-f1", "x-4")),
    P("כל גלגול הוא זמן קבוע, ובמסלול לשורש יש לכל היותר גובה העץ צמתים. לכן $O(\\log n)$.", do=show("x-r"),
      say="כל גלגול הוא זמן קבוע, ובמסלול לשורש יש לכל היותר גובה העץ צמתים. לכן אוֹ של לוג אֶן.", hold=0.5),
], stage=FRY,
   panel=st.card("x-t1", "trap", "⚠️ כפול כש-$B(y)=0$: לא מאוזן")
         + st.card("x-4", "ex", "ממשיכים לעלות עד השורש")
         + st.card("x-r", "rule", "🔑 $O(\\log n)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מוצאים את $z$, הצומת הנמוך ביותר שמופר, ואת הילד הכבד שלו $y$.", do=show("r-1")),
    P("אם $y$ נוטה לאותו צד כמו $z$, או מאוזן, זה גלגול יחיד סביב $z$.", do=show("r-2")),
    P("אם הוא נוטה לצד השני, זה זיגזג: גלגול סביב $y$, ואז סביב $z$, והנכד עולה.", do=show("r-3")),
    P("וגלגול אף פעם לא משנה את סדר המפתחות. ברמה הבאה נשתמש בזה בהכנסה. נתראה שם.", do=show("r-4"), hold=0.6),
], stage=CASES,
   panel=st.card("r-1", "rule", "🔑 $z$ הנמוך ביותר, $y$ הילד הכבד")
         + st.card("r-2", "rule", "🔑 קו ישר או $B(y)=0$: גלגול יחיד")
         + st.card("r-3", "rule", "🔑 זיגזג: שני גלגולים, $x$ עולה")
         + st.card("r-4", "trap", "⚠️ הסדר משמאל לימין נשמר תמיד"))

VIDEO = Video("A02", "avl", "ארבעת הגלגולים", [title, idea, ex1, ex2, exam, exam2, recap], bank={"21S-A-Q3b": None})
