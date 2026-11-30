# -*- coding: utf-8 -*-
"""A06 · מספר צמתים מינימלי וגובה — video script (build: tools/video/vid.py A06).

Source: courses/avl/C06.js (lesson + goal). Exam anchor: 22B-A-Q1a (draw an 11-node AVL tree where no single insertion
raises the height and no two deletions in a row lower it), an open question no guided quiz uses. The video checks the
first tree of the official solution, 6(3(2(1,.),4(.,5)),9(8(7,.),10(.,11))), by simulation: all 12 insertion gaps and
all 110 ordered pairs of deletions.
Worked examples are new: the minimal tree of height 3 (Fibonacci tree, keys 10..70), the table N(0..3), "height 3 with
6 nodes?" (no: 6 < N(3)=7), the depth bound on a leaf with H = 9 (a leaf at depth 5 at least).
Avoided on purpose: every C06 quiz value: N(5)=20, N(6)=33 (leaf depth 6), max height of 30 nodes, "height 4 with 11
nodes" (so N(4)=12 is never shown or used — the exam argument below uses only the upper bound 2^(h+1)-1), the leaf-depth
pairs (21,11), (14,6), (20,9), (33,16), H=30; the boss items 24B-A-Q1 (leaf-depth pairs) and 24S-A-Q21 (depth 5 ->
20) and their variants 24B-A-Q2–Q6, 24S-A-Q4, 24S-A-Q47.
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_avl as w
from avl import ref_avl as A

# ---------------------------------------------------------------- N(h) and the minimal tree (verified)
NT = {h: A.N(h) for h in range(4)}
assert NT == {0: 1, 1: 2, 2: 4, 3: 7}
assert all(A.N(h) == A.min_nodes_bruteforce(h) for h in range(12))
assert all(A.N(h) == A.N(h - 1) + A.N(h - 2) + 1 for h in range(2, 12))
FIB, _ = A.fib_tree(3, 1, True)


def relabel(n, f):
    return None if n is None else A.Node(f(n.k), relabel(n.l, f), relabel(n.r, f))


FIB = relabel(FIB, lambda k: 10 * k)
assert A.fmt(FIB) == "50(30(20(10,.),40),70(60,.))" and A.size(FIB) == 7 and A.true_height(FIB) == 3 and A.is_avl(FIB)
HF = w.hb(FIB)
assert HF[30][0] == 2 and HF[70][0] == 1 and HF[20][0] == 1
assert min(A.depth(FIB, k) for k in A.leaves(FIB)) == 2 == -(-3 // 2)         # shallowest leaf: ceil(3/2)
assert 2 ** (3 + 1) - 1 == 15 and 6 < A.N(3)                                     # height 3: 7..15 nodes; 6 is too few

# the leaf-depth bound: some AVL tree of height H has a leaf at depth d  iff  ceil(H/2) <= d <= H
LD = A.leaf_depths(12)
for H in range(1, 13):
    assert LD[H] == set(range(-(-H // 2), H + 1)), H
assert min(LD[9]) == 5 and 4 not in LD[9]

# ---------------------------------------------------------------- exam 22B-A-Q1a
Q = BANK["22B-A-Q1a"]
assert "$11$" in Q["question"] and "22B-A-Q1a-sol.png" in Q["solution"]
TXT = "6(3(2(1,.),4(.,5)),9(8(7,.),10(.,11)))"
TX = w.tree(TXT)
assert A.size(TX) == 11 and A.true_height(TX) == 3 and A.is_avl(TX)
# (b) every insertion: keys are 1..11, the 12 gaps are tried with x10 keys (k*10+5 between k and k+1)
T10 = relabel(TX, lambda k: 10 * k)
for g in range(0, 12):
    t = A.AVL(w.copy(T10))
    t.insert(10 * g + 5)
    assert A.true_height(t.root) == 3 and A.is_avl(t.root), g
DEEP = [1, 5, 7, 11]                                                              # the leaves at depth 3
assert sorted(k for k in A.leaves(TX) if A.depth(TX, k) == 3) == DEEP
SI, RI, FI = w.op(TXT, "insert", 0)
assert RI == [("LL", 2)] and A.fmt(FI) == "6(3(1(0,2),4(.,5)),9(8(7,.),10(.,11)))" and A.true_height(FI) == 3
assert w.hb(SI[0]["tree"])[2][1] == 2 and A.true_height(SI[0]["tree"]) == 4
# (c) every ordered pair of deletions keeps height 3; and a height-2 tree holds at most 7 < 9 nodes
for a, b in itertools.permutations(range(1, 12), 2):
    t = A.AVL(w.copy(TX))
    t.delete(a)
    t.delete(b)
    assert A.true_height(t.root) == 3 and A.size(t.root) == 9, (a, b)
assert 2 ** (2 + 1) - 1 == 7 < 9


# not every 11-node AVL tree works: enumerate all shapes; 70 are AVL, 32 of them have an insertion that adds a level
def shapes(n, memo={}):
    if n not in memo:
        memo[n] = ["."] if n == 0 else [f"({L},{R})" for l in range(n) for L in shapes(l) for R in shapes(n - 1 - l)]
    return memo[n]


def from_shape(s, keys):
    pos, it = [0], iter(keys)

    def rd():
        if s[pos[0]] == ".":
            pos[0] += 1
            return None
        pos[0] += 1
        l = rd()
        pos[0] += 1
        k = next(it)
        r = rd()
        pos[0] += 1
        return A.Node(k, l, r)
    return rd()


def rises(t):
    out = []
    for g in range(12):
        u = A.AVL(w.copy(t))
        u.insert(10 * g + 5)
        out.append(A.true_height(u.root) > A.true_height(t))
    return any(out)


AVL11 = [t for t in (from_shape(s, [10 * i for i in range(1, 12)]) for s in shapes(11)) if A.is_avl(t)]
assert len(AVL11) == 70 and sum(rises(t) for t in AVL11) == 32 and not rises(T10)

# ---------------------------------------------------------------- stage parts
FIBSVG = w.tree_svg("fb", FIB, bf="hidden", heights="hidden", step=125)
TAB = ('<table class="delta" dir="ltr"><thead><tr><th>$h$</th>'
       + "".join(f"<th>${h}$</th>" for h in range(4)) + '</tr></thead><tbody><tr><th>$N(h)$</th>'
       + "".join(f'<td><span id="tb-{h}" class="h">${NT[h]}$</span></td>' for h in range(4)) + '</tr></tbody></table>')
KX = list(range(0, 12))
kx = dict(keys=KX, step=82, rows=5, bf="shown", dy=96)
FRX = w.frames("fx", [
    (w.tree_svg("fxa", TX, tags={2: "2", 4: "4", 8: "8", 10: "10"}, **kx), "$11$ צמתים, גובה $3$"),
    (w.tree_svg("fxb", SI[0]["tree"], bad=(2,), hl=(0,), **kx), "הכנסת $0$: $B(2)=2$"),
    (w.tree_svg("fxc", FI, hl=(1,), **kx), "LL סביב $2$: הגובה נשאר $3$"),
])
FRY = w.frames("fy", [(w.tree_svg("fya", TX, tags={2: "2", 4: "4", 8: "8", 10: "10"}, **kx), "$11$ צמתים, גובה $3$")])
FIG = st.raster("fig", "images/exams/22B-A-Q1a-sol.png", 330, (2106, 726)).replace('class="raster"', 'class="raster h"')

CEIL = "הערך השלם העליון של אֵייץ' חלקי שתיים"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשאל: כמה צמתים לפחות יש בעץ AVL בגובה נתון?"),
    P("ומה זה אומר על העומק של העלים, ועל הגובה שעץ יכול להגיע אליו."),
    P("ובסוף נבדוק עץ ממבחן, שצריך לעמוד בשני תנאים מפתיעים.", hold=0.4),
], stage='<div class="kicker">A06 · עצי AVL</div><h1>מספר צמתים מינימלי וגובה</h1>'
         '<p>העץ הדל ביותר בכל גובה, הנוסחה שלו, והחסמים על גובה ועל עומק של עלה.</p>', layout="title")

idea = Scene("idea", "העץ הדל ביותר", [
    P("נסמן ב-$N(h)$ את המספר הקטן ביותר של צמתים בעץ AVL בגובה $h$.",
      say="נסמן באֶן של אֵייץ' את המספר הקטן ביותר של צמתים בעץ אֵיי וִי אֶל בגובה אֵייץ'."),
    P("איך בונים עץ דל ככל האפשר? שורש, ומתחתיו תת עץ אחד בגובה $h$ פחות אחת. אחרת הגובה לא יהיה $h$.",
      do=show("fb-ht-50", "fb-ht-30", "i-1")),
    P("ותת העץ השני? הכי נמוך שמותר: $h$ פחות שתיים. הפרש של אחת, לא יותר.", do=show("fb-ht-70", "i-2")),
    P("וכל אחד מהם בעצמו דל ככל האפשר. כך כל צומת פנימי נוטה לאותו צד.",
      do=show(*[f"fb-b-{k}" for k in (50, 30, 20, 10, 40, 70, 60)])),
    P("לכן $N(h)=N(h-1)+N(h-2)+1$: שני תתי העצים, ועוד השורש.", do=show("i-r"),
      say="לכן אֶן של אֵייץ' שווה אֶן של אֵייץ' פחות אחת, ועוד אֶן של אֵייץ' פחות שתיים, ועוד אחת: שני תתי העצים, ועוד השורש."),
    P("זה העץ שבתמונה: עץ **פיבונאצ'י** בגובה שלוש, עם שבעה צמתים.", hold=0.4),
], stage=FIBSVG,
   panel=st.card("i-1", "ex", "תת עץ אחד בגובה $h-1$")
         + st.card("i-2", "ex", "השני בגובה $h-2$")
         + st.card("i-r", "rule", "🔑 $N(h)=N(h-1)+N(h-2)+1$"))

ex1 = Scene("ex1", "הטבלה", [
    P("נתחיל מהבסיס. עץ בגובה אפס הוא צומת אחד: $N(0)=1$.", do=show("tb-0"),
      say="נתחיל מהבסיס. עץ בגובה אפס הוא צומת אחד: אֶן של אפס שווה אחת."),
    P("בגובה אחת צריך שורש וילד אחד: $N(1)=2$.", do=show("tb-1"),
      say="בגובה אחת צריך שורש וילד אחד: אֶן של אחת שווה שתיים."),
    P("ומכאן הנוסחה: $N(2)$ הוא שתיים ועוד אחת ועוד אחת, ארבע.", do=show("tb-2"),
      say="ומכאן הנוסחה: אֶן של שתיים הוא שתיים ועוד אחת ועוד אחת, ארבע."),
    P("$N(3)$ הוא ארבע ועוד שתיים ועוד אחת, שבע. בדיוק העץ שראינו.", do=show("tb-3"),
      say="אֶן של שלוש הוא ארבע ועוד שתיים ועוד אחת, שבע. בדיוק העץ שראינו."),
    P("ומהצד השני, עץ בינארי בגובה $h$ מכיל **לכל היותר** שתיים בחזקת $h$ ועוד אחת, פחות אחת צמתים.",
      do=show("c-1"), say="ומהצד השני, עץ בינארי בגובה אֵייץ' מכיל לכל היותר שתיים בחזקת אֵייץ' ועוד אחת, פחות אחת צמתים."),
    P("בגובה שלוש זה חמש עשרה: כל הרמות מלאות. אז עץ AVL בגובה שלוש מכיל בין שבעה לחמישה עשר צמתים.",
      do=show("c-2")),
    P("למשל, האם יש עץ AVL בגובה שלוש עם שישה צמתים? לא: שישה פחות משבעה.", do=show("c-3"), hold=0.3),
    P("המלכודת: להתחיל את הטבלה מגובה אחת עם צומת אחד. בקורס, עלה הוא גובה אפס, ולכן $N(0)=1$.",
      do=show("c-t"), say="המלכודת: להתחיל את הטבלה מגובה אחת עם צומת אחד. בקורס, עלה הוא גובה אפס, ולכן אֶן של אפס שווה אחת.",
      hold=0.4),
], stage=f'<div class="stack">{TAB}</div>',
   panel=st.card("c-1", "ex", "לכל היותר $2^{h+1}-1$ צמתים")
         + st.card("c-2", "rule", "🔑 גובה $3$: בין $7$ ל-$15$ צמתים")
         + st.card("c-3", "ex", "גובה $3$ עם $6$ צמתים: לא קיים")
         + st.card("c-t", "trap", "⚠️ $N(0)=1$, לא $N(1)=1$"))

ex2 = Scene("ex2", "עומק של עלה", [
    P("שאלה אחרת: בעץ AVL בגובה $H$, כמה קרוב לשורש יכול להיות עלה?", do=show("fb2"),
      say="שאלה אחרת: בעץ אֵיי וִי אֶל בגובה אֵייץ' גדולה, כמה קרוב לשורש יכול להיות עלה?"),
    P("נרד מהשורש לעלה. בכל צעד, הגובה של הצומת יורד באחת או בשתיים. לא יותר, כי ההפרש בין האחים לכל היותר אחת.",
      do=show("d-1")),
    P("אז כדי לרדת מגובה $H$ לעלה, שגובהו אפס, צריך לפחות חצי $H$ צעדים, מעוגל למעלה.", do=show("d-r"),
      say="אז כדי לרדת מגובה אֵייץ' לעלה, שגובהו אפס, צריך לפחות חצי אֵייץ' צעדים, מעוגל למעלה."),
    P("בעץ שלנו, בגובה שלוש, העלה הקרוב ביותר הוא $40$, בעומק שתיים: שלוש חלקי שתיים, מעוגל למעלה.",
      do=show("fb2-hl-40")),
    P("והחסם הזה מושג: בעץ פיבונאצ'י העלה הקרוב ביותר נמצא בדיוק בעומק הזה. וכמובן, עלה לא עמוק מגובה העץ.",
      do=show("d-2")),
    P("דוגמה: בעץ בגובה תשע, כל עלה נמצא בעומק חמש לפחות. עלה בעומק ארבע? לא קיים עץ כזה.", do=show("d-3"),
      hold=0.3),
    P("המלכודת: לעגל למטה. בגובה אי זוגי, חצי הגובה מעוגל **למעלה**: תשע חלקי שתיים נותן חמש, לא ארבע.",
      do=show("d-t"), hold=0.4),
], stage=w.tree_svg("fb2", FIB, bf="shown", step=125),
   panel=st.card("d-1", "ex", "כל צעד למטה: הגובה יורד ב-$1$ או ב-$2$")
         + st.card("d-r", "rule", "🔑 $\\lceil H/2\\rceil\\le d\\le H$")
         + st.card("d-2", "ex", "גובה $3$: עלה בעומק $2$ לפחות")
         + st.card("d-3", "ex", "גובה $9$: עלה בעומק $5$ לפחות")
         + st.card("d-t", "trap", "⚠️ מעגלים למעלה"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>ציירו עץ AVL עם $11$ צמתים, שאין מפתח שהכנסתו מגדילה '
        'את הגובה, ואין שני מפתחות שהוצאתם בזה אחר זה מקטינה אותו.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: לצייר עץ AVL עם אחד עשר צמתים, בדיוק."),
    P("תנאי ראשון: אין מפתח שהכנסה שלו מגדילה את הגובה. תנאי שני: אין שני מפתחות שהוצאה שלהם, בזה אחר זה, מקטינה אותו."),
    P("הנה העץ מהפתרון הרשמי. גובה שלוש, ובכל צומת ברמה השנייה יש ילד **אחד** בלבד.", do=show("fig", "fxa-t-2",
      "fxa-t-4", "fxa-t-8", "fxa-t-10")),
    P("תנאי ראשון. מפתח חדש שנכנס למקום ריק ברמה השלישית רק ממלא חור. הגובה נשאר שלוש.", do=show("x-1")),
    P("ומפתח שנתלה מתחת לעלה עמוק? למשל $0$, מתחת ל-$1$. עכשיו $2$ קיבל גורם איזון שתיים.",
      do=hide("fx-f0") + show("fx-f1")),
    P("גלגול LL סביב $2$, ו-$1$ עולה. הגובה חוזר לשלוש. וכך בכל ארבעת העלים העמוקים.",
      do=hide("fx-f1") + show("fx-f2", "x-2")),
    P("בדקנו בסימולציה את כל שתים עשרה האפשרויות להכנסה: הגובה תמיד נשאר שלוש.", do=show("x-3"), hold=0.3),
], stage=FRX,
   panel=STEM + FIG
         + st.card("x-1", "ex", "חור ברמה $3$: הגובה לא משתנה")
         + st.card("x-2", "ex", "מתחת לעלה עמוק: גלגול, הגובה חוזר")
         + st.card("x-3", "rule", "🔑 $12$ הכנסות: הגובה תמיד $3$"))

exam2 = Scene("exam2", "שאלה ממבחן: תנאי שני", [
    P("תנאי שני. אחרי שתי הוצאות נשארים תשעה צמתים. כמה צמתים לכל היותר נכנסים בעץ בגובה שתיים?",
),
    P("שתיים בחזקת שלוש, פחות אחת: שבעה. תשעה לא נכנסים, ולכן הגובה **לא יכול** לרדת.", do=show("x-r")),
    P("הסימולציה מאשרת: בכל מאה ועשרה הזוגות הגובה נשאר שלוש.", hold=0.3),
    P("המלכודת: לחשוב שכל עץ עם אחד עשר צמתים מתאים.", do=show("x-t")),
    P("מתוך שבעים צורות של עצי AVL כאלה, בשלושים ושתיים יש הכנסה שמוסיפה רמה."),
    P("בהן יש עלה עמוק שאף צומת מעליו לא יגיע להפרש שתיים, ולכן אין גלגול שיחזיר את הגובה.", hold=0.5),
], stage=FRY,
   panel=st.card("x-r", "rule", "🔑 $9>2^{3}-1=7$: הגובה נשאר $3$")
         + st.card("x-t", "trap", "⚠️ $32$ מתוך $70$ צורות נכשלות בתנאי הראשון"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: העץ הדל ביותר בגובה $h$ הוא עץ פיבונאצ'י, ומספר הצמתים בו מקיים את הנוסחה הזו.", do=show("r-1"),
      say="לסיכום: העץ הדל ביותר בגובה אֵייץ' הוא עץ פיבונאצ'י, ומספר הצמתים בו מקיים את הנוסחה הזו."),
    P("מתחילים מאחת ושתיים, וכל ערך הוא סכום שני הקודמים ועוד אחת.", do=show("r-2")),
    P("עלה בעץ בגובה $H$ נמצא בעומק חצי $H$ לפחות, מעוגל למעלה.", do=show("r-3"),
      say=f"עלה בעץ בגובה אֵייץ' נמצא בעומק חצי אֵייץ' לפחות, מעוגל למעלה."),
    P("וברמה הבאה נראה מחיקה שגוררת גלגולים בכמה רמות. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$N(h)=N(h-1)+N(h-2)+1$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $N(h)=N(h-1)+N(h-2)+1$")
         + st.card("r-2", "rule", "🔑 $N(0)=1$, $N(1)=2$")
         + st.card("r-3", "rule", "🔑 $\\lceil H/2\\rceil\\le d\\le H$"))

VIDEO = Video("A06", "avl", "מספר צמתים מינימלי וגובה", [title, idea, ex1, ex2, exam, exam2, recap], bank={"22B-A-Q1a": None})
