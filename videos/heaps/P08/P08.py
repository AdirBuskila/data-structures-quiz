# -*- coding: utf-8 -*-
"""P08 · מיזוג, חסמים תחתונים ותכנון — video script (build: tools/video/vid.py P08).

Source: courses/heaps/C08.js (lesson + goal). Exam anchor: 25S-B-Q4b (Dana: Insert and deleteMin both O(1) in the
worst case? — impossible, it would sort in O(n)), which no guided quiz uses.
Worked examples are new: each of the two operations ALONE can be O(1) (unsorted array: Insert O(1), deleteMin O(n);
array sorted in descending order: deleteMin O(1), Insert O(n)), so only the pair gives a contradiction; the
decision-tree bound for n=6 (log2 720 -> at least 10 comparisons) and n=8 (16).
Avoided on purpose: every C08 quiz case (merging two heaps, checking a heap, heap -> AVL, ExtractMin in
O(sqrt(log n)), AVL -> max-heap, the Delete(x) design question) and the boss items built on them (25B-B-Q5a,
22S-A-Q1d, 24B-A-Q43, 24S-A-Q7, 24B-B-Q100). The Delete(x) design is therefore not solved on screen.
Every sequence and bound is computed below (the black box is run with the course checker's Heap).
"""
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_heaps as w
from heaps import heap as H

# ---------------------------------------------------------------- examples (checked)
IN = [5, 2, 8, 1, 9, 3]
box = H.Heap()
for x in IN:
    box.insert(x)
OUT = [box.extract() for _ in IN]
assert OUT == sorted(IN) == [1, 2, 3, 5, 8, 9]                               # n inserts + n deleteMins = sorting
# the two "alone" structures, simulated with operation counts
unsorted, cost_ins = [], 0
for x in IN:
    unsorted.append(x)
    cost_ins += 1
assert cost_ins == len(IN)                                                    # O(1) each
scan = len(unsorted)                                                         # deleteMin must look at every element
assert min(unsorted) == 1 and scan == 6
desc = sorted(IN, reverse=True)
assert desc.pop() == 1                                                       # min at the end: O(1)
assert math.factorial(6) == 720 and math.ceil(math.log2(720)) == 10
assert math.factorial(8) == 40320 and math.ceil(math.log2(40320)) == 16
Q = BANK["25S-B-Q4b"]
assert "O(1)" in Q["question"] and "deleteMin" in Q["question"] and "16" in str(Q["steps"])

ROWS = [("מערך לא ממוין", "$O(1)$", "$O(n)$"), ("ממוין יורד", "$O(n)$", "$O(1)$"),
        ("ערימה", "$O(\\log n)$", "$O(\\log n)$"), ("שתיהן $O(1)$?", "?", "?")]
TAB = ('<table class="delta" dir="ltr" style="font-size:30px"><thead><tr><th></th><th>Insert</th><th>deleteMin</th>'
       '</tr></thead><tbody>'
       + "".join(f'<tr id="t-r{k}" class="h"><th><span dir="rtl">{a}</span></th><td>{b}</td><td>{c}</td></tr>'
                 for k, (a, b, c) in enumerate(ROWS, 1))
       + '</tbody></table>')
BOX = (f'<div class="hp-lab">קלט</div>{w.seq(IN)}'
       '<div class="card plain" style="font-size:34px;text-align:center">⬇ $n\\times$ Insert ⬇</div>'
       '<div id="m-box" class="card rule h" style="font-size:34px;text-align:center">המבנה של דנה</div>'
       '<div id="m-arr" class="card plain h" style="font-size:34px;text-align:center">⬇ $n\\times$ deleteMin ⬇</div>'
       f'<div class="hp-lab">פלט</div>{w.seq(OUT, pfx="m-o", hidden_from=0, cls="out")}')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשאל שאלה אחרת: כמה מהר ערימה, או כל מבנה דומה, יכול להיות בכלל?"),
    P("נלמד להוכיח חסם תחתון בהפחתה למיון, ונראה מתי היא עובדת ומתי לא."),
    P("ובסוף נכריע בהצעה של דנה ממבחן.", hold=0.4),
], stage='<div class="kicker">P08 · ערימות</div><h1>מיזוג, חסמים תחתונים ותכנון</h1>'
         '<p>אם פעולה הייתה מהירה מדי, היינו ממיינים מהר מדי. וזה בלתי אפשרי.</p>', layout="title")

idea = Scene("idea", "הפחתה למיון", [
    P("עובדה מהקורס: כל מיון שמבוסס על השוואות דורש $\\Omega(n\\log n)$ השוואות במקרה הגרוע.",
      say="עובדה מהקורס: כל מיון שמבוסס על השוואות דורש אומגה של אֶן לוג אֶן השוואות במקרה הגרוע.",
      do=show("i-c1")),
    P("למה? עץ ההחלטות של מיון צריך עלה לכל סידור של הקלט: $n$ עצרת עלים.",
      say="למה? עץ ההחלטות של מיון צריך עלה לכל סידור של הקלט: אֶן עצרת עלים."),
    P("עץ בינארי עם כל כך הרבה עלים הוא בגובה לפחות לוג של $n$ עצרת. למשל לשישה איברים, לפחות עשר השוואות.",
      say="עץ בינארי עם כל כך הרבה עלים הוא בגובה לפחות לוג של אֶן עצרת. למשל לשישה איברים, לפחות עשר השוואות.",
      do=show("i-c2")),
    P("ועכשיו הטריק: אם מבנה נתונים מאפשר למיין בעזרתו מהר מדי, הוא לא יכול להתקיים.", do=show("i-r")),
    P("המתכון: מניחים בשלילה, ממיינים בעזרת המבנה, סוכמים את הזמן, ומקבלים סתירה.", do=show("i-c3")),
    P("וזה עובד רק למבנים שמבוססים על השוואות, כמו כל המבנים בקורס.", do=show("i-t"), hold=0.4),
], stage='<div class="stack"><div class="bigmath">$\\log_2(n!)=\\Omega(n\\log n)$</div>'
         '<div class="bigmath">$\\lceil\\log_2 720\\rceil=10$</div></div>',
   panel=st.card("i-c1", "rule", "🔑 מיון בהשוואות: $\\Omega(n\\log n)$")
         + st.card("i-c2", "ex", "$n=6$: $6!=720$ עלים, לפחות $10$ השוואות")
         + st.card("i-r", "rule", "🔑 ממיין מהר מדי? לא קיים")
         + st.card("i-c3", "ex", "הנחה ← מיון בעזרת המבנה ← זמן ← סתירה")
         + st.card("i-t", "trap", "⚠️ רק במודל השוואות"))

ex1 = Scene("ex1", "כל אחת לבד אפשרית", [
    P("לפני ההוכחה, ניזהר ממסקנה מהירה מדי. פעולה מהירה לבדה לא בהכרח סותרת משהו."),
    P("מערך לא ממוין: מכניסים לסוף בזמן קבוע. אבל כדי למצוא את המינימום צריך לעבור על הכול.",
      do=show("t-r1")),
    P("מערך ממוין בסדר יורד: המינימום בסוף, ומוציאים אותו בזמן קבוע. אבל הכנסה צריכה להזיז איברים.",
      do=show("t-r2")),
    P("וערימה מאזנת: שתי הפעולות בזמן לוגריתמי.", do=show("t-r3")),
    P("אז כל פעולה לבדה יכולה להיות בזמן קבוע. השאלה האמיתית היא אם **שתיהן** יחד יכולות.",
      do=show("t-r4", "a-r")),
    P("המלכודת: להוכיח שהכנסה בזמן קבוע בלתי אפשרית. זה לא נכון, ראינו מבנה כזה.", do=show("a-t"),
      hold=0.4),
], stage=f'<div class="stack">{TAB}</div>',
   panel=st.card("a-r", "rule", "🔑 הסתירה צריכה צירוף שממיין")
         + st.card("a-t", "trap", "⚠️ Insert ב-$O(1)$ לבד: אפשרי"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>דנה מציעה מבנה עם Insert ב-$O(1)$ ו-deleteMin ב-$O(1)$, '
        'שניהם במקרה הגרוע. האם ייתכן? אם כן הראו איך, אחרת הוכיחו שלא.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: דנה אומרת שיש לה מבנה עם הכנסה והוצאת מינימום, שתיהן בזמן קבוע במקרה הגרוע.",
      say="שאלה ממבחן: דנה אומרת שיש לה מבנה עם הכנסה, ועם הוצאת מינימום, שתיהן בזמן קבוע במקרה הגרוע."),
    P("ייתכן? נניח בשלילה שכן, ונשתמש במבנה כדי למיין.", do=show("x-c1")),
    P("ניקח שישה מספרים. מכניסים את כולם: שש הכנסות, כל אחת בזמן קבוע.", do=show("m-box")),
    P("ואז מוציאים מינימום שש פעמים. כל פעם יוצא הקטן ביותר שנשאר.",
      do=show("m-arr", "m-o-0", "m-o-1", "m-o-2")),
    P("והמספרים יוצאים בסדר עולה: אחת, שתיים, שלוש, חמש, שמונה, תשע. זה מיון!",
      do=show("m-o-3", "m-o-4", "m-o-5")),
    P("כמה זמן? $n$ הכנסות ו-$n$ הוצאות, כל אחת קבועה: $O(n)$ בסך הכול.", do=show("x-c2"),
      say="כמה זמן? אֶן הכנסות ואֶן הוצאות, כל אחת קבועה: אוֹ של אֶן בסך הכול."),
    P("אבל מיון בהשוואות דורש $\\Omega(n\\log n)$. סתירה, ולכן מבנה כזה לא קיים.", do=show("x-v"),
      say="אבל מיון בהשוואות דורש אומגה של אֶן לוג אֶן. סתירה, ולכן מבנה כזה לא קיים."),
    P("ובמספרים: לשמונה איברים, כל מיון צריך לפחות שש עשרה השוואות, לא שמונה.", do=show("x-c3")),
    P("שתי מלכודות: להציע ערימה רגילה, שבה הפעולות לוגריתמיות. ולשכוח לציין שהחסם הוא למודל השוואות.",
      do=show("x-t"), hold=0.5),
], stage=f'<div class="stack">{BOX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "נניח בשלילה ונמיין בעזרתו")
         + st.card("x-c2", "rule", "🔑 $n$ הכנסות + $n$ הוצאות = $O(n)$")
         + '<div id="x-v" class="verdict bad h">לא ייתכן ✗</div>'
         + st.card("x-c3", "ex", "$n=8$: $\\lceil\\log_2 8!\\rceil=16$")
         + st.card("x-t", "trap", "⚠️ ערימה רגילה: $O(\\log n)$, לא $O(1)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי להראות שפעולה לא יכולה להיות מהירה מדי, ממיינים בעזרתה.", do=show("r-1")),
    P("אם יוצא מיון מהיר מ-$n\\log n$, זו סתירה לחסם של מיון בהשוואות.", do=show("r-2"),
      say="אם יוצא מיון מהיר מאֶן לוג אֶן, זו סתירה לחסם של מיון בהשוואות."),
    P("ושימו לב שהצירוף הוא שממיין. כל פעולה לבדה יכולה להיות מהירה.", do=show("r-3")),
    P("ברמה הבאה, מבחן הגמר: שאלות אמיתיות על ערימות. בהצלחה!", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$n\\cdot f(n)=\\Omega(n\\log n)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 ממיינים בעזרת המבנה")
         + st.card("r-2", "rule", "🔑 מהר מ-$n\\log n$: סתירה")
         + st.card("r-3", "trap", "⚠️ צריך צירוף שמוציא סדר ממוין"))

VIDEO = Video("P08", "heaps", "מיזוג, חסמים תחתונים ותכנון", [title, idea, ex1, exam, recap], bank={"25S-B-Q4b": None})
