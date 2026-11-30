# -*- coding: utf-8 -*-
"""A07 · מחיקה עם הרבה גלגולים, ו-preorder — video script (build: tools/video/vid.py A07).

Source: courses/avl/C07.js (lesson + goal). Exam anchor: 22S-C-Q2a (give a height-4 AVL tree where deleting one key
causes two rotations), an open question no guided quiz uses. The official solution uses a Fibonacci tree; the video
answers with its own 13-node (not minimal, not Fibonacci) tree 50(30(10(.,20),40),100(80(70(60,.),90),120(110,130))):
deleting the leaf 40 gives LR at 30 and then RL at the root 50.
Worked example (preorder): new sequences 50,30,20,40,45,70,80 (yes), 50,30,40,20,70,80 (not a preorder of any BST) and
50,30,20,10,70,80 (a BST preorder, but B(30)=2).
Avoided on purpose: the C07 quiz trees (Fibonacci trees of height 4 and 6, deleting the minimum; the floor(h/2) count is
never stated), the C07-Q4 sequences (40,20,10,30,60,50,70,80 and its three variants), the preorder-insertion question
(10,5,3,15), the boss items 24B-B-Q3 (preorder) and 25B-A-Q5c (the "at most one rotation in a delete" claim is not
judged true/false on screen; the video only shows one delete with two rotations, the exam's own requirement).
Every tree, factor and rotation is computed with ref_avl (w_avl.op) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A


def bst_from(seq):
    """plain BST (no balancing) built by inserting seq in order"""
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


# ---------------------------------------------------------------- preorder examples (verified)
SQ1, SQ2, SQ3 = [50, 30, 20, 40, 45, 70, 80], [50, 30, 40, 20, 70, 80], [50, 30, 20, 10, 70, 80]
B1, B2, B3 = bst_from(SQ1), bst_from(SQ2), bst_from(SQ3)
assert A.fmt(B1) == "50(30(20,40(.,45)),70(.,80))" and A.preorder(B1) == SQ1 and A.is_avl(B1)
assert A.preorder(B2) == [50, 30, 20, 40, 70, 80] != SQ2
assert A.fmt(B3) == "50(30(20(10,.),.),70(.,80))" and A.preorder(B3) == SQ3 and not A.is_avl(B3)
assert w.hb(B3)[30][1] == 2 and w.hb(B1)[40][1] == -1 and w.hb(B1)[50][1] == 1

# ---------------------------------------------------------------- exam 22S-C-Q2a
Q = BANK["22S-C-Q2a"]
assert "$4$" in Q["question"] and "שני גלגולים" in Q["question"]
TX = "50(30(10(.,20),40),100(80(70(60,.),90),120(110,130)))"
T0 = w.tree(TX)
assert A.is_avl(T0) and A.true_height(T0) == 4 and A.size(T0) == 13 and A.size(T0) != A.N(4)   # not a minimal tree
SX, RX, FX = w.op(TX, "delete", 40)
assert RX == [("LR", 30), ("RL", 50)]
assert [s["kind"] for s in SX] == ["placed", "before", "mid", "after", "before", "mid", "after", "final"]
H0 = w.hb(SX[0]["tree"])
assert H0[30] == (2, 2) and H0[10][1] == -1 and H0[50][1] == -1 and {k for k, (_, b) in H0.items() if abs(b) > 1} == {30}
H3 = w.hb(SX[3]["tree"])
assert A.fmt(SX[3]["tree"]) == "50(20(10,30),100(80(70(60,.),90),120(110,130)))"
assert H3[20][0] == 1 and H3[100][0] == 3 and H3[50][1] == -2 and H3[100][1] == 1 and H3[80][1] == 1
assert A.fmt(SX[5]["tree"]) == "50(20(10,30),80(70(60,.),100(90,120(110,130))))"
assert A.fmt(FX) == "80(50(20(10,30),70(60,.)),100(90,120(110,130)))" and A.true_height(FX) == 3
# a delete never needs more than its path: every key of this tree, deleted alone, gives at most 2 rotations here
assert max(len(w.op(TX, "delete", k)[1]) for k in A.inorder(T0)) == 2

# ---------------------------------------------------------------- stage parts
K = A.inorder(T0)
kx = dict(keys=K, step=76, rows=5, bf="shown", dy=96)
FRX = w.frames("fx", [
    (w.tree_svg("fxa", T0, hl=(40,), **kx), "עץ בגובה $4$; מוחקים את $40$"),
    (w.tree_svg("fxb", SX[0]["tree"], bad=(30,), tags={30: "z", 10: "y", 20: "x"}, **kx), "$B(30)=2$"),
    (w.tree_svg("fxc", SX[3]["tree"], bad=(50,), tags={50: "z", 100: "y", 80: "x"}, **kx),
     "אחרי LR סביב $30$: $B(50)=-2$"),
    (w.tree_svg("fxd", SX[5]["tree"], hl=(80,), **kx), "RL, שלב 1: ימינה סביב $100$"),
    (w.tree_svg("fxe", FX, hl=(80, 20), **kx), "RL, שלב 2: שמאלה סביב $50$"),
])
FRY = w.frames("fy", [
    (w.tree_svg("fyc", SX[3]["tree"], bad=(50,), tags={50: "z", 100: "y", 80: "x"}, **kx),
     "אחרי LR סביב $30$: $B(50)=-2$"),
    (w.tree_svg("fyd", SX[5]["tree"], hl=(80,), **kx), "RL, שלב 1: ימינה סביב $100$"),
    (w.tree_svg("fye", FX, hl=(80, 20), **kx), "RL, שלב 2: שמאלה סביב $50$"),
])
KP = sorted(set(SQ1 + SQ2 + SQ3))
kp = dict(keys=KP, step=110, rows=4, bf="shown")
FRP = w.frames("fp", [
    (w.tree_svg("fpa", B1, **kp), "$50,30,20,40,45,70,80$"),
    (w.tree_svg("fpb", B2, **kp), "$50,30,40,20,70,80$"),
    (w.tree_svg("fpc", B3, bad=(30,), **kp), "$50,30,20,10,70,80$"),
])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה שמחיקה אחת יכולה לגרור גלגולים בכמה רמות."),
    P("ונלמד לבדוק אם סדרת מספרים יכולה להיות סריקת preorder של עץ AVL."),
    P("ובסוף נבנה בעצמנו עץ ממבחן, שבו מחיקה אחת גורמת לשני גלגולים.", hold=0.4),
], stage='<div class="kicker">A07 · עצי AVL</div><h1>מחיקה עם הרבה גלגולים, ו-preorder</h1>'
         '<p>למה במחיקה ממשיכים לעלות, ואיך מזהים preorder של עץ מאוזן.</p>', layout="title")

idea = Scene("idea", "למה במחיקה ממשיכים", [
    P("בהכנסה, גלגול מחזיר את תת העץ בדיוק לגובה שהיה לו קודם. לכן מעליו אין מה לתקן.", do=show("i-1")),
    P("במחיקה זה הפוך. תת העץ כבר התקצר באחת, וזה מה שגרם להפרש שתיים.", do=show("i-2")),
    P("והגלגול לא מחזיר את הגובה: הוא מקטין אותו באחת, בכל מקרה חוץ מהמקרה שבו הילד הכבד מאוזן.", do=show("i-3")),
    P("אז האב רואה תת עץ שהתקצר, ואולי גם בו נוצר הפרש שתיים. ואז גם האב שלו, וכן הלאה עד השורש.",
      do=show("i-r"), hold=0.4),
], stage='<div class="stack"><div class="card plain" style="font-size:46px">גלגול ← הגובה יורד ← האב בודק שוב</div></div>',
   panel=st.card("i-1", "ex", "הכנסה: הגלגול מחזיר את הגובה")
         + st.card("i-2", "ex", "מחיקה: תת העץ כבר התקצר")
         + st.card("i-3", "ex", "הגלגול מקטין את הגובה (אלא אם $B(y)=0$)")
         + st.card("i-r", "rule", "🔑 במחיקה: גלגול אפשרי בכל רמה בדרך למעלה"))

ex = Scene("ex", "preorder", [
    P("עכשיו נושא אחר. סריקת preorder רושמת את השורש, אחר כך את כל תת העץ השמאלי, ואחר כך את הימני."),
    P("בעץ חיפוש, הסדרה הזו קובעת את העץ: הראשון הוא השורש, אחריו הקטנים ממנו, ואחריהם הגדולים ממנו."),
    P("לכן המתכון: בונים עץ חיפוש רגיל, בלי גלגולים, על ידי הכנסה לפי סדר הסדרה."),
    P("משווים את ה-preorder שלו לסדרה, ובודקים את גורם האיזון בכל צומת.", do=show("p-2")),
    P("סדרה ראשונה: $50,30,20,40,45,70,80$. העץ הזה, וה-preorder שלו זהה לסדרה.",
      say="סדרה ראשונה: חמישים, שלושים, עשרים, ארבעים, ארבעים וחמש, שבעים, שמונים. העץ הזה, וה-preorder שלו זהה לסדרה."),
    P("כל הגורמים מינוס אחת, אפס או אחת. אז כן: זו סריקת preorder של עץ AVL.", do=show("p-4"), hold=0.3),
    P("סדרה שנייה: $50,30,40,20,70,80$. בעץ החיפוש $20$ קטן מ-$30$, ולכן הוא משמאל, ו-$40$ מימין.",
      do=hide("fp-f0") + show("fp-f1"),
      say="סדרה שנייה: חמישים, שלושים, ארבעים, עשרים, שבעים, שמונים. בעץ החיפוש עשרים קטן משלושים, ולכן הוא משמאל, וארבעים מימין."),
    P("אז ה-preorder של העץ מתחיל $50,30,20,40$, לא כמו הסדרה. היא לא preorder של אף עץ חיפוש.", do=show("p-5"),
      say="אז ה-preorder של העץ מתחיל חמישים, שלושים, עשרים, ארבעים, לא כמו הסדרה. היא לא preorder של אף עץ חיפוש."),
    P("סדרה שלישית: $50,30,20,10,70,80$. כאן ה-preorder מתאים, אבל ב-$30$ גורם האיזון שתיים.",
      do=hide("fp-f1") + show("fp-f2", "p-6"),
      say="סדרה שלישית: חמישים, שלושים, עשרים, עשר, שבעים, שמונים. כאן ה-preorder מתאים, אבל בשלושים גורם האיזון שתיים."),
    P("עץ חיפוש כן, AVL לא. המלכודת: לעצור אחרי הבדיקה הראשונה, ולשכוח לבדוק איזון.", do=show("p-t"), hold=0.4),
], stage=FRP,
   panel=st.card("p-2", "rule", "🔑 בונים עץ חיפוש לפי הסדר, משווים preorder, בודקים איזון")
         + st.card("p-4", "ex", "ראשונה: AVL ✓")
         + st.card("p-5", "ex", "שנייה: לא preorder ✗")
         + st.card("p-6", "ex", "שלישית: $B(30)=2$ ✗")
         + st.card("p-t", "trap", "⚠️ שתי הבדיקות, לא אחת"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>תנו דוגמה לעץ AVL בגובה $4$, כך שהוצאת אחד המפתחות '
        'תגרום לשני גלגולים. הדגימו את ההוצאה.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: לתת דוגמה לעץ AVL בגובה ארבע, שבו מחיקה של מפתח אחד גורמת לשני גלגולים."),
    P("הרעיון: צריך תת עץ שיתקצר אחרי גלגול, ומעליו שורש שכבר נוטה לצד השני.", do=show("x-1")),
    P("הנה עץ כזה, עם שלושה עשר צמתים. גובה ארבע, וכל הגורמים תקינים. מוחקים את העלה $40$."),
    P("$30$ נשאר עם $10$ משמאל בגובה אחת, ובלי ילד ימני. גורם שתיים.", do=hide("fx-f0") + show("fx-f1")),
    P("הילד $10$ נוטה ימינה, אל $20$: זיגזג, LR. $20$ עולה, עם $10$ ו-$30$.", do=show("x-2")),
    P("גלגול ראשון. אבל עכשיו תת העץ הזה בגובה אחת, ולפני המחיקה הוא היה בגובה שתיים.",
      do=hide("fx-f1") + show("fx-f2")),
], stage=FRX,
   panel=STEM
         + st.card("x-1", "ex", "תת עץ שמתקצר, מתחת לשורש שנוטה לצד השני")
         + st.card("x-2", "ex", "גלגול 1: LR סביב $30$"))

exam2 = Scene("exam2", "שאלה ממבחן: גלגול שני", [
    P("ממשיכים לשורש $50$: שמאל בגובה אחת, ימין בגובה שלוש. מינוס שתיים.", do=show("x-3")),
    P("הילד הכבד $100$ נוטה שמאלה, אל $80$: שוב זיגזג, RL. ימינה סביב $100$.", do=hide("fy-f0") + show("fy-f1")),
    P("ושמאלה סביב $50$. $80$ עולה לשורש, $70$ עובר אל $50$, ו-$90$ עובר אל $100$.",
      do=hide("fy-f1") + show("fy-f2", "x-r"), hold=0.3),
    P("שני גלגולים, בשתי רמות שונות, במחיקה אחת. והעץ ירד לגובה שלוש."),
    P("המלכודת: לעצור אחרי הגלגול הראשון, כמו בהכנסה. אז השורש נשאר עם מינוס שתיים.", do=show("x-t"), hold=0.5),
], stage=FRY,
   panel=st.card("x-3", "ex", "$B(50)=1-3=-2$")
         + st.card("x-r", "rule", "🔑 גלגול 2: RL סביב $50$")
         + st.card("x-t", "trap", "⚠️ במחיקה לא עוצרים אחרי גלגול"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: במחיקה, גלגול בדרך כלל מקטין את הגובה, ולכן ממשיכים לבדוק עד השורש.", do=show("r-1")),
    P("ומחיקה אחת יכולה לגרור גלגול בכמה רמות.", do=show("r-2")),
    P("וכדי לבדוק preorder: בונים עץ חיפוש מהסדרה, משווים, ובודקים איזון בכל צומת.", do=show("r-3")),
    P("ברמה הבאה, מבחן הגמר של הקורס. בהצלחה.", hold=0.6),
], stage=f'<div class="stack">{w.tree_svg("rz", FX, bf="shown", step=76)}</div>',
   panel=st.card("r-1", "rule", "🔑 מחיקה: ממשיכים עד השורש")
         + st.card("r-2", "rule", "🔑 גלגולים בכמה רמות")
         + st.card("r-3", "rule", "🔑 preorder: בונים, משווים, בודקים איזון"))

VIDEO = Video("A07", "avl", "מחיקה עם הרבה גלגולים, ו-preorder", [title, idea, ex, exam, exam2, recap],
              bank={"22S-C-Q2a": None})
