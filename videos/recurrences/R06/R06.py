# -*- coding: utf-8 -*-
"""R06 · מתי משפט האב לא חל — video script (build: tools/video/vid.py R06).

Source: courses/recurrences/C06.js (lesson + goal). Exam part: an original "בסגנון מבחן" question (bank={}):
T(n)=27T(n/3)+n^3 log n, (א) can the master theorem solve it (no: f is above n^3 only by a log factor),
(ב) solve it with a recursion tree (Theta(n^3 log^2 n)).
Not used on purpose: 24B-B-Q12 (3T(3n/2)+3n/2, "b<1") is a content twin of quiz C06-Q6 (T(3n/2)+n); the planned
T(n-2)+n "no b" example would answer C06-Q5 (why T(n-1)+n fails) by analogy; 8T(n/2)+... would reveal log_2 8 = 3
(C04-Q1).
Worked examples are new: 2T(n/2)+n log n (f above the threshold by a log: Theta(n log^2 n)) and 2T(n/2)+n/log n
(f below by a log: Theta(n log log n), the harmonic sum). The C06 quiz cases (4T(n/2)+n^2 log n and its level-3 sum,
T(n-1)+n, the "which can be solved" list, T(3n/2)+n) are never shown.
Level sums are exact (asserted for powers of b) and the Theta-claims are checked numerically at n=b^k for large k.
"""
import math
from mpmath import mp, mpf, log as mlog
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w

mp.dps = 50


def T_num(a, b, f, k):
    n = mpf(b) ** k
    return sum(mpf(a) ** i * f(n / mpf(b) ** i) for i in range(k)) + mpf(a) ** k


def ratio(a, b, f, g, k):
    return T_num(a, b, f, k) / g(mpf(b) ** k)


def stable(a, b, f, g, k1, k2, tol=0.05):
    return abs(ratio(a, b, f, g, k2) / ratio(a, b, f, g, k1) - 1) < tol


lg = lambda x: mlog(x, 2)
# ex1: 2T(n/2) + n log n: level i sums to n (log n - i)
for L in range(1, 40):
    n = 2 ** L
    sums = [2 ** i * (n // 2 ** i) * (L - i) for i in range(L)]
    assert sums == [n * (L - i) for i in range(L)]
    assert n * L * L / 4 <= sum(sums) <= n * L * L                     # the R02 bounds: Theta(n log^2 n)
f1 = lambda n: n * lg(n)
assert stable(2, 2, f1, lambda n: n * lg(n) ** 2, 400, 800)
assert not stable(2, 2, f1, lambda n: n * lg(n), 400, 800)
# no case holds: log n < n^eps eventually (eps = 0.01 at n = 2^2000)
assert mpf(2000) < mpf(2) ** (mpf("0.01") * 2000)
# ex2: 2T(n/2) + n/log n: level i sums to n/(log n - i), harmonic sum
for L in range(1, 40):
    n = 2 ** L
    s = sum(mpf(2 ** i) * (mpf(n) / 2 ** i) / (L - i) for i in range(L))
    assert abs(s - n * sum(mpf(1) / j for j in range(1, L + 1))) < 1e-20 * n
H = lambda L: sum(1.0 / j for j in range(1, L + 1))
assert all(math.log(L) <= H(L) <= math.log(L) + 1 for L in range(1, 3000))
f2 = lambda n: n / lg(n)
assert stable(2, 2, f2, lambda n: n * mlog(lg(n)), 1000, 2000)
assert not stable(2, 2, f2, lambda n: n, 1000, 2000, tol=0.05)
# exam (original): 27T(n/3) + n^3 log_3 n, level i sums to n^3 (log_3 n - i)
for L in range(1, 25):
    n = 3 ** L
    assert [27 ** i * (n // 3 ** i) ** 3 * (L - i) for i in range(L)] == [n ** 3 * (L - i) for i in range(L)]
f3 = lambda n: n ** 3 * mlog(n, 3)
assert stable(27, 3, f3, lambda n: n ** 3 * mlog(n) ** 2, 300, 600)
assert not stable(27, 3, f3, lambda n: n ** 3 * mlog(n), 300, 600)
assert round(math.log(27, 3)) == 3 == round(math.log(27) / math.log(3))

# ---------------------------------------------------------------- stage parts
T1 = w.tree("ta", [[("n\\log n", None)],
                   [("\\tfrac n2\\log\\tfrac n2", 0), ("\\tfrac n2\\log\\tfrac n2", 0)],
                   [("\\tfrac n4\\log\\tfrac n4", j // 2) for j in range(4)],
                   "\\vdots"],
            sums={0: "n\\log n", 1: "n(\\log n-1)", 2: "n(\\log n-2)", 3: "\\ldots,\\ n\\cdot 1"},
            w=660, sumw=330, font=22, rowh=100, boxh=58)
T2 = w.tree("tb", [[("\\tfrac{n}{\\log n}", None)],
                   [("\\tfrac{n/2}{\\log n-1}", 0), ("\\tfrac{n/2}{\\log n-1}", 0)],
                   "\\vdots"],
            sums={0: "\\tfrac{n}{\\log n}", 1: "\\tfrac{n}{\\log n-1}", 2: "\\ldots,\\ \\tfrac n1"},
            w=600, sumw=330, font=24, rowh=110, boxh=66)
TX = w.tree("tx", [[("n^3\\log n", None)],
                   [("\\cdots", None), ("(\\tfrac n3)^3\\log\\tfrac n3", 0), ("\\cdots", None)],
                   "\\vdots"],
            sums={0: "n^3 L", 1: "27\\cdot\\tfrac{n^3}{27}(L-1)=n^3(L-1)", 2: "n^3(L-i)"},
            w=520, sumw=480, font=24, rowh=100, boxh=58)
SX = w.steps("xs", ["n^3\\big(L+(L-1)+\\ldots+1\\big)",
                    ("p-f", "\\tfrac14 n^3L^2\\le T(n)\\le n^3L^2")], size=36)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לזהות נוסחה שמשפט האב לא יכול לפתור, ולפתור אותה בכל זאת, בעץ רקורסיה."),
    P("נראה שני מקרים שנופלים בין המקרים של המשפט."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R06 · נוסחאות נסיגה</div><h1>מתי משפט האב לא חל</h1>'
         '<p>לבדוק את הצורה ואת המקרים לפני שמחשבים, ולפתור בעץ רקורסיה כשאף מקרה לא מתקיים.</p>', layout="title")

idea = Scene("idea", "רשימת בדיקה", [
    P("משפט האב עובד רק לצורה אחת. לכן לפני שמחשבים, עוברים על רשימת בדיקה.", do=show("i-eq")),
    P("ראשית, הקלט מתחלק בקבוע $b$ גדול מאחת, ובאותו גודל בכל הקריאות.", do=show("i-c1"),
      say="ראשית, הקלט מתחלק בקבוע בִּי גדול מאחת, ובאותו גודל בכל הקריאות."),
    P("שנית, מספר הקריאות $a$ הוא קבוע, ולא תלוי ב-$n$.", do=show("i-c2"),
      say="שנית, מספר הקריאות אֵיי הוא קבוע, ולא תלוי באֶן."),
    P("ושלישית, מה ששוכחים: אחד משלושת המקרים צריך להתקיים באמת.", do=show("i-c3"), hold=0.3),
    P("והמקרים דורשים פער **בחזקה**. אם $f$ רחוקה מהרף רק בגורם של לוג, אף מקרה לא מתקיים.", do=show("i-r"),
      say="והמקרים דורשים פער בחזקה. אם אֶף רחוקה מהרף רק בגורם של לוג, אף מקרה לא מתקיים."),
    P("ואז אומרים: לא ניתן לפתור במשפט האב. אבל לנוסחה יש פתרון, ומוצאים אותו בעץ.", do=show("i-t"),
      hold=0.4),
], stage='<div class="stack"><div id="i-eq" class="bigmath h">$T(n)=aT(n/b)+f(n)$</div></div>',
   panel=st.card("i-c1", "ex", "חילוק בקבוע $b>1$, אותו גודל לכל הקריאות")
         + st.card("i-c2", "ex", "$a$ קבוע, $a\\ge1$")
         + st.card("i-c3", "ex", "אחד המקרים מתקיים")
         + st.card("i-r", "rule", "🔑 פער של $\\log n$ בלבד: אף מקרה")
         + st.card("i-t", "trap", "⚠️ ״לא במשפט האב״ זה לא ״אין פתרון״"))

ex1 = Scene("ex1", "לוג מעל הרף", [
    P("נתחיל ב-$T(n)=2T(n/2)+n\\log n$. הצורה בסדר: $a=2$, $b=2$.", do=show("a-eq"),
      say="נתחיל בטִי של אֶן שווה שתיים טִי של אֶן חלקי שתיים, ועוד אֶן לוג אֶן. הצורה בסדר: אֵיי שווה שתיים, ובִּי שווה שתיים."),
    P("הרף הוא $n$. ו-$f$ גדולה ממנו, אבל רק בגורם של $\\log n$.", do=show("a-c1"),
      say="הרף הוא אֶן. ואֶף גדולה ממנו, אבל רק בגורם של לוג אֶן."),
    P("מקרה 2 נכשל, כי $f$ לא שווה לרף. מקרה 3 נכשל, כי לוג קטן מכל חזקה חיובית של $n$, בסופו של דבר.",
      do=show("a-c2"),
      say="מקרה שתיים נכשל, כי אֶף לא שווה לרף. מקרה שלוש נכשל, כי לוג קטן מכל חזקה חיובית של אֶן, בסופו של דבר."),
    P("אז מציירים עץ. בשורש $n\\log n$. ברמה הבאה שני צמתים של $n/2$ כפול הלוג שלו.",
      do=hide("a-eq") + show("ta-L0", "ta-s0", "ta-L1", "ta-s1"),
      say="אז מציירים עץ. בשורש אֶן לוג אֶן. ברמה הבאה שני צמתים של אֶן חלקי שתיים כפול הלוג שלו."),
    P("ביחד: $n$ כפול $\\log n$ פחות אחת. ובכל רמה הלוג קטן באחת: ברמה $i$, $n$ כפול $\\log n$ פחות $i$.",
      do=show("ta-L2", "ta-s2", "ta-L3", "ta-s3"),
      say="ביחד: אֶן כפול לוג אֶן פחות אחת. ובכל רמה הלוג קטן באחת: ברמה אַיי, אֶן כפול לוג אֶן פחות אַיי."),
    P("סוכמים כמו ברמה 2: יש $\\log n$ רמות, וכל אחת לכל היותר $n\\log n$. וחציין לפחות חצי מזה.",
      do=show("a-c3"), hold=0.3,
      say="סוכמים כמו ברמה שתיים: יש לוג אֶן רמות, וכל אחת לכל היותר אֶן לוג אֶן. וחציין לפחות חצי מזה."),
    P("לכן $T(n)=\\Theta(n\\log^2 n)$: לוג אחד מהרמות, ולוג אחד מ-$f$.", do=show("a-r"),
      say="לכן טִי של אֶן שווה תטא של אֶן לוג בריבוע של אֶן: לוג אחד מהרמות, ולוג אחד מאֶף."),
    P("המלכודת: לבחור מקרה 3, כי $f$ גדולה מהרף. גדולה, אבל לא בחזקה.", do=show("a-t"), hold=0.4,
      say="המלכודת: לבחור מקרה שלוש, כי אֶף גדולה מהרף. גדולה, אבל לא בחזקה."),
], stage=f'<div class="stack"><div id="a-eq" class="bigmath h">$T(n)=2T(n/2)+n\\log n$</div>{T1}</div>',
   panel=st.card("a-c1", "ex", "רף $n$; $f=n\\log n$")
         + st.card("a-c2", "ex", "לא $\\Theta(n)$, ולא $\\Omega(n^{1+\\varepsilon})$")
         + st.card("a-c3", "ex", "$\\log n$ רמות, כל אחת $\\le n\\log n$")
         + st.card("a-r", "rule", "🔑 $T(n)=\\Theta(n\\log^2 n)$")
         + st.card("a-t", "trap", "⚠️ גדולה מהרף, אבל לא בחזקה: לא מקרה 3"))

ex2 = Scene("ex2", "לוג מתחת לרף", [
    P("והכיוון ההפוך: $T(n)=2T(n/2)+n/\\log n$. עכשיו $f$ קטנה מהרף, שוב רק בגורם של לוג.", do=show("tb-L0", "tb-s0"),
      say="והכיוון ההפוך: טִי של אֶן שווה שתיים טִי של אֶן חלקי שתיים, ועוד אֶן חלקי לוג אֶן. עכשיו אֶף קטנה מהרף, שוב רק בגורם של לוג."),
    P("מקרה 1 דורש פער בחזקה, ולכן גם כאן אף מקרה לא מתקיים.", do=show("b-c1"),
      say="מקרה אחד דורש פער בחזקה, ולכן גם כאן אף מקרה לא מתקיים."),
    P("בעץ, ברמה $i$ הסכום הוא $n$ חלקי $\\log n$ פחות $i$. הרמות גדלות לאט, עד $n$ ברמה האחרונה.",
      do=show("tb-L1", "tb-s1", "tb-L2", "tb-s2"),
      say="בעץ, ברמה אַיי הסכום הוא אֶן חלקי לוג אֶן פחות אַיי. הרמות גדלות לאט, עד אֶן ברמה האחרונה."),
    P("כלומר $n$ כפול אחת, ועוד חצי, ועוד שליש, וכן הלאה. זה הטור ההרמוני, והוא בערך הלוג של מספר האיברים.",
      do=show("b-c2"), hold=0.3,
      say="כלומר אֶן כפול אחת, ועוד חצי, ועוד שליש, וכן הלאה. זה הטור ההרמוני, והוא בערך הלוג של מספר האיברים."),
    P("יש $\\log n$ איברים, ולכן $T(n)=\\Theta(n\\log\\log n)$: קצת יותר מ-$n$.", do=show("b-r"),
      say="יש לוג אֶן איברים, ולכן טִי של אֶן שווה תטא של אֶן לוג לוג אֶן: קצת יותר מאֶן."),
    P("ושוב: ״לא במשפט האב״ לא אומר ״אין פתרון״. העץ נותן אותו.", hold=0.4),
], stage=f'<div class="stack">{T2}</div>',
   panel=st.card("b-c1", "ex", "$f=n/\\log n$: מתחת לרף $n$ רק בלוג")
         + st.card("b-c2", "ex", "$n\\,(1+\\tfrac12+\\ldots+\\tfrac1{\\log n})\\approx n\\ln\\log n$")
         + st.card("b-r", "rule", "🔑 $T(n)=\\Theta(n\\log\\log n)$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>נתונה $T(n)=27T(n/3)+n^3\\log n$. '
        '(א) האם ניתן לפתור במשפט האב? (ב) פתרו בעזרת עץ רקורסיה.</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: נתונה $T(n)=27T(n/3)+n^3\\log n$. האם משפט האב פותר אותה? ואם לא, פתרו בעץ.",
      say="שאלה בסגנון מבחן: נתונה טִי של אֶן שווה עשרים ושבע טִי של אֶן חלקי שלוש, ועוד אֶן בשלישית לוג אֶן. האם משפט האב פותר אותה? ואם לא, פתרו בעץ."),
    P("הצורה מתאימה. הרף: לוג בבסיס שלוש של עשרים ושבע הוא שלוש, כלומר $n^3$.", do=show("x-c1"),
      say="הצורה מתאימה. הרף: לוג בבסיס שלוש של עשרים ושבע הוא שלוש, כלומר אֶן בשלישית."),
    P("ו-$f$ גדולה מהרף רק בגורם של $\\log n$. לא שווה, ולא גדולה בחזקה. לכן לא ניתן לפתור במשפט האב.",
      do=show("x-r1"),
      say="ואֶף גדולה מהרף רק בגורם של לוג אֶן. לא שווה, ולא גדולה בחזקה. לכן לא ניתן לפתור במשפט האב."),
    P("סעיף ב: העץ. נסמן ב-$L$ את מספר הרמות, לוג בבסיס שלוש של $n$. בשורש: $n^3$ כפול $L$.",
      do=show("tx-L0", "tx-s0"), hold=0.3,
      say="סעיף בֵּית: העץ. נסמן באֶל את מספר הרמות, לוג בבסיס שלוש של אֶן. בשורש: אֶן בשלישית כפול אֶל."),
    P("ברמה הבאה עשרים ושבעה צמתים, כל אחד שליש $n$ בשלישית, כפול $L$ פחות אחת. ביחד $n^3$ כפול $L$ פחות אחת.",
      do=show("tx-L1", "tx-s1"),
      say="ברמה הבאה עשרים ושבעה צמתים, כל אחד שליש אֶן בשלישית, כפול אֶל פחות אחת. ביחד אֶן בשלישית כפול אֶל פחות אחת."),
    P("כלומר ברמה $i$: $n^3$ כפול $L$ פחות $i$. אותו דפוס כמו קודם, עם $n^3$ במקום $n$.",
      do=show("tx-L2", "tx-s2"),
      say="כלומר ברמה אַיי: אֶן בשלישית כפול אֶל פחות אַיי. אותו דפוס כמו קודם, עם אֶן בשלישית במקום אֶן."),
    P("סוכמים: $n^3$ כפול $L$ ועוד $L$ פחות אחת, ועד אחת. זה בין רבע $n^3L^2$ לבין $n^3L^2$.",
      do=show("xs-0", "xs-1"),
      say="סוכמים: אֶן בשלישית כפול אֶל, ועוד אֶל פחות אחת, ועד אחת. זה בין רבע אֶן בשלישית אֶל בריבוע, לבין אֶן בשלישית אֶל בריבוע."),
    P("לכן $T(n)=\\Theta(n^3\\log^2 n)$.", do=show("x-r2"),
      say="לכן טִי של אֶן שווה תטא של אֶן בשלישית לוג בריבוע של אֶן."),
    P("מלכודת ראשונה: לענות מקרה 3. מלכודת שנייה: לענות $n^3\\log n$, שזה רק השורש.", do=show("x-t"),
      say="מלכודת ראשונה: לענות מקרה שלוש. מלכודת שנייה: לענות אֶן בשלישית לוג אֶן, שזה רק השורש."),
    P("השורש לבדו הוא $n^3\\log n$, אבל יש $\\log n$ רמות כמעט באותו גודל. לכן הלוג מופיע בריבוע.",
      hold=0.5,
      say="השורש לבדו הוא אֶן בשלישית לוג אֶן, אבל יש לוג אֶן רמות כמעט באותו גודל. לכן הלוג מופיע בריבוע."),
], stage=f'<div class="stack" style="gap:20px">{TX}{SX}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "רף: $n^{\\log_3 27}=n^3$")
         + st.card("x-r1", "rule", "🔑 (א) לא: הפער הוא $\\log n$ בלבד")
         + st.card("x-r2", "rule", "🔑 (ב) $T(n)=\\Theta(n^3\\log^2 n)$")
         + st.card("x-t", "trap", "⚠️ $n^3\\log n$ הוא השורש בלבד"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לפני משפט האב בודקים צורה. חילוק בקבוע גדול מאחת, ו-$a$ קבוע.", do=show("r-1"),
      say="לסיכום: לפני משפט האב בודקים צורה. חילוק בקבוע גדול מאחת, ואֵיי קבוע."),
    P("ובודקים שאחד המקרים באמת מתקיים: פער של לוג בלבד, מעל או מתחת לרף, לא מספיק.", do=show("r-2")),
    P("אז פותרים בעץ: סכום של רמה $i$, ואחר כך סכום על כל הרמות, עם החסמים של רמה 2.", do=show("r-3"),
      say="אז פותרים בעץ: סכום של רמה אַיי, ואחר כך סכום על כל הרמות, עם החסמים של רמה שתיים."),
    P("ברמה הבאה: עצים לא מאוזנים, שבהם הקריאות בגדלים שונים. נתראה שם.", do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$n^{\\log_b a}\\cdot\\log n$ ?</div></div>',
   panel=st.card("r-1", "rule", "🔑 צורה: $b>1$ קבוע, $a$ קבוע")
         + st.card("r-2", "rule", "🔑 פער של $\\log n$ בלבד: אף מקרה")
         + st.card("r-3", "rule", "🔑 עץ: סכום רמה $i$, ואז סכום הרמות")
         + st.card("r-4", "trap", "⚠️ ״לא במשפט האב״ זה לא ״אין פתרון״"))

VIDEO = Video("R06", "recurrences", "מתי משפט האב לא חל", [title, idea, ex1, ex2, exam, recap], bank={})
