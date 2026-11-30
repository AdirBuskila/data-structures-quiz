# -*- coding: utf-8 -*-
"""P09 · מבחן גמר — boss walkthrough video (build: tools/video/vid.py P09).

Source: courses/heaps/C09.js (boss level). Exam items solved (none of them is one of the six boss ids 24B-B-Q30,
22S-A-Q1d, 25B-B-Q5a, 24B-A-Q43, 24S-A-Q7, 24B-B-Q100, and none is a content twin of them):
  21B-B-Q1b  some max-heap of n keys needs Ω(log n) for Delete_Max — true (the descending array 15..1: 3 swaps)
  22S-C-Q1d  the maximum of ANY min-heap can be found in O(log n) — false (it is in one of ~n/2 unordered leaves)
  25B-A-Q5a  the number of leaves determines the height of an almost complete tree — false (7 and 8 nodes, 4 leaves)
Avoided on purpose: the six boss items above (min nodes for height h, checking a heap, merging heaps, successor field,
heap -> AVL, Delete(x) design) and every C01–C08 quiz case.
Every array, swap count, leaf count and height is computed below with the course checker (heaps/heap.py via w_heaps).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- item 1: 21B-B-Q1b
Q1 = BANK["21B-B-Q1b"]
assert Q1["verdict"] is True and "Delete_Max" in Q1["question"]
DESC = list(range(15, 0, -1))
S1, R1, top = w.steps_extract(DESC, mx=True)
assert top == 15 and R1.swaps == 3 == H.height(14) and R1.a[7] == 1             # 1 sinks to the bottom level
for n in range(2, 200):                                                         # descending 1..n: always the height
    h = H.Heap(list(range(n, 0, -1)), mx=True)
    h.extract()
    assert h.swaps == H.height(n - 1), n
c = ["ממוין יורד: ערימת מקסימום", "$1$ עולה לשורש", "יורד מתחת ל-$14$", "מתחת ל-$12$", "מתחת ל-$8$: $3$ החלפות"]
for s, t in zip(S1, c):
    s["cap"] = t
F1 = w.frames("a", S1, 560, idx=True, gap=100, w=900, r=27, fs=24, cell=52)

# ---------------------------------------------------------------- item 2: 22S-C-Q1d
Q2 = BANK["22S-C-Q1d"]
assert Q2["verdict"] is False
MH = [1, 3, 2, 7, 4, 6, 5, 9, 8, 10]
assert H.is_heap(MH)
LEAVES = list(range(len(MH) // 2, len(MH)))
assert LEAVES == [5, 6, 7, 8, 9] and max(MH) == MH[9]
for i in LEAVES:                                                                # any leaf can be made the maximum
    b = list(MH)
    b[i] = 99
    assert H.is_heap(b) and max(b) == b[i]
for i in range(len(MH) // 2):                                                   # an internal node cannot hold the max
    assert H.Heap.left(i) < len(MH)
UP = list(MH)
UP[5] = 99
F2 = w.frames("b", [w.S(MH, {i: "cmp" for i in LEAVES}, "העלים: אינדקסים $5..9$"),
                    w.S(UP, {5: "new"}, "מגדילים עלה אחר ל-$99$: עדיין ערימה")], 520, idx=True, gap=100, w=860)

# ---------------------------------------------------------------- item 3: 25B-A-Q5a
Q3 = BANK["25B-A-Q5a"]
assert Q3["verdict"] is False
leaves = lambda n: n - n // 2
assert leaves(7) == leaves(8) == 4 and H.height(7) == 2 and H.height(8) == 3
F3 = (f'<div class="hp-row"><div id="c-t7" class="h">{w.tree_svg(list(range(1, 8)), {i: "ok" for i in range(3, 7)}, w=420, r=24, gap=86, fs=22)}'
      f'<div class="hp-lab">$7$ צמתים · $4$ עלים · גובה $2$</div></div>'
      f'<div id="c-t8" class="h">{w.tree_svg(list(range(1, 9)), {i: "ok" for i in range(4, 8)}, w=420, r=24, gap=86, fs=22)}'
      f'<div class="hp-lab">$8$ צמתים · $4$ עלים · גובה $3$</div></div></div>')


def stem(q, text):
    return f'<div class="qstem"><span class="qid">{q["id"]}</span>{text}</div>'


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה מבחן הגמר של קורס הערימות. נפתור יחד שלוש טענות אמיתיות ממבחנים."),
    P("בכל אחת: קודם מחליטים נכון או לא נכון, ואז מביאים דוגמה או טיעון שמוכיחים את זה.", hold=0.4),
], stage='<div class="kicker">P09 · ערימות</div><h1>מבחן גמר</h1>'
         '<p>שלוש טענות נכון או לא נכון: הוצאת מקסימום, מקסימום בערימת מינימום, ועלים מול גובה.</p>',
   layout="title")

q1 = Scene("q1", "טענה ראשונה", [
    P("טענה ראשונה: קיימת ערימת מקסימום עם $n$ איברים, שבה הוצאת המקסימום דורשת אומגה של לוג $n$ פעולות.",
      say="טענה ראשונה: קיימת ערימת מקסימום עם אֶן איברים, שבה הוצאת המקסימום דורשת אומגה של לוג אֶן פעולות."),
    P("שימו לב למילה **קיימת**: מספיק להראות ערימה אחת כזו, לכל $n$.", do=show("a-c1"),
      say="שימו לב למילה קיימת: מספיק להראות ערימה אחת כזו, לכל אֶן."),
    P("ניקח את המספרים מאחת עד $n$, ממוינים בסדר יורד. מערך יורד הוא תמיד ערימת מקסימום.", do=w.go("a", 0),
      say="ניקח את המספרים מאחת עד אֶן, ממוינים בסדר יורד. מערך יורד הוא תמיד ערימת מקסימום."),
    P("מוציאים את המקסימום: האחרון, אחת, עולה לשורש. והוא הקטן מכולם.", do=w.go("a", 1)),
    P("לכן בכל רמה הוא קטן משני הבנים, ויורד עד הרמה האחרונה.", do=w.go("a", 2) + w.go("a", 3)),
    P("כאן, עם חמישה עשר איברים, שלוש החלפות: גובה העץ שנשאר.", do=w.go("a", 4) + show("a-c2")),
    P("ובאופן כללי המספר אחת יורד כל הגובה, לוג $n$. לכן הטענה **נכונה**.", do=show("a-v"),
      say="ובאופן כללי המספר אחת יורד כל הגובה, לוג אֶן. לכן הטענה נכונה."),
    P("המלכודת: לענות לא נכון, כי בחלק מהערימות ההוצאה מהירה. אבל הטענה דורשת רק ערימה אחת.",
      do=show("a-t"), hold=0.5),
], stage=f'<div class="stack">{F1}</div>',
   panel=stem(Q1, "קיימת ערימת מקסימום בת $n$ איברים שבה Delete_Max דורשת $\\Omega(\\log n)$ פעולות.")
         + st.card("a-c1", "rule", "🔑 \"קיימת\": מספיקה דוגמה אחת")
         + st.card("a-c2", "ex", "$n=15$: $1$ יורד $3$ רמות")
         + '<div id="a-v" class="verdict ok h">נכון ✓</div>'
         + st.card("a-t", "trap", "⚠️ לא \"לכל ערימה\", אלא \"קיימת\""))

q2 = Scene("q2", "טענה שנייה", [
    P("טענה שנייה: בכל ערימת מינימום במערך אפשר למצוא את המקסימום בזמן לוג $n$ במקרה הגרוע.",
      say="טענה שנייה: בכל ערימת מינימום במערך אפשר למצוא את המקסימום בזמן לוג אֶן במקרה הגרוע."),
    P("איפה המקסימום? לצומת פנימי יש בן, והבן גדול ממנו. לכן המקסימום תמיד בעלה.", do=w.go("b", 0)),
    P("אבל יש בערך $n$ חלקי שתיים עלים, ובין העלים אין שום סדר.", do=show("b-c1"),
      say="אבל יש בערך אֶן חלקי שתיים עלים, ובין העלים אין שום סדר."),
    P("נניח שאלגוריתם לא בדק עלה מסוים. אפשר להגדיל את העלה הזה מאוד, והערימה נשארת תקינה.",
      do=w.go("b", 1)),
    P("ואז התשובה של האלגוריתם שגויה. לכן חייבים לבדוק את כל העלים: אומגה של $n$.", do=show("b-c2"),
      say="ואז התשובה של האלגוריתם שגויה. לכן חייבים לבדוק את כל העלים: אומגה של אֶן."),
    P("וזה לא לוג $n$. הטענה **לא נכונה**.", do=show("b-v"), say="וזה לא לוג אֶן. הטענה לא נכונה."),
    P("המלכודת: לחשוב שהמקסימום יושב תמיד בעלה האחרון. הוא יכול להיות בכל עלה.", do=show("b-t"),
      hold=0.5),
], stage=f'<div class="stack">{F2}</div>',
   panel=stem(Q2, "בכל ערימת מינימום במימוש מערך ניתן למצוא את המקסימום ב-$O(\\log n)$ במקרה הגרוע.")
         + st.card("b-c1", "rule", "🔑 המקסימום בעלה, ויש $\\lceil n/2\\rceil$ עלים")
         + st.card("b-c2", "rule", "🔑 עלה שלא נבדק יכול להיות המקסימום")
         + '<div id="b-v" class="verdict bad h">לא נכון ✗</div>'
         + st.card("b-t", "trap", "⚠️ לא בהכרח העלה האחרון"))

q3 = Scene("q3", "טענה שלישית", [
    P("טענה שלישית: בעץ כמעט שלם, אם יודעים כמה עלים יש, אפשר לחשב בדיוק את הגובה."),
    P("נחפש שני עצים עם אותו מספר עלים וגבהים שונים."),
    P("עץ עם שבעה צמתים: שלוש רמות מלאות, ארבעה עלים, וגובה שתיים.", do=show("c-t7")),
    P("עכשיו נוסיף צומת אחד. הוא פותח רמה חדשה, מתחת לעלה השמאלי.", do=show("c-t8")),
    P("העלה ההוא כבר לא עלה, אבל הצומת החדש כן. אז עדיין ארבעה עלים, והגובה שלוש.", do=show("c-c1")),
    P("אותו מספר עלים, שני גבהים. הטענה **לא נכונה**.", do=show("c-v")),
    P("המלכודת: לחשוב כמו בעץ שלם, שבו העלים קובעים הכול. בעץ כמעט שלם הרמה האחרונה חלקית.",
      do=show("c-t"), hold=0.5),
], stage=f'<div class="stack">{F3}</div>',
   panel=stem(Q3, "יהי $T$ עץ כמעט שלם. בהינתן מספר העלים ב-$T$, ניתן לחשב במדויק את הגובה של $T$.")
         + st.card("c-c1", "ex", "$7$ ו-$8$ צמתים: $4$ עלים, גבהים $2$ ו-$3$")
         + '<div id="c-v" class="verdict bad h">לא נכון ✗</div>'
         + st.card("c-t", "trap", "⚠️ עץ כמעט שלם אינו עץ שלם"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בטענה של קיימת, מספיקה דוגמה אחת. מערך יורד הוא הדוגמה הקלאסית.", do=show("r-1")),
    P("המקסימום של ערימת מינימום מסתתר באחד העלים, וצריך לבדוק את כולם.", do=show("r-2")),
    P("ומספר העלים לא קובע את הגובה. בהצלחה במבחן!", do=show("r-3"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$\\Omega(\\log n),\\quad \\Omega(n),\\quad 7\\ \\text{vs}\\ 8$</div></div>',
   panel=st.card("r-1", "rule", "🔑 \"קיימת\": דוגמה אחת")
         + st.card("r-2", "rule", "🔑 מקסימום בערימת מינימום: $\\Omega(n)$")
         + st.card("r-3", "trap", "⚠️ עלים לא קובעים גובה"))

VIDEO = Video("P09", "heaps", "מבחן גמר", [title, q1, q2, q3, recap],
              bank={"21B-B-Q1b": None, "22S-C-Q1d": None, "25B-A-Q5a": None})
