# -*- coding: utf-8 -*-
"""R02 · פיתוח הנוסחה (איטרציה) — video script (build: tools/video/vid.py R02).

Source: courses/recurrences/C02.js (lesson + goal). Exam anchor: 19B-A-Q1a (the recurrence of What(A,k,m), which checks
a palindrome from both ends: T(n)=T(n-2)+3), an open question that no guided quiz uses. The video writes the
recurrence (as the exam asks) and then unrolls it to Theta(n).
Worked examples are new recurrences: T(n)=T(n-1)+n^2 -> Theta(n^3) and T(n)=T(n/2)+log n -> Theta(log^2 n).
Both are bounded by "count x largest term" from above and "half the terms x the middle term" from below, so no
closed-form sum formula is shown (1+2+...+n = n(n+1)/2 would answer C02-Q2/Q4 by plug-in).
Avoided on purpose: every C02 quiz case (T(n-1)+5, T(n-1)+n, T(n/2)+1, T(100) of T(n-1)+n, T(n/2)+n, 2T(n-1)+1),
the planned T(n/3)+1 and 3T(n-1)+1 (numeric twins of C02-Q3 and C02-Q6) and 25B-B-Q1b (= quiz T(n-1)+5).
Note: the exam answer Theta(n) has the same shape as C02-Q1 (constant per step); the video's point is the step of 2.
"""
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w


# ---------------------------------------------------------------- examples (verified)
def t1(n):                          # T(n) = T(n-1) + n^2, T(1) = 1
    s = 1
    for j in range(2, n + 1):
        s += j * j
    return s


for n in range(1, 400):
    S = t1(n)
    assert S == sum(j * j for j in range(1, n + 1))             # the unrolled sum n^2 + (n-1)^2 + ... + 2^2 + T(1)
    assert S <= n ** 3                                           # n terms, each <= n^2
    assert S >= n ** 3 / 8                                       # the n/2 largest terms are each >= (n/2)^2
assert t1(4) == 30 == 16 + 9 + 4 + 1


def t2(n):                          # T(n) = T(n/2) + log2 n, T(1) = 0, n a power of 2
    return 0 if n == 1 else t2(n // 2) + int(math.log2(n))


for L in range(1, 60):
    S = t2(2 ** L)
    assert S == sum(range(1, L + 1))                             # L + (L-1) + ... + 1: log n steps, shrinking terms
    assert L * L / 4 <= S <= L * L                               # half the terms are >= L/2; every term <= L
assert t2(1024) == 55 and 25 <= 55 <= 100

# exam 19B-A-Q1a: What(A,k,m)
Q = BANK["19B-A-Q1a"]
assert "What" in Q["question"] and Q.get("correctId") is None
assert "T(n)=T(n-2)+3" in Q["solution"].replace(" ", "")
W_SRC = ["Bool What(int A[], int k, int m){",
         "    if m-k<1 return 1;",
         "    if A[k]≠A[m] return 0;",
         "    return(What(A,k+1,m-1));",
         "}"]


def what(A, k, m, log):
    log.append(m - k + 1)                                        # size of the range of this call
    if m - k < 1:
        return 1
    if A[k] != A[m]:
        return 0
    return what(A, k + 1, m - 1, log)


for n in range(1, 60):
    pal = [None] + [min(i, n + 1 - i) for i in range(1, n + 1)]  # a palindrome: the worst case, it never stops early
    log = []
    assert what(pal, 1, n, log) == 1
    assert log == list(range(n, 0, -2)) + ([0] if n % 2 == 0 else [])   # sizes n, n-2, n-4, ...: T(n) = T(n-2) + c
    calls = len(log)
    assert calls == n // 2 + 1                                   # about n/2 steps, each constant work: Theta(n)
    tn = 3 * (calls - 1) + 1                                     # T(n) = 3k + T(1) with k = n//2
    assert n / 2 <= tn <= 2 * n
bad = [None, 1, 2, 3, 4, 1]
log = []
log = []
assert what([None] + [1, 2, 3, 4, 5, 5, 4, 3, 2, 1], 1, 10, log) == 1 and log == [10, 8, 6, 4, 2, 0]
log = []
assert what(bad, 1, 5, log) == 0 and log == [5, 3]                # it can stop early: the recurrence is the worst case

# ---------------------------------------------------------------- stage parts
GEN = w.steps("g", ["T(n)=f(n)+T(n-1)",
                    "\\phantom{T(n)}=f(n)+f(n-1)+T(n-2)",
                    "\\phantom{T(n)}=f(n)+f(n-1)+f(n-2)+T(n-3)",
                    ("p-f", "\\phantom{T(n)}=f(n)+f(n-1)+\\ldots+f(2)+T(1)")], size=40)
U1 = w.steps("u", ["T(n)=n^2+T(n-1)",
                   "\\phantom{T(n)}=n^2+(n-1)^2+T(n-2)",
                   "\\phantom{T(n)}=n^2+(n-1)^2+(n-2)^2+T(n-3)",
                   ("p-b", "\\phantom{T(n)}=n^2+(n-1)^2+\\ldots+(n-k+1)^2+T(n-k)"),
                   ("p-f", "\\phantom{T(n)}=n^2+(n-1)^2+\\ldots+2^2+T(1)")], size=36)
U2 = w.steps("v", ["T(n)=\\log n+T(n/2)",
                   "\\phantom{T(n)}=\\log n+\\log\\frac n2+T(n/4)",
                   "\\phantom{T(n)}=\\log n+(\\log n-1)+(\\log n-2)+T(n/8)",
                   ("p-b", "\\phantom{T(n)}=\\log n+(\\log n-1)+\\ldots+(\\log n-k+1)+T(n/2^k)"),
                   ("p-f", "\\phantom{T(n)}=\\log n+(\\log n-1)+\\ldots+1+T(1)")], size=34)
UX = w.steps("xu", ["T(n)=3+T(n-2)",
                    "\\phantom{T(n)}=3+3+T(n-4)",
                    ("p-b", "\\phantom{T(n)}=3k+T(n-2k)"),
                    ("p-f", "k\\approx n/2:\\quad T(n)\\approx \\tfrac{3n}{2}=\\Theta(n)")], size=36)
CX = w.code("xc", W_SRC, size=27, tags={1: "$O(1)$", 2: "$O(1)$", 3: "$T(n-2)$"})

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לפתור נוסחת נסיגה בהצבה חוזרת: מפתחים אותה צעד אחרי צעד, עד שרואים דפוס."),
    P("נפתח שתי נוסחאות, אחת שמקטינה בחיסור ואחת שמקטינה בחילוק."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">R02 · נוסחאות נסיגה</div><h1>פיתוח הנוסחה (איטרציה)</h1>'
         '<p>להציב את הנוסחה בתוך עצמה, לכתוב את הדפוס בצעד $k$, לעצור בבסיס ולסכום את מה שנצבר.</p>',
   layout="title")

idea = Scene("idea", "המתכון", [
    P("הדרך הכי ישירה לפתור נוסחת נסיגה: להציב אותה בתוך עצמה, שוב ושוב.", do=show("g-0")),
    P("במקום $T(n-1)$ שבצד ימין, כותבים את מה שהנוסחה אומרת עליו.", do=show("g-1", "i-c1"),
      say="במקום טִי של אֶן פחות אחת שבצד ימין, כותבים את מה שהנוסחה אומרת עליו."),
    P("ועוד פעם. אחרי שלושה צעדים כבר רואים דפוס.", do=show("g-2")),
    P("את הדפוס כותבים לצעד כללי $k$: מה שנצבר עד עכשיו, ועוד $T$ של הגודל שנשאר.", do=show("i-c2")),
    P("עוצרים כשהגודל שנשאר מגיע לבסיס, וסוכמים את כל מה שנצבר.", do=show("g-3", "i-c3"), hold=0.3),
    P("ומספר הצעדים תלוי בצורת ההקטנה: חיסור של אחת נותן בערך $n$ צעדים.", do=show("i-t")),
    P("וחילוק בשתיים נותן רק $\\log n$ צעדים. זה ההבדל הכי חשוב בין הנוסחאות.", hold=0.4),
], stage=f'<div class="stack">{GEN}</div>',
   panel=st.card("i-c1", "ex", "מציבים את הנוסחה במקום $T$ שבצד ימין")
         + st.card("i-c2", "ex", "דפוס בצעד $k$: מה שנצבר, ועוד $T$ של מה שנשאר")
         + st.card("i-c3", "rule", "🔑 עוצרים בבסיס, ואז סוכמים")
         + st.card("i-t", "trap", "⚠️ חיסור: כ-$n$ צעדים. חילוק: $\\log n$ צעדים"))

ex1 = Scene("ex1", "דוגמה ראשונה", [
    P("נתחיל ב-$T(n)=T(n-1)+n^2$, עם בסיס בזמן קבוע.", do=show("u-0"),
      say="נתחיל בטִי של אֶן שווה טִי של אֶן פחות אחת, ועוד אֶן בריבוע. עם בסיס בזמן קבוע."),
    P("מציבים: $T(n-1)$ הוא $n-1$ בריבוע, ועוד $T(n-2)$.", do=show("u-1"),
      say="מציבים: טִי של אֶן פחות אחת הוא אֶן פחות אחת בריבוע, ועוד טִי של אֶן פחות שתיים."),
    P("ועוד צעד: נוסף $n-2$ בריבוע, ונשאר $T(n-3)$.", do=show("u-2"),
      say="ועוד צעד: נוסף אֶן פחות שתיים בריבוע, ונשאר טִי של אֶן פחות שלוש."),
    P("הדפוס: אחרי $k$ צעדים נצברו $k$ ריבועים, מ-$n$ ומטה, ונשאר $T(n-k)$.", do=show("u-3"),
      say="הדפוס: אחרי קֵיי צעדים נצברו קֵיי ריבועים, מאֶן ומטה, ונשאר טִי של אֶן פחות קֵיי."),
    P("הבסיס מגיע כש-$n-k=1$. אז נשאר סכום הריבועים מ-$n$ ועד אחת.", do=show("u-4"), hold=0.3,
      say="הבסיס מגיע כשאֶן פחות קֵיי שווה אחת. אז נשאר סכום הריבועים מאֶן ועד אחת."),
    P("כמה זה? חסם עליון: יש $n$ איברים, וכל אחד לכל היותר $n^2$. לכן הסכום לכל היותר $n^3$.",
      do=show("a-up")),
    P("חסם תחתון: החצי הגדול של האיברים, $n/2$ איברים, כל אחד לפחות $n/2$ בריבוע.", do=show("a-lo"),
      say="חסם תחתון: החצי הגדול של האיברים, אֶן חלקי שתיים איברים, כל אחד לפחות אֶן חלקי שתיים, בריבוע."),
    P("לכן הסכום לפחות $n^3/8$. שני החסמים הם $n^3$ כפול קבוע, ולכן $\\Theta(n^3)$.", do=show("a-r"), hold=0.3),
    P("המלכודת: לחשוב שיש $\\log n$ צעדים. כאן מחסרים אחת בכל צעד, ולכן יש $n$ צעדים.", do=show("a-t")),
], stage=f'<div class="stack">{U1}</div>',
   panel=st.card("a-up", "ex", "עליון: $n$ איברים, כל אחד $\\le n^2$, סה״כ $\\le n^3$")
         + st.card("a-lo", "ex", "תחתון: $\\tfrac n2$ איברים, כל אחד $\\ge (\\tfrac n2)^2$, סה״כ $\\ge \\tfrac{n^3}{8}$")
         + st.card("a-r", "rule", "🔑 $T(n)=\\Theta(n^3)$")
         + st.card("a-t", "trap", "⚠️ חיסור של $1$: יש $n$ צעדים, לא $\\log n$"))

ex2 = Scene("ex2", "הקטנה בחילוק", [
    P("עכשיו נוסחה שמחלקת: $T(n)=T(n/2)+\\log n$.", do=show("v-0"),
      say="עכשיו נוסחה שמחלקת: טִי של אֶן שווה טִי של אֶן חלקי שתיים, ועוד לוג אֶן."),
    P("מציבים: $T(n/2)$ מוסיף לוג של $n/2$, שהוא $\\log n$ פחות אחת. הלוג כאן בבסיס שתיים.",
      do=show("v-1"),
      say="מציבים: טִי של אֶן חלקי שתיים מוסיף לוג של אֶן חלקי שתיים, שהוא לוג אֶן פחות אחת. הלוג כאן בבסיס שתיים."),
    P("ועוד צעד: הלוג של $n/4$ הוא $\\log n$ פחות שתיים.", do=show("v-2"),
      say="ועוד צעד: הלוג של אֶן חלקי ארבע הוא לוג אֶן פחות שתיים."),
    P("הדפוס: אחרי $k$ צעדים נשאר $T(n/2^k)$, ונצברו $k$ לוגים, כל אחד קטן באחת מהקודם.", do=show("v-3"),
      say="הדפוס: אחרי קֵיי צעדים נשאר טִי של אֶן חלקי שתיים בחזקת קֵיי, ונצברו קֵיי לוגים, כל אחד קטן באחת מהקודם."),
    P("הבסיס: $n/2^k=1$, כלומר $k=\\log n$. אז נשאר הסכום מ-$\\log n$ ועד אחת.", do=show("v-4"), hold=0.3,
      say="הבסיס: אֶן חלקי שתיים בחזקת קֵיי שווה אחת, כלומר קֵיי שווה לוג אֶן. אז נשאר הסכום מלוג אֶן ועד אחת."),
    P("אותו טריק של חסמים: $\\log n$ איברים, כל אחד לכל היותר $\\log n$. ובחצי מהם, כל אחד לפחות חצי $\\log n$.",
      do=show("b-b"),
      say="אותו טריק של חסמים: לוג אֶן איברים, כל אחד לכל היותר לוג אֶן. ובחצי מהם, כל אחד לפחות חצי לוג אֶן."),
    P("לכן הסכום בין רבע לוג אֶן בריבוע ובין לוג אֶן בריבוע: $\\Theta(\\log^2 n)$.", do=show("b-r"),
      say="לכן הסכום בין רבע לוג אֶן בריבוע ובין לוג אֶן בריבוע: תטא של לוג בריבוע של אֶן."),
    P("בדיקה עם $n=1024$: הלוג הוא עשר, והסכום עשר ועוד תשע ועד אחת, 55. בין 25 ל-100.", do=show("b-k"),
      say="בדיקה עם אֶן שווה 1024: הלוג הוא עשר, והסכום עשר ועוד תשע ועד אחת, 55. בין 25 ל-100."),
    P("המלכודת: לכתוב $\\log n$ כפול מספר הצעדים, כאילו כל צעד מוסיף $\\log n$. בכל צעד הלוג קטן באחת.",
      do=show("b-t"), hold=0.4,
      say="המלכודת: לכתוב לוג אֶן כפול מספר הצעדים, כאילו כל צעד מוסיף לוג אֶן. בכל צעד הלוג קטן באחת."),
], stage=f'<div class="stack">{U2}</div>',
   panel=st.card("b-b", "ex", "$\\log n$ איברים, כל אחד $\\le\\log n$; חציים $\\ge\\tfrac12\\log n$")
         + st.card("b-r", "rule", "🔑 $T(n)=\\Theta(\\log^2 n)$")
         + st.card("b-k", "ex", "$n=1024$: $10+9+\\ldots+1=55$, ו-$25\\le55\\le100$")
         + st.card("b-t", "trap", "⚠️ האיבר שנוסף קטן בכל צעד: $\\log\\frac{n}{2^k}=\\log n-k$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>הפונקציה <span dir="ltr">What(A,1,n)</span> '
        'בודקת את המערך משני קצותיו. כתבו נוסחת נסיגה לזמן הריצה שלה כתלות ב-$n$.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: הפונקציה What מקבלת מערך ושני אינדקסים, ובודקת אותו משני הקצוות.", do=show("xc"),
      say="סעיף ממבחן: הפונקציה ווֹט מקבלת מערך ושני אינדקסים, ובודקת אותו משני הקצוות."),
    P("גודל הקלט הוא מספר התאים בין שני האינדקסים. בקריאה הראשונה זה כל המערך, $n$ תאים."),
    P("הבסיס: כשנשאר תא אחד או אפס תאים, היא מחזירה מיד.", do=show("xc-hl-1", "xc-tg-1")),
    P("אחרת היא משווה את שני הקצוות. אם הם שונים היא עוצרת, אבל במקרה הגרוע היא ממשיכה.",
      do=hide("xc-hl-1") + show("xc-hl-2", "xc-tg-2")),
    P("והקריאה הרקורסיבית מזיזה את **שני** האינדקסים פנימה. הטווח קטן בשניים: $T(n-2)$.",
      do=hide("xc-hl-2") + show("xc-hl-3", "xc-tg-3"),
      say="והקריאה הרקורסיבית מזיזה את שני האינדקסים פנימה. הטווח קטן בשניים: טִי של אֶן פחות שתיים."),
    P("עם שלוש פעולות קבועות בכל קריאה: $T(n)=T(n-2)+3$, ו-$T(1)=1$.", do=hide("xc-hl-3") + show("x-r"),
      say="עם שלוש פעולות קבועות בכל קריאה: טִי של אֶן שווה טִי של אֶן פחות שתיים, ועוד שלוש. וטִי של אחת שווה אחת."),
    P("עכשיו נפתח אותה: שלוש, ועוד שלוש, ונשאר $T(n-4)$.", do=show("xu-0", "xu-1"),
      say="עכשיו נפתח אותה: שלוש, ועוד שלוש, ונשאר טִי של אֶן פחות ארבע."),
    P("אחרי $k$ צעדים: שלוש כפול $k$, ועוד $T(n-2k)$.", do=show("xu-2"),
      say="אחרי קֵיי צעדים: שלוש כפול קֵיי, ועוד טִי של אֶן פחות שתיים קֵיי."),
    P("הבסיס מגיע כש-$k$ הוא בערך חצי $n$. לכן בערך שלוש חצאי $n$, כלומר $\\Theta(n)$.", do=show("xu-3"),
      hold=0.3, say="הבסיס מגיע כשקֵיי הוא בערך חצי אֶן. לכן בערך שלושה חצאים כפול אֶן, כלומר תטא של אֶן."),
    P("מלכודת ראשונה: לכתוב $T(n-1)$. אבל כל קריאה מורידה תא מכל צד, שניים בסך הכול.", do=show("x-t1"),
      say="מלכודת ראשונה: לכתוב טִי של אֶן פחות אחת. אבל כל קריאה מורידה תא מכל צד, שניים בסך הכול."),
    P("מלכודת שנייה: לחשוב שחצי מהצעדים משנה את הסדר. חצי $n$ הוא עדיין $\\Theta(n)$.", do=show("x-t2"),
      say="מלכודת שנייה: לחשוב שחצי מהצעדים משנה את הסדר. חצי אֶן הוא עדיין תטא של אֶן."),
    P("ובהרצה על פלינדרום באורך עשר יש שש קריאות: בגדלים עשר, שמונה, שש, ארבע, שתיים ואפס.",
      do=show("x-k"), hold=0.5),
], stage=f'<div class="stack">{CX}{UX}</div>',
   panel=STEM
         + st.card("x-r", "rule", "🔑 $T(n)=T(n-2)+3$, $T(1)=1$")
         + st.card("x-t1", "trap", "⚠️ שני הקצוות זזים: $n-2$, לא $n-1$")
         + st.card("x-t2", "trap", "⚠️ $\\tfrac n2$ צעדים הם עדיין $\\Theta(n)$")
         + st.card("x-k", "ex", "$n=10$: קריאות בגדלים $10,8,6,4,2,0$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מציבים את הנוסחה בתוך עצמה שלוש פעמים, וכותבים את הדפוס בצעד $k$.", do=show("r-1")),
    P("עוצרים כשהגודל מגיע לבסיס: חיסור נותן בערך $n$ צעדים, וחילוק בשתיים נותן $\\log n$.", do=show("r-2")),
    P("ואת הסכום חוסמים: מספר האיברים כפול הגדול שבהם מלמעלה, וחצי מהם כפול האמצעי מלמטה.", do=show("r-3")),
    P("ברמה הבאה נראה את אותו סכום בצורה אחרת: עץ הרקורסיה. נתראה שם.", do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$T(n)=f(n)+T(\\ldots)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 שלושה צעדים, ואז דפוס בצעד $k$")
         + st.card("r-2", "rule", "🔑 חיסור: כ-$n$ צעדים. חילוק: $\\log n$")
         + st.card("r-3", "rule", "🔑 חסמים: מספר × הגדול, חצי × האמצעי")
         + st.card("r-4", "trap", "⚠️ האיבר שנוסף יכול לקטון מצעד לצעד"))

VIDEO = Video("R02", "recurrences", "פיתוח הנוסחה (איטרציה)", [title, idea, ex1, ex2, exam, recap],
              bank={"19B-A-Q1a": None})
