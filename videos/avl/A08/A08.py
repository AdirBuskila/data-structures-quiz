# -*- coding: utf-8 -*-
"""A08 · מבחן גמר: עצי AVL — boss walkthrough (build: tools/video/vid.py A08).

Source: courses/avl/C08.js (boss). Three exam items, none of them a boss-quiz id:
  25A-A-Q1a  preorder of an AVL tree with the first key X erased; which X is possible (MCQ, key c = 30)
  25S-B-Q2a  insert 80,30,70,90,75,2,100 into the given tree 10(5,20(15,40)) (RR at 10, RL at 40)
  SAMP-1-Q1b insert a key smaller than all and delete it again: is the tree T back? (false; the bank's counterexample
             10(8(7,.),11) with x = 6)
Avoided on purpose: 21B-B-Q3a (delete-min in Fibonacci tree F10), planned as a candidate, is a content twin of the
C07-Q2 quiz (delete-min rotations in a Fibonacci tree) and of boss 25B-A-Q5c, so it is not used. Also avoided: the six
boss ids (24B-A-Q26, 24B-B-Q20, 24B-A-Q1, 24S-A-Q21, 24B-B-Q3, 25B-A-Q5c) and their numeric variants (24B-A-Q2–6,
24B-A-Q27–30, 24B-B-Q1–4, 24B-B-Q17–19, 24S-A-Q4/Q47), and every C01–C07 quiz case.
Every tree, verdict and rotation is computed with ref_avl (w_avl.op) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A


def bst_from(seq):
    root = None

    def ins(n, k):
        if n is None:
            return A.Node(k)
        if k < n.k:
            n.l = ins(n.l, k)
        else:
            n.r = ins(n.r, k)
        A.upd(n)
        return n
    for k in seq:
        root = ins(root, k)
    return root


# ---------------------------------------------------------------- Q1: 25A-A-Q1a
Q1 = BANK["25A-A-Q1a"]
REST = [16, 10, 8, 5, 12, 20, 25, 35, 32, 31, 42]
assert "$X,16,10,8,5,12,20,25,35,32,31,42$" in Q1["question"] and Q1["correctId"] == "c"
OPTS = {o["id"]: int(o["value"]) for o in Q1["options"]}
assert OPTS == {"a": 15, "b": 19, "c": 30, "d": 36}
VERD = {}
for oid, x in OPTS.items():
    t = bst_from([x] + REST)
    VERD[oid] = (A.preorder(t) == [x] + REST, A.is_avl(t))
assert VERD == {"a": (False, False), "b": (True, False), "c": (True, True), "d": (True, False)}
T19, T30, T36 = bst_from([19] + REST), bst_from([30] + REST), bst_from([36] + REST)
assert A.fmt(T30) == "30(16(10(8(5,.),12),20(.,25)),35(32(31,.),42))"
assert A.fmt(T19) == "19(16(10(8(5,.),12),.),20(.,25(.,35(32(31,.),42))))" and w.hb(T19)[16] == (3, 3)
assert w.hb(T19)[10][0] == 2 and w.hb(T36)[36] == (6, 5) and w.hb(T36)[42][0] == 0
assert w.hb(T30)[30][1] == 1

# ---------------------------------------------------------------- Q2: 25S-B-Q2a
Q2 = BANK["25S-B-Q2a"]
assert Q2["image"] == "images/exams/25S-B-Q2a.png" and "$80, 30, 70, 90, 75, 2, 100$" in Q2["question"]
START = "10(5,20(15,40))"                                                         # read off the figure
SEQ = [80, 30, 70, 90, 75, 2, 100]
cur, STEPS = w.tree(START), []
for k in SEQ:
    s, r, cur = w.op(cur, "insert", k)
    STEPS.append((s, r, cur))
assert [r for _, r, _ in STEPS] == [[("RR", 10)], [], [], [], [("RL", 40)], [], []]
assert A.fmt(STEPS[0][0][0]["tree"]) == "10(5,20(15,40(.,80)))" and A.fmt(STEPS[0][2]) == "20(10(5,15),40(.,80))"
H80 = w.hb(STEPS[0][0][0]["tree"])
assert {k for k, (_, b) in H80.items() if abs(b) > 1} == {10} and H80[20][1] == -1 and H80[40][1] == -1
assert A.fmt(STEPS[3][2]) == "20(10(5,15),40(30,80(70,90)))"
H75 = w.hb(STEPS[4][0][0]["tree"])
assert {k for k, (_, b) in H75.items() if abs(b) > 1} == {20, 40} and H75[40][0] < H75[20][0]   # 40 is the lowest violated
assert H75[80][1] == 1 and H75[70][1] == -1
assert A.fmt(STEPS[4][0][2]["tree"]) == "20(10(5,15),40(30,70(.,80(75,90))))"
assert A.fmt(STEPS[4][2]) == "20(10(5,15),70(40(30,.),80(75,90)))"
FINAL = STEPS[6][2]
assert A.fmt(FINAL) == "20(10(5(2,.),15),70(40(30,.),80(75,90(.,100))))"
assert "20(10(5(2,.),15),70(40(30,.),80(75,90(.,100))))" in Q2["solution"]

# ---------------------------------------------------------------- Q3: SAMP-1-Q1b
Q3 = BANK["SAMP-1-Q1b"]
assert Q3.get("verdict") is False and "$x=6$" in Q3["solution"]
T3 = "10(8(7,.),11)"
S3i, R3i, F3i = w.op(T3, "insert", 6)
S3d, R3d, F3d = w.op(F3i, "delete", 6)
assert R3i == [("LL", 8)] and A.fmt(F3i) == "10(7(6,8),11)"
assert R3d == [] and A.fmt(F3d) == "10(7(.,8),11)" != T3 and A.is_avl(w.tree(T3))
# and the claim does hold when no rotation happens: 10(8,11) + 6 - 6 gives it back
assert A.fmt(w.op(w.op("10(8,11)", "insert", 6)[2], "delete", 6)[2]) == "10(8,11)"

# ---------------------------------------------------------------- stage parts
OPTS_HTML = st.options("q1", [(oid, f"${x}$") for oid, x in OPTS.items()],
                       notes={"a": "לא עץ חיפוש", "b": "$B(16)=3$", "c": "AVL", "d": "$B(36)=5$"})
P30 = w.tree_svg("t30", T30, bf="hidden", step=74, dy=92)
SEQ1 = w.seq("s1", ["X"] + REST, size=30)

K2 = sorted(set(A.inorder(FINAL)))
k2 = dict(keys=K2, step=78, rows=5, bf="shown", dy=94)
FR2 = w.frames("f2", [
    (w.tree_svg("f2a", w.tree(START), **k2), "העץ הנתון"),
    (w.tree_svg("f2b", STEPS[0][0][0]["tree"], bad=(10,), tags={10: "z", 20: "y", 40: "x"}, **k2), "הכנסת $80$"),
    (w.tree_svg("f2c", STEPS[0][2], hl=(20,), **k2), "RR סביב $10$"),
    (w.tree_svg("f2d", STEPS[3][2], **k2), "אחרי $30,70,90$"),
    (w.tree_svg("f2e", STEPS[4][0][0]["tree"], bad=(40,), tags={40: "z", 80: "y", 70: "x"}, **k2), "הכנסת $75$"),
    (w.tree_svg("f2f", STEPS[4][0][2]["tree"], hl=(70,), **k2), "RL, שלב 1: ימינה סביב $80$"),
    (w.tree_svg("f2g", STEPS[4][2], hl=(70,), **k2), "RL, שלב 2: שמאלה סביב $40$"),
    (w.tree_svg("f2h", FINAL, **k2), "אחרי $2,100$: העץ הסופי"),
])
FR2B = w.frames("g2", [
    (w.tree_svg("g2e", STEPS[4][0][0]["tree"], bad=(40,), tags={40: "z", 80: "y", 70: "x"}, **k2), "הכנסת $75$"),
    (w.tree_svg("g2f", STEPS[4][0][2]["tree"], hl=(70,), **k2), "RL, שלב 1: ימינה סביב $80$"),
    (w.tree_svg("g2g", STEPS[4][2], hl=(70,), **k2), "RL, שלב 2: שמאלה סביב $40$"),
    (w.tree_svg("g2h", FINAL, **k2), "אחרי $2,100$: העץ הסופי"),
])
SQ2 = w.seq("s2", SEQ, size=34)
SQ2B = w.seq("s3", SEQ, size=34)
FIG2 = st.raster("fig2", "images/exams/25S-B-Q2a.png", 220, (762, 512)).replace('class="raster"', 'class="raster h"')

K3 = [6, 7, 8, 10, 11]
k3 = dict(keys=K3, step=120, rows=3, bf="shown")
FR3 = w.frames("f3", [
    (w.tree_svg("f3a", w.tree(T3), **k3), "העץ $T$"),
    (w.tree_svg("f3b", S3i[0]["tree"], bad=(8,), **k3), "הכנסת $6$: $B(8)=2$"),
    (w.tree_svg("f3c", F3i, hl=(7,), **k3), "LL סביב $8$"),
    (w.tree_svg("f3d", F3d, hl=(7,), **k3), "הוצאת $6$: לא $T$"),
])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה מבחן הגמר של עצי AVL. נעבור יחד על שלוש שאלות אמיתיות מהמבחנים."),
    P("preorder עם מפתח חסר, רצף הכנסות לעץ נתון, וטענה על הכנסה ומחיקה."),
    P("בכל אחת נראה את הדרך, ואת המלכודת שהכינו לנו.", hold=0.4),
], stage='<div class="kicker">A08 · עצי AVL</div><h1>מבחן גמר: עצי AVL</h1>'
         '<p>שלוש שאלות ממבחנים: preorder, רצף הכנסות, והכנסה ומחיקה של אותו מפתח.</p>', layout="title")

STEM1 = (f'<div class="qstem"><span class="qid">{Q1["id"]}</span>בסריקת preorder של עץ AVL נמחק המספר הראשון. '
         'מה הערך שיכול להופיע ב-$X$?</div>')
q1 = Scene("q1", "preorder חסר", [
    P("שאלה ראשונה: נתונה סריקת preorder של עץ AVL, אבל המספר הראשון נמחק. מה יכול להיות $X$?",
      do=show("s1"), say="שאלה ראשונה: נתונה סריקת preorder של עץ אֵיי וִי אֶל, אבל המספר הראשון נמחק. מה יכול להיות אִקְס?"),
    P("$X$ הוא השורש. אחריו באים כל הקטנים ממנו, ורק אחריהם כל הגדולים ממנו.", do=show("q1-opts"),
      say="אִקְס הוא השורש. אחריו באים כל הקטנים ממנו, ורק אחריהם כל הגדולים ממנו."),
    P("$15$: המספר הבא, $16$, גדול ממנו, אז השמאל ריק. אבל אחר כך מופיע $10$, קטן מ-$15$, בצד הימני. לא עץ חיפוש.",
      do=show("q1-x-a", "q1-n-a")),
    P("$19$: אחריו $16,10,8,5,12$, כולם קטנים ממנו, ואז רק גדולים. עץ חיפוש תקין.",
      say="תשע עשרה: אחריו שש עשרה, עשר, שמונה, חמש, שתים עשרה, כולם קטנים ממנו, ואז רק גדולים. עץ חיפוש תקין."),
    P("אבל ל-$16$ אין ילד ימני, ומתחתיו $10$ בגובה שתיים. גורם האיזון שלו שלוש.", do=show("q1-x-b", "q1-n-b")),
    P("$36$: עץ חיפוש, אבל מימין יש רק $42$, ומשמאל עשרה מפתחות. בשורש גורם חמש.", do=show("q1-x-d", "q1-n-d")),
    P("ו-$30$: משמאל שבעה מפתחות, מימין ארבעה. נבנה את העץ ונבדוק כל צומת.", do=show("t30w")),
    P("כל הגורמים מינוס אחת, אפס או אחת. לכן $X$ הוא $30$.",
      do=show(*[f"t30-b-{k}" for k in A.inorder(T30)], "q1-ok-c", "q1-n-c"),
      say="כל הגורמים מינוס אחת, אפס או אחת. לכן אִקְס הוא שלושים."),
    P("המלכודת: לבדוק רק שזה עץ חיפוש. שלוש מתוך ארבע התשובות נותנות עץ חיפוש, ורק אחת מאוזנת.", hold=0.5),
], stage=f'<div class="stack">{SEQ1}<div id="t30w" class="h">{P30}</div></div>',
   panel=STEM1 + OPTS_HTML)

STEM2 = (f'<div class="qstem"><span class="qid">{Q2["id"]}</span>הכניסו לעץ ה-AVL הנתון את המפתחות '
         '$80,30,70,90,75,2,100$ (משמאל לימין), ותארו את כל השלבים.</div>')
n2 = len(SEQ)


def at(pfx, i, n):
    return hide(*(f"{pfx}-c-{j}" for j in range(n) if j != i)) + show(f"{pfx}-c-{i}", *(f"{pfx}-d-{j}" for j in range(i)))


q2 = Scene("q2", "רצף לעץ נתון", [
    P("שאלה שנייה: נתון עץ AVL קטן, ומכניסים אליו שבעה מפתחות, אחד אחד.", do=show("fig2")),
    P("$80$ נתלה מימין ל-$40$. ב-$40$ וב-$20$ מינוס אחת, אבל בשורש $10$: שמאל אפס, ימין שתיים.",
      do=at("s2", 0, n2) + hide("f2-f0") + show("f2-f1")),
    P("$20$ נוטה ימינה, כמו השורש: RR. גלגול שמאלה סביב $10$, ו-$20$ עולה לשורש.",
      do=hide("f2-f1") + show("f2-f2", "y-1")),
    P("$30$, $70$ ו-$90$ נכנסים בלי הפרה: $30$ משמאל ל-$40$, ו-$70$ ו-$90$ מתחת ל-$80$.",
      do=at("s2", 3, n2) + hide("f2-f2") + show("f2-f3")),
], stage=f'<div class="stack">{SQ2}{FR2}</div>',
   panel=STEM2 + FIG2
         + st.card("y-1", "ex", "$80$: RR סביב $10$"))

q2b = Scene("q2b", "רצף לעץ נתון: הכנסת 75", [
    P("עכשיו $75$: גדול מ-$70$, ונתלה מימין לו. $80$ מקבל אחת, ו-$40$: שמאל אפס, ימין שתיים.",
      do=at("s3", 4, n2)),
    P("$z$ הוא $40$. הילד הכבד $80$ נוטה **שמאלה**: זיגזג, RL, והנכד הוא $70$.", do=show("y-2")),
    P("ימינה סביב $80$.", do=hide("g2-f0") + show("g2-f1")),
    P("ושמאלה סביב $40$. $70$ עולה, $75$ עובר להיות ילד שמאלי של $80$.", do=hide("g2-f1") + show("g2-f2")),
    P("$2$ ו-$100$ נכנסים בלי הפרה. זה העץ הסופי, עם $20$ בשורש.",
      do=at("s3", 6, n2) + hide("g2-f2") + show("g2-f3", "s3-d-6", "y-r"), hold=0.3),
    P("המלכודת: להתחיל מעץ ריק במקום מהעץ הנתון, או לגלגל סביב השורש בהכנסת $75$. $z$ הוא $40$, הצומת הנמוך ביותר שמופר.",
      do=show("y-t"), hold=0.5),
], stage=f'<div class="stack">{SQ2B}{FR2B}</div>',
   panel=st.card("y-2", "ex", "$75$: RL סביב $40$")
         + st.card("y-r", "rule", "🔑 שני גלגולים; השורש $20$")
         + st.card("y-t", "trap", "⚠️ מתחילים מהעץ הנתון"))

STEM3 = (f'<div class="qstem"><span class="qid">{Q3["id"]}</span>נכון או לא: אם $x$ קטן מכל המפתחות בעץ $T$, '
         'אז אחרי הכנסת $x$ והוצאתו מתקבל שוב $T$.</div>')
q3 = Scene("q3", "הכנסה ואז מחיקה", [
    P("שאלה שלישית, נכון או לא נכון: מכניסים לעץ מפתח קטן מכולם, ומיד מוציאים אותו. האם חוזרים לאותו עץ?"),
    P("האינטואיציה אומרת כן: הוספנו עלה, ומחקנו אותו. אבל ההכנסה עלולה לגרום לגלגול."),
    P("נבדוק על העץ הקטן הזה. מכניסים $6$: הוא נתלה משמאל ל-$7$, ו-$8$ מקבל גורם שתיים.",
      do=hide("f3-f0") + show("f3-f1")),
    P("גלגול LL סביב $8$, ו-$7$ עולה, עם $6$ ו-$8$.", do=hide("f3-f1") + show("f3-f2")),
    P("עכשיו מוציאים את $6$. הוא עלה, ואחרי ההוצאה כל הגורמים תקינים. אין גלגול.", do=hide("f3-f2") + show("f3-f3")),
    P("אבל העץ שקיבלנו הוא לא $T$: מתחת ל-$10$ עומד עכשיו $7$, ולא $8$. לכן הטענה **לא נכונה**.",
      do=show("z-r"), say="אבל העץ שקיבלנו הוא לא טִי: מתחת לעשר עומד עכשיו שבע, ולא שמונה. לכן הטענה לא נכונה.",
      hold=0.3),
    P("המלכודת: לבדוק רק עצים שבהם ההכנסה לא מגלגלת. שם הטענה באמת מתקיימת, וזה מטעה.", do=show("z-t"), hold=0.5),
], stage=FR3,
   panel=STEM3
         + st.card("z-r", "rule", "🔑 לא נכון: גלגול בהכנסה לא מתבטל במחיקה")
         + st.card("z-t", "trap", "⚠️ דוגמה בלי גלגול לא מוכיחה כלום"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ב-preorder, בונים עץ חיפוש ובודקים איזון בכל צומת.", do=show("r-1")),
    P("ברצף הכנסות, מתחילים מהעץ הנתון, ומתקנים בכל הכנסה רק את הצומת הנמוך ביותר שמופר.", do=show("r-2")),
    P("ובטענות כלליות, מחפשים דוגמה נגדית קטנה, ומריצים אותה עד הסוף. בהצלחה במבחן.", do=show("r-3"), hold=0.6),
], stage=f'<div class="stack">{w.tree_svg("rz", FINAL, bf="shown", step=78, dy=94)}</div>',
   panel=st.card("r-1", "rule", "🔑 preorder: עץ חיפוש + איזון")
         + st.card("r-2", "rule", "🔑 רצף: מהעץ הנתון, $z$ הנמוך ביותר")
         + st.card("r-3", "rule", "🔑 טענה כללית: דוגמה נגדית קטנה"))

VIDEO = Video("A08", "avl", "מבחן גמר: עצי AVL", [title, q1, q2, q2b, q3, recap],
              bank={"25A-A-Q1a": "c", "25S-B-Q2a": None, "SAMP-1-Q1b": None})
