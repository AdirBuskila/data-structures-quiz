# -*- coding: utf-8 -*-
"""R01 · מקוד לנוסחת נסיגה — video script (build: tools/video/vid.py R01).

Source: courses/recurrences/C01.js (lesson + goal). Exam anchor: 25B-A-Q1b (the recurrence of MASHU, which reverses
a queue), an open question that no guided quiz uses (25B-A-Q1c, the standalone part c of the same exam question, is a
R08 boss item and is not touched here).
Worked examples are new functions: f (two calls on n//3 after a loop over n: 2T(n/3)+O(n)) and g (one call written
once but run inside a loop of 4 rounds: 4T(n/2)+O(1)).
Avoided on purpose: every C01 quiz case (T(n/2)+O(1) halving, max of a range 2T(n/2)+O(1), T(n-1)+O(n) with a loop,
T(n/4)+T(3n/4)+O(n), three thirds 3T(n/3)+O(n), T(8) of 2T(n/2)+n) and the merge-sort recurrence of the lesson.
Every recurrence below is checked by running the code and counting its work/calls against the recurrence.
"""
from collections import deque
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w

# ---------------------------------------------------------------- examples (verified by running them)
F_SRC = ["def f(n):",
         "    if n <= 1:",
         "        return 0",
         "    s = 0",
         "    for i in range(n):",
         "        s += i",
         "    return f(n // 3) + f(n // 3) + s"]
G_SRC = ["def g(n):",
         "    if n <= 1:",
         "        return 1",
         "    t = 0",
         "    for i in range(4):",
         "        t += g(n // 2)",
         "    return t"]


def run_counted(src, name, n):
    """execute the listed code; count calls and loop rounds of every call"""
    stats = {"calls": 0, "rounds": []}
    env = {}
    exec("\n".join(src), env)
    body = env[name]

    def wrapped(m):
        stats["calls"] += 1
        return body(m)
    env[name] = wrapped                     # the recursive calls inside the body go through the counter
    import sys
    rounds = {}                             # frame -> rounds of its loop (the "+=" line)
    loop_line = next(k for k, l in enumerate(src) if "+=" in l) + 1

    def tracer(frame, event, arg):
        if frame.f_code is body.__code__ and event == "call":
            rounds[frame] = 0
            return local
        return None

    def local(frame, event, arg):
        if event == "line" and frame.f_lineno == loop_line:
            rounds[frame] += 1
        return local
    sys.settrace(tracer)
    try:
        wrapped(n)
    finally:
        sys.settrace(None)
    stats["rounds"] = list(rounds.values())
    return stats


def rec_f(n):          # work = loop rounds of all calls; T(n) = 2T(n//3) + n, T(<=1) = 0
    return 0 if n <= 1 else 2 * rec_f(n // 3) + n


def calls_g(n):        # calls: C(n) = 1 + 4 C(n//2), C(<=1) = 1
    return 1 if n <= 1 else 1 + 4 * calls_g(n // 2)


for n in range(1, 200):
    sf = run_counted(F_SRC, "f", n)
    assert sum(sf["rounds"]) == rec_f(n), n                    # the loop is the f(n) = n term, the two calls the 2T(n/3)
    assert sf["calls"] == (1 if n <= 1 else 1 + 2 * run_counted(F_SRC, "f", n // 3)["calls"])
    sg = run_counted(G_SRC, "g", n)
    assert sg["calls"] == calls_g(n), n                        # four calls per call: 4T(n/2)
    assert set(sg["rounds"]) <= {0, 4}                          # every non-base call loops exactly 4 times: O(1)
assert calls_g(16) == 341 == 1 + 4 * calls_g(8) and calls_g(8) == 85

# exam 25B-A-Q1b: MASHU(Q) = if Q not empty: x = dequeue; MASHU(Q); enqueue(x)
Q = BANK["25B-A-Q1b"]
assert "MASHU" in Q["question"] and Q["contextId"] == "25B-A-c1" and Q.get("correctId") is None
assert "T(n-1)" in Q["solution"].replace(" ", "") and "O(1)" in Q["solution"]
M_SRC = ["MASHU(Q)",
         "    If not IS-EMPTY(Q)",
         "        x = DEQUEUE(Q)",
         "        MASHU(Q)",
         "        ENQUEUE(x, Q)"]


def mashu(q, log):
    log.append(len(q))                  # one call per queue size
    ops = 1                             # IS-EMPTY
    if q:
        x = q.popleft()
        ops += 1
        mashu(q, log)
        q.append(x)
        ops += 1
    assert ops <= 3                     # constant work outside the single recursive call
    return q


LOG = []
QQ = mashu(deque([6, 12, 4, 53, 8, 17]), LOG)
assert list(QQ) == [17, 8, 53, 4, 12, 6]                        # it reverses the queue
assert LOG == [6, 5, 4, 3, 2, 1, 0]                             # 7 calls: sizes n, n-1, ..., 0 -> T(n) = T(n-1) + O(1)

# ---------------------------------------------------------------- stage parts
EQ_I = w.eq("ie", [("lhs", "T(n)=", ""), ("a", "a", "p-a"), ("b", "T(n/b)", "p-b"), ("f", "+\\,f(n)", "p-f")])
EQ_1 = w.eq("e1q", [("lhs", "T(n)=", ""), ("a", "2", "p-a"), ("b", "T(n/3)", "p-b"), ("f", "+\\,O(n)", "p-f")])
EQ_2 = w.eq("e2q", [("lhs", "T(n)=", ""), ("a", "4", "p-a"), ("b", "T(n/2)", "p-b"), ("f", "+\\,O(1)", "p-f")])
EQ_X = w.eq("xq", [("lhs", "T(n)=", ""), ("b", "T(n-1)", "p-b"), ("f", "+\\,O(1)", "p-f")])
C1 = w.code("e1", F_SRC, tags={1: "$T(1)=O(1)$", 4: "$O(n)$", 6: "$2\\times T(n/3)$"})
C2 = w.code("e2", G_SRC, tags={1: "$T(1)=O(1)$", 4: "$4$ סיבובים", 5: "$4\\times T(n/2)$"}, warn=(4,))
CX = w.code("xc", M_SRC, size=32, tags={1: "$O(1)$", 2: "$O(1)$", 3: "$T(n-1)$", 4: "$O(1)$"})

M = "מָאשׁוּ"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקרוא פונקציה רקורסיבית, ולכתוב את נוסחת הנסיגה של זמן הריצה שלה."),
    P("נעבור על שתי פונקציות שורה אחרי שורה, ונראה איפה טועים הכי הרבה."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">R01 · נוסחאות נסיגה</div><h1>מקוד לנוסחת נסיגה</h1>'
         '<p>לקרוא פונקציה רקורסיבית ולכתוב את נוסחת הנסיגה של זמן הריצה שלה: כמה קריאות, באיזה גודל, '
         'וכמה עבודה בכל קריאה.</p>', layout="title")

idea = Scene("idea", "המתכון", [
    P("זמן הריצה של פונקציה רקורסיבית מתואר בנוסחת נסיגה.", do=show("ie-lhs")),
    P("$T(n)$ הוא הזמן על קלט בגודל $n$, והנוסחה מתארת אותו בעזרת הזמן על קלטים קטנים יותר."),
    P("כדי לכתוב אותה עונים על שלוש שאלות. ראשונה: כמה קריאות רקורסיביות יש? זה המקדם $a$.",
      do=show("ie-a", "i-c1")),
    P("שנייה: על איזה גודל קלט רצה כל קריאה? זה מה שבתוך הסוגריים, למשל $n/b$ או $n-1$.",
      say="שנייה: על איזה גודל קלט רצה כל קריאה? זה מה שבתוך הסוגריים, למשל אֶן חלקי בִּי, או אֶן פחות אחת.",
      do=show("ie-b", "i-c2")),
    P("שלישית: כמה עבודה נעשית מחוץ לקריאות? השוואות, לולאות, העתקות. זה $f(n)$, והוא נכתב בסוף.",
      do=show("ie-f", "i-c3")),
    P("ועוד דבר אחד: הבסיס. כשהקלט קטן מספיק, הזמן קבוע.", do=show("i-c4"), hold=0.3),
    P("שימו לב: הנוסחה מתארת קריאה **אחת**. את העבודה שלה, ואת הקריאות שהיא פותחת.", do=show("i-r")),
    P("את כל העבודה של כל הקריאות סוכמים רק כשפותרים את הנוסחה. זה יגיע ברמות הבאות.", hold=0.4),
], stage=f'<div class="stack">{EQ_I}</div>',
   panel=st.card("i-c1", "ex", "כמה קריאות? המקדם $a$")
         + st.card("i-c2", "ex", "על איזה גודל? $T(n/b)$, $T(n-1)$")
         + st.card("i-c3", "ex", "עבודה מחוץ לקריאות: $f(n)$")
         + st.card("i-c4", "plain", "בסיס: $T(1)=O(1)$")
         + st.card("i-r", "rule", "🔑 קריאה <b>אחת</b>: העבודה שלה והקריאות שהיא פותחת"))

ex1 = Scene("ex1", "דוגמה ראשונה", [
    P("נתחיל בפונקציה הזו. נעבור עליה שורה אחרי שורה.", do=show("e1")),
    P("קודם הבסיס: כש-$n$ קטן או שווה לאחת, היא מחזירה מיד. זה $T(1)=O(1)$.",
      do=show("e1-hl-1", "e1-hl-2", "e1-tg-1")),
    P("עכשיו השורה האחרונה. יש בה **שתי** קריאות רקורסיביות, ולכן המקדם הוא שתיים.",
      do=hide("e1-hl-1", "e1-hl-2") + show("e1-hl-6", "e1q-lhs", "e1q-a")),
    P("כל קריאה מקבלת $n$ חלקי שלוש. לכן כל אחת מהן היא $T(n/3)$.", do=show("e1-tg-6", "e1q-b")),
    P("נשארה העבודה שמחוץ לקריאות: הלולאה עוברת $n$ פעמים, וכל סיבוב עולה זמן קבוע.",
      do=hide("e1-hl-6") + show("e1-hl-4", "e1-hl-5")),
    P("לכן העבודה הזו היא $O(n)$, וזה האיבר האחרון בנוסחה.", do=show("e1-tg-4", "e1q-f")),
    P("והנוסחה המלאה: $T(n)=2T(n/3)+O(n)$.", do=hide("e1-hl-4", "e1-hl-5") + show("a-r"), hold=0.3,
      say="והנוסחה המלאה: טִי של אֶן שווה פעמיים טִי של אֶן חלקי שלוש, ועוד אוֹ של אֶן."),
    P("ושימו לב: שתי קריאות הן **פעמיים** $T$. לא $T(2n)$, ולא $T(n)$ בריבוע.", do=show("a-t"),
      say="ושימו לב: שתי קריאות הן פעמיים טִי. לא טִי של שתיים אֶן, ולא טִי של אֶן בריבוע."),
    P("הזמנים של שתי הקריאות פשוט מתחברים, וכל אחת רצה על קלט בגודל שליש.", hold=0.4),
], stage=f'<div class="stack">{C1}{EQ_1}</div>',
   panel=st.card("a-r", "rule", "🔑 $T(n)=2T(n/3)+O(n)$")
         + st.card("a-t", "trap", "⚠️ שתי קריאות: $2T(\\cdot)$, לא $T(2n)$ ולא $T(n)^2$"))

ex2 = Scene("ex2", "קריאה בתוך לולאה", [
    P("הפונקציה השנייה נראית אחרת: הקריאה הרקורסיבית נמצאת **בתוך לולאה**.", do=show("e2")),
    P("הבסיס זהה: כש-$n$ קטן או שווה לאחת, זמן קבוע.", do=show("e2-hl-1", "e2-hl-2", "e2-tg-1")),
    P("בקוד כתובה קריאה אחת בלבד. אבל היא רצה בכל סיבוב של הלולאה.",
      do=hide("e2-hl-1", "e2-hl-2") + show("e2-hl-5")),
    P("והלולאה רצה ארבע פעמים. לכן יש ארבע קריאות, וכל אחת על $n$ חלקי שתיים.",
      do=show("e2-hl-4", "e2-tg-4", "e2-tg-5", "e2q-lhs", "e2q-a", "e2q-b")),
    P("ומה העבודה מחוץ לקריאות? ארבעה סיבובים של חיבור. מספר קבוע, שלא תלוי ב-$n$.", do=show("b-c")),
    P("לכן זו עבודה קבועה, $O(1)$, ולא $O(n)$.", do=show("e2q-f")),
    P("והנוסחה: $T(n)=4T(n/2)+O(1)$.", do=hide("e2-hl-4", "e2-hl-5") + show("b-r"), hold=0.3,
      say="והנוסחה: טִי של אֶן שווה ארבע טִי של אֶן חלקי שתיים, ועוד אוֹ של אחת."),
    P("המלכודת: לראות לולאה ולכתוב $O(n)$. אבל לולאה של ארבעה סיבובים היא עבודה קבועה.", do=show("b-t")),
    P("וקריאה בתוך לולאה נספרת פעם אחת **לכל סיבוב**: ארבעה סיבובים, ארבע קריאות.", hold=0.3),
    P("אפשר לבדוק בהרצה: על קלט בגודל 16 יש 341 קריאות. בדיוק אחת, ועוד ארבע כפול 85, שהן הקריאות על 8.",
      do=show("b-k"), hold=0.4),
], stage=f'<div class="stack">{C2}{EQ_2}</div>',
   panel=st.card("b-c", "plain", "מחוץ לקריאות: $4$ חיבורים, לא תלוי ב-$n$")
         + st.card("b-r", "rule", "🔑 $T(n)=4T(n/2)+O(1)$")
         + st.card("b-t", "trap", "⚠️ לולאה של $4$ סיבובים היא $O(1)$, ולא $O(n)$")
         + st.card("b-k", "ex", "הרצה על $16$: $1+4\\cdot 85=341$ קריאות"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>הפונקציה <span dir="ltr">MASHU</span> מקבלת תור $Q$ '
        'עם $n$ איברים. כתבו נוסחת נסיגה עבור זמן הריצה שלה.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: הפונקציה MASHU מקבלת תור, וצריך לכתוב נוסחת נסיגה לזמן הריצה שלה.",
      say=f"סעיף ממבחן: הפונקציה {M} מקבלת תור, וצריך לכתוב נוסחת נסיגה לזמן הריצה שלה."),
    P("גודל הקלט $n$ הוא מספר האיברים בתור.", do=show("xc")),
    P("הבסיס: תור ריק. הפונקציה בודקת תנאי אחד ויוצאת, בזמן קבוע.", do=show("xc-hl-1", "xc-tg-1")),
    P("אחרת, היא מוציאה איבר מראש התור. עכשיו נשארו בתור $n-1$ איברים.",
      do=hide("xc-hl-1") + show("xc-hl-2")),
    P("ואז קריאה רקורסיבית **אחת**, על התור הזה. כלומר $T(n-1)$.",
      do=hide("xc-hl-2") + show("xc-hl-3", "xc-tg-3", "xq-lhs", "xq-b")),
    P("בסוף היא מכניסה את האיבר בחזרה, לסוף התור. כך התור כולו מתהפך.", do=hide("xc-hl-3") + show("xc-hl-4")),
    P("הוצאה והכנסה בתור עולות זמן קבוע. יחד עם הבדיקה, זו עבודה של $O(1)$.",
      do=hide("xc-hl-4") + show("xc-tg-2", "xc-tg-4", "xq-f")),
    P("והתשובה: $T(n)=T(n-1)+O(1)$, ותור ריק עולה זמן קבוע.", do=show("x-r"), hold=0.3,
      say="והתשובה: טִי של אֶן שווה טִי של אֶן פחות אחת, ועוד אוֹ של אחת. ותור ריק עולה זמן קבוע."),
    P("מלכודת ראשונה: לכתוב פעמיים $T(n-1)$, כי יש בקוד שתי פעולות על התור.", do=show("x-t1"),
      say="מלכודת ראשונה: לכתוב פעמיים טִי של אֶן פחות אחת, כי יש בקוד שתי פעולות על התור."),
    P("אבל הוצאה והכנסה הן לא קריאות. הקריאה הרקורסיבית מופיעה פעם אחת בלבד."),
    P("מלכודת שנייה: לכתוב $O(n)$, כאילו הוצאה מהתור עוברת על כל האיברים. היא לא: היא בזמן קבוע.",
      do=show("x-t2")),
    P("ובהרצה על תור של שישה איברים יש שבע קריאות: אחת לכל גודל, משש ועד אפס.", do=show("x-k"), hold=0.5),
], stage=f'<div class="stack">{CX}{EQ_X}</div>',
   panel=STEM
         + st.card("x-r", "rule", "🔑 $T(n)=T(n-1)+O(1)$")
         + st.card("x-t1", "trap", "⚠️ שתי פעולות על התור הן לא $2T(n-1)$")
         + st.card("x-t2", "trap", "⚠️ הוצאה והכנסה: $O(1)$, לא $O(n)$")
         + st.card("x-k", "ex", "$n=6$: קריאות בגדלים $6,5,4,3,2,1,0$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מספר הקריאות בגוף הפונקציה הוא המקדם $a$, וקריאה בתוך לולאה נספרת לכל סיבוב.", do=show("r-1")),
    P("מה שבתוך הסוגריים הוא גודל הקלט החדש: $n$ חלקי שלוש, $n$ חלקי שתיים, או $n$ פחות אחת.", do=show("r-2")),
    P("העבודה מחוץ לקריאות היא $f(n)$: לולאה על $n$ היא $O(n)$, ומספר קבוע של פעולות הוא $O(1)$.",
      do=show("r-3")),
    P("ובסיס בזמן קבוע. ברמה הבאה נתחיל לפתור את הנוסחאות האלה. נתראה שם.", do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$T(n)=a\\,T(n/b)+f(n)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $a$ = מספר הקריאות (בלולאה: לכל סיבוב)")
         + st.card("r-2", "rule", "🔑 בסוגריים: גודל הקלט החדש")
         + st.card("r-3", "rule", "🔑 $f(n)$ = העבודה של קריאה אחת")
         + st.card("r-4", "trap", "⚠️ לולאה קבועה היא $O(1)$; שתי קריאות הן $2T$"))

VIDEO = Video("R01", "recurrences", "מקוד לנוסחת נסיגה", [title, idea, ex1, ex2, exam, recap],
              bank={"25B-A-Q1b": None})
