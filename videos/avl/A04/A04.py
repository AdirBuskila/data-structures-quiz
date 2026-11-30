# -*- coding: utf-8 -*-
"""A04 · הכנסת רצף מפתחות — video script (build: tools/video/vid.py A04).

Source: courses/avl/C04.js (lesson + goal). Exam anchor: 21B-A-Q3a (build an AVL tree from 3,1,7,0,6,9,5,8,10,11: no
rotation until 11, then a single left rotation at the root 3), an open question no guided quiz uses.
Worked example is a new sequence 50,20,80,10,5,30,25: LL at 20 (inserting 5), LR at the root 50 (inserting 30), the
root changes from 50 to 20, 2 rotations.
Avoided on purpose: every C04 quiz/lesson sequence (30,20,10,25,40,50,45; 15,10,5,20,25; 10,20,30,40,50,25; 1..7 and
4,2,6,1,3,5,7; 60,40,80,20,50,70,90,10,5), the boss sequences 24B-A-Q26 (4,7,41,3,8,6,2,5) and 24B-B-Q20
(9,5,8,4,7,3,6,42), and their bank variants 24B-A-Q27–30 / 24B-B-Q17–19 (same keys in other orders).
Every tree and rotation is computed with ref_avl (w_avl.op, one traced insert at a time) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A


def run(seq):
    """insert one by one; per key: (snaps, rotations, tree after)"""
    root, out = None, []
    for k in seq:
        s, r, root = w.op(root if root is not None else A.Node(k) if False else root, "insert", k) if root is not None \
            else ([{"kind": "final", "tree": A.Node(k)}], [], A.Node(k))
        out.append((s, r, root))
    plain = A.build(seq)
    assert A.fmt(plain.root) == A.fmt(root) and plain.log == [x for _, r, _ in out for x in r]
    return out


# ---------------------------------------------------------------- example (verified)
SEQ = [50, 20, 80, 10, 5, 30, 25]
E = run(SEQ)
assert [r for _, r, _ in E] == [[], [], [], [], [("LL", 20)], [("LR", 50)], []]
assert A.fmt(E[3][2]) == "50(20(10,.),80)"
assert A.fmt(E[4][0][0]["tree"]) == "50(20(10(5,.),.),80)" and A.fmt(E[4][2]) == "50(10(5,20),80)"
assert A.fmt(E[5][0][0]["tree"]) == "50(10(5,20(.,30)),80)"
assert A.fmt(E[5][0][2]["tree"]) == "50(20(10(5,.),30),80)" and A.fmt(E[5][2]) == "20(10(5,.),50(30,80))"
assert A.fmt(E[6][2]) == "20(10(5,.),50(30(25,.),80))"
HB5 = w.hb(E[4][0][0]["tree"])
assert HB5[20][1] == 2 and HB5[10][1] == 1 and HB5[50][1] == 2          # 50 is off too, 20 is the lowest
HB6 = w.hb(E[5][0][0]["tree"])
assert HB6[50][1] == 2 and HB6[10][1] == -1 and HB6[20][1] == -1 and {k for k, (_, b) in HB6.items() if abs(b) > 1} == {50}

# exam 21B-A-Q3a
Q = BANK["21B-A-Q3a"]
XSEQ = [3, 1, 7, 0, 6, 9, 5, 8, 10, 11]
assert "$3,1,7,0,6,9,5,8,10,11$" in Q["question"]
X = run(XSEQ)
assert all(r == [] for _, r, _ in X[:9]) and X[9][1] == [("RR", 3)]
assert A.fmt(X[2][2]) == "3(1,7)" and A.fmt(X[5][2]) == "3(1(0,.),7(6,9))" and A.fmt(X[8][2]) == "3(1(0,.),7(6(5,.),9(8,10)))"
XP = X[9][0][0]["tree"]
assert A.fmt(XP) == "3(1(0,.),7(6(5,.),9(8,10(.,11))))"
HX = w.hb(XP)
assert {k for k, (_, b) in HX.items() if abs(b) > 1} == {3} and HX[3] == (4, -2) and HX[7][1] == -1
assert HX[1][0] == 1 and HX[7][0] == 3 and HX[9][1] == -1 and HX[10][1] == -1
assert A.fmt(X[9][2]) == "7(3(1(0,.),6(5,.)),9(8,10(.,11)))"
assert "7" in str(Q["steps"][3]["answer"])

# ---------------------------------------------------------------- stage parts
K = sorted(SEQ)
kw = dict(keys=K, step=125, rows=4)
FR = w.frames("f", [
    (w.tree_svg("fa", E[2][2], bf="shown", **kw), "אחרי $50,20,80$"),
    (w.tree_svg("fb", E[3][2], bf="shown", **kw), "אחרי $10$"),
    (w.tree_svg("fc", E[4][0][0]["tree"], bf="shown", bad=(20,), tags={20: "z", 10: "y"}, **kw), "הכנסת $5$"),
    (w.tree_svg("fd", E[4][2], bf="shown", hl=(10,), **kw), "LL סביב $20$"),
    (w.tree_svg("fe", E[5][0][0]["tree"], bf="shown", bad=(50,), tags={50: "z", 10: "y", 20: "x"}, **kw), "הכנסת $30$"),
    (w.tree_svg("ff", E[5][0][2]["tree"], bf="shown", hl=(20,), **kw), "LR, שלב 1: שמאלה סביב $10$"),
    (w.tree_svg("fg", E[5][2], bf="shown", hl=(20,), **kw), "LR, שלב 2: ימינה סביב $50$"),
    (w.tree_svg("fh", E[6][2], bf="shown", **kw), "אחרי $25$: העץ הסופי"),
])
SQ = w.seq("sq", SEQ)
KX = sorted(XSEQ)
kx = dict(keys=KX, step=92, rows=5)
FRX = w.frames("g", [
    (w.tree_svg("ga", X[2][2], bf="shown", **kx), "אחרי $3,1,7$"),
    (w.tree_svg("gb", X[5][2], bf="shown", **kx), "אחרי $0,6,9$"),
    (w.tree_svg("gc", X[8][2], bf="shown", **kx), "אחרי $5,8,10$: אין גלגולים"),
    (w.tree_svg("gd", XP, bf="shown", bad=(3,), tags={3: "z", 7: "y", 9: "x"}, **kx), "הכנסת $11$"),
    (w.tree_svg("ge", X[9][2], bf="shown", hl=(7,), **kx), "RR סביב $3$"),
])
SQX = w.seq("sx", XSEQ, size=34)


def at(pfx, i, n):
    """the key row: mark key i current, keys before it done"""
    return hide(*(f"{pfx}-c-{j}" for j in range(n) if j != i)) + show(f"{pfx}-c-{i}", *(f"{pfx}-d-{j}" for j in range(i)))


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכניס רצף שלם של מפתחות לעץ AVL ריק."),
    P("נעקוב אחרי העץ אחרי כל הכנסה, נספור גלגולים, ונענה על שאלות על העץ הסופי."),
    P("ובסוף נבנה עץ מסעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">A04 · עצי AVL</div><h1>הכנסת רצף מפתחות</h1>'
         '<p>אחת אחרי השנייה, עם ציור של העץ אחרי כל הכנסה: אין קיצורי דרך.</p>', layout="title")

idea = Scene("idea", "כללי העבודה", [
    P("שאלות רבות במבחן נותנות רצף מפתחות, ושואלות מי בשורש, כמה גלגולים היו, או איפה נמצא מפתח מסוים."),
    P("את התשובות אי אפשר לנחש. מכניסים את המפתחות אחד אחד, ומציירים את העץ אחרי כל הכנסה.", do=show("i-1")),
    P("כל הכנסה היא בדיוק המתכון מהרמה הקודמת: עלה חדש, עלייה לשורש, ותיקון של הצומת הנמוך ביותר שמופר.",
      do=show("i-2")),
    P("סופרים גלגול אחד לכל תיקון. גלגול כפול, LR או RL, נספר כגלגול **אחד**.", do=show("i-3")),
    P("ואחרי כל גלגול העץ משתנה. מעדכנים את הציור לפני שממשיכים למפתח הבא.", do=show("i-4"), hold=0.4),
], stage='<div class="stack"><div class="card plain" style="font-size:46px">מפתח ← עלה ← תיקון ← ציור חדש</div></div>',
   panel=st.card("i-1", "rule", "🔑 מכניסים אחד אחד, לפי הסדר")
         + st.card("i-2", "ex", "כל הכנסה: עלה, עלייה, תיקון $z$")
         + st.card("i-3", "rule", "🔑 גלגול כפול נספר כאחד")
         + st.card("i-4", "trap", "⚠️ אחרי גלגול מציירים מחדש"))

n = len(SEQ)
ex = Scene("ex", "רצף של שבעה", [
    P("הרצף שלנו: $50,20,80,10,5,30,25$, משמאל לימין.", do=show("sq"),
      say="הרצף שלנו: חמישים, עשרים, שמונים, עשר, חמש, שלושים, עשרים וחמש. משמאל לימין."),
    P("$50$ הוא השורש. $20$ משמאלו, $80$ מימינו. עץ מאוזן לגמרי.", do=at("sq", 2, n)),
    P("$10$ נתלה משמאל ל-$20$. גורמי האיזון אחת ואחת: עדיין תקין.", do=at("sq", 3, n) + hide("f-f0") + show("f-f1")),
    P("$5$ נתלה משמאל ל-$10$. עכשיו $20$ בשתיים, וגם השורש $50$.", do=at("sq", 4, n) + hide("f-f1") + show("f-f2")),
    P("הנמוך ביותר הוא $20$. הילד $10$ נוטה שמאלה: LL, גלגול ימינה סביב $20$.", do=show("e-1")),
    P("$10$ עולה, עם $5$ ו-$20$. גלגול ראשון.", do=hide("f-f2") + show("f-f3")),
    P("עכשיו $30$. הוא גדול מ-$10$ ומ-$20$, ולכן נתלה מימין ל-$20$.", do=at("sq", 5, n) + hide("f-f3") + show("f-f4")),
    P("$10$ ו-$20$ במינוס אחת. והשורש $50$: שמאל בגובה שתיים, ימין בגובה אפס. גורם שתיים.", do=show("e-2")),
    P("$z$ הוא השורש. הילד הכבד $10$ נוטה **ימינה**: זיגזג, LR, והנכד $x$ הוא $20$."),
    P("שמאלה סביב $10$.", do=hide("f-f4") + show("f-f5")),
    P("ואז ימינה סביב $50$. $20$ עולה לשורש. גלגול שני.", do=hide("f-f5") + show("f-f6")),
    P("ולבסוף $25$, משמאל ל-$30$. אין הפרה.", do=at("sq", 6, n) + hide("f-f6") + show("f-f7", "sq-d-6")),
    P("והתשובות: שני גלגולים. השורש הוא $20$, לא $50$ שהתחיל שם. ו-$30$, שגרם לגלגול, בכלל לא עלה.",
      do=show("e-r"), hold=0.3),
    P("המלכודת: לצייר רק את העץ הסופי בראש, בלי השלבים. ככה מפספסים גלגולים, ומקבלים שורש לא נכון.",
      do=show("e-t"), hold=0.4),
], stage=f'<div class="stack">{SQ}{FR}</div>',
   panel=st.card("e-1", "ex", "הכנסת $5$: LL סביב $20$")
         + st.card("e-2", "ex", "הכנסת $30$: LR סביב $50$")
         + st.card("e-r", "rule", "🔑 $2$ גלגולים, השורש $20$")
         + st.card("e-t", "trap", "⚠️ לא מדלגים על שלבים"))

nx = len(XSEQ)
STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>פרטו את כל שלבי הבנייה של עץ AVL עבור הנתונים '
        '$3,1,7,0,6,9,5,8,10,11$ (משמאל לימין).</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: לבנות עץ AVL מעשרה מפתחות, ולפרט את כל השלבים.", do=show("sx")),
    P("$3$ בשורש, $1$ משמאל, $7$ מימין.", do=at("sx", 2, nx)),
    P("$0$ מתחת ל-$1$. $6$ ו-$9$ מתחת ל-$7$. עדיין אין שום הפרה.", do=at("sx", 5, nx) + hide("g-f0") + show("g-f1")),
    P("$5$ מתחת ל-$6$, ו-$8$ ו-$10$ מתחת ל-$9$. בכל צומת ההפרש לכל היותר אחת.",
      do=at("sx", 8, nx) + hide("g-f1") + show("g-f2", "x-1")),
    P("אז תשעה מפתחות בלי אף גלגול. ועכשיו $11$: הגדול מכולם, ונתלה מימין ל-$10$.",
      do=at("sx", 9, nx) + hide("g-f2") + show("g-f3")),
    P("עולים: $10$ ו-$9$ במינוס אחת. $7$: שמאל בגובה אחת, ימין בגובה שתיים, גם מינוס אחת. תקין."),
    P("והשורש $3$: שמאל בגובה אחת, ימין בגובה שלוש. גורם איזון מינוס שתיים.", do=show("x-2")),
    P("$z$ הוא $3$, והילד הכבד $7$ נוטה ימינה, כמוהו: RR. גלגול יחיד שמאלה סביב $3$."),
    P("$7$ עולה לשורש. $3$ יורד להיות הילד השמאלי שלו.", do=hide("g-f3") + show("g-f4", "sx-d-9")),
    P("ו-$6$, שהיה הילד השמאלי של $7$, עובר להיות הילד הימני של $3$.", do=show("x-r"), hold=0.3),
    P("המלכודת: לראות זיגזג, כי $6$ תלוי בצד השמאלי של $7$. אבל קובע גורם האיזון של $7$, והוא מינוס אחת.",
      do=show("x-t")),
    P("ולכן זה גלגול יחיד. העץ הסופי: $7$ בשורש, בגובה שלוש.", hold=0.5),
], stage=f'<div class="stack">{SQX}{FRX}</div>',
   panel=STEM
         + st.card("x-1", "ex", "$9$ מפתחות: $0$ גלגולים")
         + st.card("x-2", "ex", "הכנסת $11$: $B(3)=1-3=-2$")
         + st.card("x-r", "rule", "🔑 RR סביב $3$; $6$ עובר אל $3$")
         + st.card("x-t", "trap", "⚠️ $B(7)=-1$: לא זיגזג"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מכניסים מפתח אחד בכל פעם, לפי הסדר, ומציירים את העץ אחרי כל הכנסה.", do=show("r-1")),
    P("בכל הכנסה מתקנים רק את הצומת הנמוך ביותר שמופר, וסופרים גלגול כפול כאחד.", do=show("r-2")),
    P("ועונים רק מהעץ הסופי: השורש, העלים והעומקים משתנים אחרי כל גלגול.", do=show("r-3")),
    P("ברמה הבאה נעבור למחיקה. נתראה שם.", hold=0.6),
], stage=f'<div class="stack">{w.tree_svg("rz", E[6][2], bf="shown", step=125)}</div>',
   panel=st.card("r-1", "rule", "🔑 אחד אחד, עם ציור")
         + st.card("r-2", "rule", "🔑 תיקון הנמוך ביותר; כפול = אחד")
         + st.card("r-3", "trap", "⚠️ עונים מהעץ הסופי"))

VIDEO = Video("A04", "avl", "הכנסת רצף מפתחות", [title, idea, ex, exam, recap], bank={"21B-A-Q3a": None})
