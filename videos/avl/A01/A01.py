# -*- coding: utf-8 -*-
"""A01 · גובה וגורם איזון — video script (build: tools/video/vid.py A01).

Source: courses/avl/C01.js (lesson + goal). Exam anchor: 21S-A-Q3a (one node of an AVL tree stores a wrong balance
factor: find it with a postorder that returns heights, O(N)), an open question no guided quiz uses. Part b of the same
question (21S-A-Q3b) is the A02 anchor and is not touched here.
Worked examples are new trees: 40(20,60(50,.)) (the idea), 50(30(20,40(35,.)),70(.,80)) (an AVL tree, bottom up) and
30(20(10,25),40(.,50(45,.))) (root balanced, but 40 has B=-2). The exam demo tree is 60(30(15,45(40,50)),80(70,.))
with a wrong stored factor at 80.
Avoided on purpose: every C01 quiz tree (8(4(2,.),12(.,16(.,20))), 10(5(2(1,.),.),20), 10(5,20(.,30(.,40))),
10(5(.,7),20(15,30)), 10(5,20(15(12,.),.)), 10(5(2,.),.), 16(8(4,.),24(.,32))) and the lesson tree 20(10(5,.),30).
Every height and factor drawn is recomputed from the tree (w_avl / ref_avl); the exam algorithm is run and asserted.
"""
import random
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A

# ---------------------------------------------------------------- trees (verified)
T0 = w.tree("40(20,60(50,.))")
T1 = w.tree("50(30(20,40(35,.)),70(.,80))")
T2 = w.tree("30(20(10,25),40(.,50(45,.)))")
TX = w.tree("60(30(15,45(40,50)),80(70,.))")
H0, H1, H2, HX = w.hb(T0), w.hb(T1), w.hb(T2), w.hb(TX)
assert H0 == {40: (2, -1), 20: (0, 0), 60: (1, 1), 50: (0, 0)}
assert H1 == {50: (3, 1), 30: (2, -1), 20: (0, 0), 40: (1, 1), 35: (0, 0), 70: (1, -1), 80: (0, 0)}
assert A.is_avl(T1)
assert H2[30] == (3, -1) and H2[40] == (2, -2) and H2[50] == (1, 1) and H2[20] == (1, 0)
assert not A.is_avl(T2) and [k for k, (_, b) in H2.items() if abs(b) >= 2] == [40]
assert A.is_avl(TX) and HX[80] == (1, 1)

# exam 21S-A-Q3a: stored factors, exactly one wrong; postorder returning heights finds it in one pass
Q = BANK["21S-A-Q3a"]
assert "POSTORDER" in Q["solution"] and "O(N)" in Q["solution"] and Q["contextId"] == "21S-A-c3"
STORED = {k: b for k, (_, b) in HX.items()}
STORED[80] = 0                                   # the one wrong field (true value: 1)


def find_wrong(n, stored, visits):
    """postorder: returns (height, wrong node or None); one visit per node"""
    if n is None:
        return -1, None
    hl, wl = find_wrong(n.l, stored, visits)
    hr, wr = find_wrong(n.r, stored, visits)
    visits.append(n.k)
    bad = wl if wl is not None else wr if wr is not None else (n.k if hl - hr != stored[n.k] else None)
    return 1 + max(hl, hr), bad


VIS = []
assert find_wrong(TX, STORED, VIS) == (3, 80)
assert VIS == [15, 40, 50, 45, 30, 70, 80, 60]
rng = random.Random(7)
for _ in range(300):                             # random AVL trees, one corrupted field: always found, n visits
    t = A.build(rng.sample(range(200), rng.randint(2, 40))).root
    st_ = {k: b for k, (_, b) in w.hb(t).items()}
    k = rng.choice(list(st_))
    st_[k] += rng.choice([-1, 1])
    v = []
    assert find_wrong(t, st_, v)[1] == k and len(v) == A.size(t)

# ---------------------------------------------------------------- stage parts
S0 = w.tree_svg("t0", T0, heights="hidden", step=150)
S1 = w.tree_svg("t1", T1, heights="hidden", step=125)
S2 = w.tree_svg("t2", T2, heights="hidden", step=125)
SX = w.tree_svg("tx", TX, bf="shown", bf_vals=STORED, step=120)

title = Scene("title", "", [
    P("בסרטון הזה נלמד לחשב גובה וגורם איזון של כל צומת בעץ."),
    P("ובעזרתם נחליט אם עץ חיפוש הוא עץ AVL."),
    P("בסוף נפתור סעיף אמיתי ממבחן: למצוא צומת שגורם האיזון שלו שמור לא נכון.", hold=0.4),
], stage='<div class="kicker">A01 · עצי AVL</div><h1>גובה וגורם איזון</h1>'
         '<p>גובה של כל צומת, גורם איזון של כל צומת, והחלטה: האם העץ הוא AVL.</p>', layout="title")

idea = Scene("idea", "ההגדרות", [
    P("עץ AVL הוא עץ חיפוש שלא מתארך לשרשרת: בכל צומת, שני תתי העצים כמעט באותו גובה.", do=show("t0")),
    P("**גובה** של צומת הוא מספר הקשתות במסלול הארוך ביותר ממנו למטה. לכן עלה הוא בגובה אפס.",
      do=show("t0-ht-20", "t0-ht-50", "d-1")),
    P("ועץ ריק, ילד שחסר, נחשב בגובה מינוס אחת.", do=show("d-2")),
    P("גובה של צומת פנימי הוא אחת ועוד הגובה של הילד הגבוה יותר. כאן $60$ בגובה אחת, ו-$40$ בגובה שתיים.",
      do=show("t0-ht-60", "t0-ht-40", "d-3")),
    P("**גורם איזון** של צומת הוא הגובה של הילד השמאלי, פחות הגובה של הילד הימני.", do=show("d-4")),
    P("ב-$60$: שמאל בגובה אפס, ימין חסר, מינוס אחת. אפס פחות מינוס אחת זה אחת.", do=show("t0-b-60", "t0-b-50", "t0-b-20")),
    P("ובשורש $40$: שמאל בגובה אפס, ימין בגובה אחת. אפס פחות אחת, מינוס אחת.", do=show("t0-b-40")),
    P("והכלל: עץ הוא AVL אם ורק אם בכל צומת גורם האיזון הוא מינוס אחת, אפס או אחת.", do=show("d-r"), hold=0.4),
], stage=S0,
   panel=st.card("d-1", "ex", "עלה: גובה $0$")
         + st.card("d-2", "ex", "עץ ריק (ילד חסר): גובה $-1$")
         + st.card("d-3", "ex", "$h(v)=1+\\max(h_L,h_R)$")
         + st.card("d-4", "rule", "🔑 $B(v)=h(\\mathrm{left})-h(\\mathrm{right})$")
         + st.card("d-r", "rule", "🔑 AVL ⟺ בכל צומת $B\\in\\{-1,0,1\\}$"))

ex1 = Scene("ex1", "מלמטה למעלה", [
    P("הנה עץ עם שבעה צמתים. האם הוא AVL? עובדים מלמטה למעלה.", do=show("t1")),
    P("קודם העלים: $20$, $35$ ו-$80$. כולם בגובה אפס, וגורם האיזון שלהם אפס.",
      do=show("t1-ht-20", "t1-ht-35", "t1-ht-80", "t1-b-20", "t1-b-35", "t1-b-80")),
    P("עכשיו $40$: יש לו רק ילד שמאלי, בגובה אפס. לכן הגובה שלו אחת.", do=show("t1-ht-40")),
    P("וגורם האיזון: אפס פחות מינוס אחת, כלומר אחת. תקין.", do=show("t1-b-40")),
    P("באותו אופן $70$: ילד ימני בלבד. הגובה אחת, וגורם האיזון מינוס אחת פחות אפס, מינוס אחת.",
      do=show("t1-ht-70", "t1-b-70")),
    P("עכשיו $30$: שמאל בגובה אפס, ימין בגובה אחת. הגובה שתיים, וגורם האיזון מינוס אחת.",
      do=show("t1-ht-30", "t1-b-30")),
    P("ובשורש $50$: שמאל בגובה שתיים, ימין בגובה אחת. הגובה שלוש, וגורם האיזון אחת.",
      do=show("t1-ht-50", "t1-b-50", "a-1")),
    P("כל שבעת הגורמים הם מינוס אחת, אפס או אחת. לכן העץ הזה **הוא** עץ AVL.", do=show("a-r"), hold=0.3),
    P("והטעות הנפוצה: לתת לעלה גובה אחת, או לילד חסר גובה אפס. אז כל המספרים זזים.", do=show("a-t"), hold=0.4),
], stage=S1,
   panel=st.card("a-1", "ex", "סדר החישוב: $20,35,80 \\to 40,70 \\to 30 \\to 50$")
         + st.card("a-r", "rule", "🔑 כל הגורמים ב-$\\{-1,0,1\\}$: העץ AVL")
         + st.card("a-t", "trap", "⚠️ עלה בגובה $0$, ילד חסר $-1$"))

ex2 = Scene("ex2", "השורש לא מספיק", [
    P("עץ שני. הפעם נתחיל דווקא מהשורש, כי שם רוב האנשים מסתכלים.", do=show("t2")),
    P("לשורש $30$: הילד השמאלי $20$ בגובה אחת, והילד הימני $40$ בגובה שתיים.",
      do=show("t2-ht-20", "t2-ht-40", "t2-hl-30")),
    P("אחת פחות שתיים זה מינוס אחת. השורש מאוזן.", do=show("t2-b-30")),
    P("אבל זה עוד לא אומר כלום. נבדוק את כל השאר.", do=hide("t2-hl-30") + show("t2-ht-10", "t2-ht-25", "t2-ht-45",
                                                                              "t2-b-10", "t2-b-25", "t2-b-45", "t2-b-20")),
    P("$50$ בגובה אחת, עם ילד שמאלי בלבד: גורם איזון אחת. תקין.", do=show("t2-ht-50", "t2-b-50")),
    P("ועכשיו $40$: אין לו ילד שמאלי, מינוס אחת. והילד הימני $50$ בגובה אחת.", do=show("t2-bad-40")),
    P("מינוס אחת פחות אחת זה מינוס שתיים. כאן האיזון מופר.", do=show("t2-b-40", "b-1")),
    P("לכן העץ הזה **אינו** AVL, למרות שהשורש מאוזן לגמרי.", do=show("b-r"), hold=0.3),
    P("המלכודת: לבדוק רק את השורש. צריך לעבור על **כל** הצמתים.", do=show("b-t"), hold=0.4),
], stage=S2,
   panel=st.card("b-1", "ex", "$B(40)=-1-1=-2$")
         + st.card("b-r", "rule", "🔑 צומת אחד עם $|B|=2$: העץ לא AVL")
         + st.card("b-t", "trap", "⚠️ שורש מאוזן לא מבטיח עץ AVL"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>בעץ AVL כל צומת שומר שדה עם גורם האיזון שלו. '
        'בצומת אחד בדיוק השדה שגוי. מצאו אותו; מהו זמן הריצה?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: בכל צומת של עץ AVL שמור שדה עם גורם האיזון שלו."),
    P("בדיוק בצומת אחד השדה שגוי. צריך אלגוריתם שמוצא אותו, וזמן הריצה שלו.", do=show("tx")),
    P("כדי לבדוק צומת צריך את הגבהים של שני הילדים, ולכן סורקים ב-postorder: שמאל, ימין, ורק בסוף הצומת.",
      do=show("x-1")),
    P("כל קריאה רקורסיבית מחזירה את הגובה של תת העץ שלה. ילד חסר מחזיר מינוס אחת."),
    P("בצומת עצמו: הגובה הוא אחת ועוד המקסימום של שני הגבהים שחזרו, וההפרש ביניהם הוא גורם האיזון האמיתי."),
    P("נריץ על העץ. $15$, $40$, $50$ ו-$45$: השדות מתאימים.", do=show("tx-hl-15", "tx-hl-40", "tx-hl-50", "tx-hl-45")),
    P("$30$: שמאל בגובה אפס, ימין בגובה אחת. מינוס אחת, כמו השדה. גם $70$ תקין.", do=show("tx-hl-30", "tx-hl-70")),
    P("ב-$80$: ילד שמאלי בגובה אפס, ימין חסר. ההפרש הוא אחת, אבל בשדה כתוב אפס. מצאנו אותו.",
      do=show("tx-bad-80")),
    P("זמן הריצה: כל צומת מבוקר פעם אחת, ובכל צומת עבודה קבועה. לכן $O(n)$.", do=show("x-r"), hold=0.3,
      say="זמן הריצה: כל צומת מבוקר פעם אחת, ובכל צומת עבודה קבועה. לכן אוֹ של אֶן."),
    P("המלכודת: לחשב בכל צומת את הגובה מחדש, בסריקה נפרדת. זה כבר יותר מ-$O(n)$.", do=show("x-t"), hold=0.5,
      say="המלכודת: לחשב בכל צומת את הגובה מחדש, בסריקה נפרדת. זה כבר יותר מאוֹ של אֶן."),
], stage=SX,
   panel=STEM
         + st.card("x-1", "ex", "postorder: מחזירים $1+\\max(h_L,h_R)$, ומשווים $h_L-h_R$ לשדה")
         + st.card("x-r", "rule", "🔑 סריקה אחת: $O(n)$")
         + st.card("x-t", "trap", "⚠️ חישוב גובה מחדש בכל צומת: יקר מדי"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: עלה בגובה אפס, ילד חסר בגובה מינוס אחת, וגובה של צומת הוא אחת ועוד הגובה של הילד הגבוה.",
      do=show("r-1")),
    P("גורם האיזון הוא שמאל פחות ימין, ועובדים מלמטה למעלה.", do=show("r-2")),
    P("עץ הוא AVL רק אם בכל הצמתים, לא רק בשורש, גורם האיזון הוא מינוס אחת, אפס או אחת.", do=show("r-3")),
    P("ברמה הבאה נלמד לתקן צומת שהאיזון בו הופר, בעזרת גלגולים. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$B(v)=h(\\mathrm{left})-h(\\mathrm{right})$</div></div>',
   panel=st.card("r-1", "rule", "🔑 עלה $0$, ריק $-1$, $h=1+\\max$")
         + st.card("r-2", "rule", "🔑 $B$ = שמאל פחות ימין, מלמטה למעלה")
         + st.card("r-3", "trap", "⚠️ בודקים את כל הצמתים"))

VIDEO = Video("A01", "avl", "גובה וגורם איזון", [title, idea, ex1, ex2, exam, recap], bank={"21S-A-Q3a": None})
