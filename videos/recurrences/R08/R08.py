# -*- coding: utf-8 -*-
"""R08 · מבחן מסכם — boss walkthrough (build: tools/video/vid.py R08).

Source: courses/recurrences/C08.js (boss: the six bank ids 24B-A-Q17, 24B-A-Q20, 24B-B-Q9, 24S-A-Q41, 25B-A-Q1c,
25B-B-Q1c are the quiz and are never shown). Walkthrough of three other exam MCQs:
  24B-A-Q19  T(3n/5)+T(2n/5)+n            -> q=1, Theta(n log n)        key a
  24B-A-Q22  lowest a for aT(n/2)+n > n    -> critical 2^1 = 2           key c
  24B-B-Q10  T(n/3)+n^2                    -> case 3 (a=1, c=1/9)        key c
(24B-B-Q10 is free because R04 used 25A-A-Q2b.)
Content notes: 24B-A-Q19 has the same shape as boss 24B-A-Q17 (q=1) and 24B-A-Q22 the same stem as boss 24B-A-Q20
(other numbers, other answer); the plan assigns them here on purpose. At a=2, 24B-A-Q22 is the merge-sort recurrence
(C04-Q3); the video says "case 2, a log factor" and moves on.
Every verdict is checked numerically (exact evaluation / level sums at huge n).
"""
import math
from fractions import Fraction as Fr
from functools import lru_cache
from mpmath import mp, mpf, log as mlog
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w

mp.dps = 50


def T_eval(cs, N):
    cs = [Fr(c) for c in cs]

    @lru_cache(None)
    def T(e):
        x = Fr(N)
        for c, k in zip(cs, e):
            x *= c ** k
        if x < 1:
            return 1.0
        return float(x) + sum(T(tuple(e[j] + (j == i) for j in range(len(e)))) for i in range(len(cs)))
    return T(tuple([0] * len(cs)))


def T_num(a, b, f, k):
    n = mpf(b) ** k
    return sum(mpf(a) ** i * f(n / mpf(b) ** i) for i in range(k)) + mpf(a) ** k


def stable(a, b, f, g, k1=40, k2=80):
    r1 = T_num(a, b, f, k1) / g(mpf(b) ** k1)
    r2 = T_num(a, b, f, k2) / g(mpf(b) ** k2)
    return abs(r2 / r1 - 1) < 0.05


def opts(qid):
    return [(o["id"], o["value"]) for o in BANK[qid]["options"]]


# Q1: 24B-A-Q19
Q1 = BANK["24B-A-Q19"]
assert Q1["correctId"] == "a" and "T(3n/5)+T(2n/5)+n" in Q1["question"].replace(" ", "")
assert Fr(3, 5) + Fr(2, 5) == 1
a, b = T_eval((Fr(3, 5), Fr(2, 5)), 10 ** 12), T_eval((Fr(3, 5), Fr(2, 5)), 10 ** 24)
assert abs((b / (1e24 * math.log(1e24))) / (a / (1e12 * math.log(1e12))) - 1) < 0.08   # Theta(n log n)
assert (b / 1e24) / (a / 1e12) > 1.6                                                    # not Theta(n)
# Q2: 24B-A-Q22
Q2 = BANK["24B-A-Q22"]
assert Q2["correctId"] == "c" and "aT(n/2)+n" in Q2["question"].replace(" ", "")
assert {k: v.strip("$") for k, v in opts("24B-A-Q22")} == {"a": "8", "b": "4", "c": "2", "d": "6.5"}
lin = lambda n: n
assert stable(2, 2, lin, lambda n: n * mlog(n)) and not stable(2, 2, lin, lambda n: n)   # a=2: above n
for aa in (4, 6.5, 8):
    e = mlog(aa) / mlog(2)
    assert e > 1 and stable(aa, 2, lin, lambda n, e=e: n ** e)                              # larger a: even more
assert 2 ** 1 == 2
# Q3: 24B-B-Q10
Q3 = BANK["24B-B-Q10"]
assert Q3["correctId"] == "c" and "T\\left(\\frac{n}{3}\\right)+n^2" in Q3["question"].replace(" ", "")
assert Fr(1, 9) < 1 and 1 * Fr(1, 3) ** 2 == Fr(1, 9)                                     # regularity: f(n/3) = n^2/9
assert stable(1, 3, lambda n: n ** 2, lambda n: n ** 2) and not stable(1, 3, lambda n: n ** 2, lambda n: n ** 2 * mlog(n))
assert math.log(1, 3) == 0

STAGE_W = 'style="width:1000px"'

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של נוסחאות הנסיגה. נפתור שלוש שאלות אמיתיות מהמבחנים, כל אחת בשיטה אחרת."),
    P("לפני כל שאלה נשאל קודם: איזו צורה יש לנוסחה, ואיזו שיטה מתאימה לה.", hold=0.4),
], stage='<div class="kicker">R08 · נוסחאות נסיגה</div><h1>מבחן מסכם</h1>'
         '<p>שלוש שאלות אמיתיות: עץ לא מאוזן, הערך הנמוך ביותר של $a$, ומשפט האב עם $a=1$.</p>', layout="title")

M = w.cases("mt", [
    ("$aT(n/b)+f(n)$", "$a$ קבוע, $b>1$", "משפט האב"),
    ("$T(c_1n)+T(c_2n)+n^p$", "גדלים שונים", "עץ, $q=c_1^p+c_2^p$"),
    ("$T(n-1)+f(n)$", "הקטנה בחיסור", "פיתוח"),
    ("$f$ רק בלוג מהרף", "אף מקרה", "עץ רקורסיה"),
], size=30, width=1000)
pick = Scene("pick", "בחירת שיטה", [
    P("צורה ראשונה: חילוק בקבוע, ומספר קבוע של קריאות. זה משפט האב.", do=show("mt-r0")),
    P("צורה שנייה: קריאות בגדלים שונים. משפט האב לא חל, ומחשבים את $q$ בעץ.", do=hide("mt-r0") + show("mt-r1"),
      say="צורה שנייה: קריאות בגדלים שונים. משפט האב לא חל, ומחשבים את קְיוּ בעץ."),
    P("הקטנה בחיסור נפתרת בפיתוח. ו-$f$ שרחוקה מהרף רק בלוג, נפתרת בעץ.", do=hide("mt-r1") + show("mt-r2", "mt-r3"),
      say="הקטנה בחיסור נפתרת בפיתוח. ואֶף שרחוקה מהרף רק בלוג, נפתרת בעץ.", hold=0.4),
], stage=f'<div class="stack">{M}</div>', layout="full")

S1 = f'<div class="qstem"><span class="qid">{Q1["id"]}</span>תנו חסם הדוק לנוסחה $T(n)=T(3n/5)+T(2n/5)+n$.</div>'
q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה: חסם הדוק ל-$T(n)=T(3n/5)+T(2n/5)+n$.",
      say="שאלה ראשונה: חסם הדוק לטִי של אֶן שווה טִי של שלוש חמישיות אֶן, ועוד טִי של שתי חמישיות אֶן, ועוד אֶן."),
    P("שתי קריאות בגדלים שונים: שלוש חמישיות ושתי חמישיות. לכן לא משפט האב, אלא $q$.", do=show("a-c1"),
      say="שתי קריאות בגדלים שונים: שלוש חמישיות ושתי חמישיות. לכן לא משפט האב, אלא קְיוּ."),
    P("החזקה של $f$ היא אחת, ולכן $q$ הוא שלוש חמישיות ועוד שתי חמישיות: בדיוק אחת.", do=show("a-c2"),
      say="החזקה של אֶף היא אחת, ולכן קְיוּ הוא שלוש חמישיות ועוד שתי חמישיות: בדיוק אחת."),
    P("כל הקלט מתחלק בין שתי הקריאות, ולכן כל רמה מלאה מסתכמת ב-$n$.",
      say="כל הקלט מתחלק בין שתי הקריאות, ולכן כל רמה מלאה מסתכמת באֶן."),
    P("והעומק בין לוג בבסיס חמישה חצאים ללוג בבסיס חמש שלישים: שניהם $\\Theta(\\log n)$.",
      say="והעומק בין לוג בבסיס חמישה חצאים ללוג בבסיס חמישה שלישים: שניהם תטא של לוג אֶן."),
    P("לכן $\\Theta(n\\log n)$.", do=show("q1-ok-a"), hold=0.3, say="לכן תטא של אֶן לוג אֶן."),
    P("$\\Theta(n)$ היא המלכודת: היא נכונה רק כש-$q$ קטן מאחת.", do=show("q1-x-c", "q1-n-c"),
      say="תטא של אֶן היא המלכודת: היא נכונה רק כשקְיוּ קטן מאחת."),
    P("ושתי האחרות רחוקות: אחת קטנה מהשורש עצמו, והשנייה גדולה מכל רמה כפול מספר הרמות.",
      do=show("q1-x-b", "q1-x-d"), hold=0.4),
], stage=f'<div class="stack" {STAGE_W}>{st.options("q1", opts("24B-A-Q19"), notes={"c": "רק כש-$q<1$"})}</div>',
   panel=S1
         + st.card("a-c1", "ex", "גדלים שונים: עץ ו-$q$")
         + st.card("a-c2", "rule", "🔑 $q=\\tfrac35+\\tfrac25=1$: $\\Theta(n\\log n)$"))

S2 = (f'<div class="qstem"><span class="qid">{Q2["id"]}</span>נתונה $T(n)=aT(n/2)+n$. מהו הערך הנמוך ביותר '
      'מבין הבאים של $a$, שעבורו הסיבוכיות גדולה מ-$n$?</div>')
q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה: $T(n)=aT(n/2)+n$. מהו הערך הנמוך ביותר של $a$ שנותן סיבוכיות גדולה מ-$n$?",
      say="שאלה שנייה: טִי של אֶן שווה אֵיי טִי של אֶן חלקי שתיים, ועוד אֶן. מהו הערך הנמוך ביותר של אֵיי שנותן סיבוכיות גדולה מאֶן?"),
    P("זו צורה של משפט האב, עם $b=2$ ו-$f(n)=n$, כלומר $k=1$.",
      say="זו צורה של משפט האב, עם בִּי שווה שתיים, ואֶף של אֶן שווה אֶן, כלומר קֵיי שווה אחת."),
    P("הערך הקריטי הוא $b$ בחזקת $k$: שתיים בחזקת אחת, כלומר שתיים.", do=show("b-c1"),
      say="הערך הקריטי הוא בִּי בחזקת קֵיי: שתיים בחזקת אחת, כלומר שתיים."),
    P("ב-$a=2$ הרף הוא בדיוק $n$, ו-$f$ שווה לו. מקרה 2: נוסף גורם של לוג, וזה כבר גדול מ-$n$.",
      do=show("q2-ok-c", "q2-n-c"), hold=0.3,
      say="באֵיי שווה שתיים הרף הוא בדיוק אֶן, ואֶף שווה לו. מקרה שתיים: נוסף גורם של לוג, וזה כבר גדול מאֶן."),
    P("ארבע, שש וחצי ושמונה גדולים משתיים. הלוג שלהם גדול מאחת, וזה מקרה 1, עם סיבוכיות עוד יותר גדולה.",
      do=show("q2-x-a", "q2-x-b", "q2-x-d")),
    P("אבל השאלה מבקשת את הנמוך ביותר. לכן התשובה היא שתיים.", do=show("b-r")),
    P("המלכודת: לחפש $a$ שבו החזקה עצמה גדלה, ולבחור ארבע. אבל גורם של לוג כבר מספיק.", do=show("b-t"),
      hold=0.4, say="המלכודת: לחפש אֵיי שבו החזקה עצמה גדלה, ולבחור ארבע. אבל גורם של לוג כבר מספיק."),
], stage=f'<div class="stack" {STAGE_W}>{st.options("q2", opts("24B-A-Q22"), notes={"c": "מקרה 2: נוסף לוג"})}</div>',
   panel=S2
         + st.card("b-c1", "ex", "ערך קריטי: $b^k=2^1=2$")
         + st.card("b-r", "rule", "🔑 התשובה: $a=2$")
         + st.card("b-t", "trap", "⚠️ גורם $\\log n$ כבר גדול מ-$n$"))

S3 = (f'<div class="qstem"><span class="qid">{Q3["id"]}</span>נתונה $T(n)=T(n/3)+n^2$. '
      'איזו מהטענות נכונה?</div>')
q3 = Scene("q3", "שאלה 3", [
    P("שאלה שלישית: $T(n)=T(n/3)+n^2$. איזה מקרה של משפט האב, אם בכלל?",
      say="שאלה שלישית: טִי של אֶן שווה טִי של אֶן חלקי שלוש, ועוד אֶן בריבוע. איזה מקרה של משפט האב, אם בכלל?"),
    P("קודם הצורה: קריאה אחת, חילוק בשלוש. $a=1$ מותר, ולכן המשפט חל.", do=show("c-c1"),
      say="קודם הצורה: קריאה אחת, חילוק בשלוש. אֵיי שווה אחת מותר, ולכן המשפט חל."),
    P("הרף: לוג בבסיס שלוש של אחת הוא אפס. הרף הוא $n$ בחזקת אפס, כלומר אחת.", do=show("c-c2"),
      say="הרף: לוג בבסיס שלוש של אחת הוא אפס. הרף הוא אֶן בחזקת אפס, כלומר אחת."),
    P("$f(n)=n^2$ גדולה מאחת בחזקה. מועמד למקרה 3.",
      say="אֶף של אֶן, אֶן בריבוע, גדולה מאחת בחזקה. מועמד למקרה שלוש."),
    P("סדירות: $f(n/3)$ הוא $n^2$ חלקי תשע, כלומר תשיעית של $f(n)$. עם $c$ שווה תשיעית, התנאי מתקיים.",
      do=show("c-c3"), hold=0.3,
      say="סדירות: אֶף של אֶן חלקי שלוש, הוא אֶן בריבוע חלקי תשע, כלומר תשיעית של אֶף של אֶן. עם סִי שווה תשיעית, התנאי מתקיים."),
    P("לכן מקרה 3, והפתרון $\\Theta(n^2)$.", do=show("q3-ok-c"),
      say="לכן מקרה שלוש, והפתרון תטא של אֶן בריבוע."),
    P("״לא ניתן לפתור״ היא המלכודת של מי שחושב ש-$a=1$ אסור. הוא מותר.", do=show("q3-x-d", "c-t"),
      say="לא ניתן לפתור היא המלכודת של מי שחושב שאֵיי שווה אחת אסור. הוא מותר."),
    P("ומקרים 1 ו-2 נופלים, כי $f$ לא קטנה מהרף ולא שווה לו.", do=show("q3-x-a", "q3-x-b"), hold=0.4,
      say="ומקרים אחד ושתיים נופלים, כי אֶף לא קטנה מהרף ולא שווה לו."),
], stage=f'<div class="stack" {STAGE_W}>{st.options("q3", opts("24B-B-Q10"))}</div>',
   panel=S3
         + st.card("c-c1", "ex", "$a=1$, $b=3$: הצורה מתאימה")
         + st.card("c-c2", "ex", "רף: $n^{\\log_3 1}=n^0=1$")
         + st.card("c-c3", "rule", "🔑 סדירות: $f(n/3)=\\tfrac19 f(n)$, מקרה 3")
         + st.card("c-t", "trap", "⚠️ $a=1$ מותר במשפט האב"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הקורס: קודם מזהים צורה, ורק אחר כך מחשבים."),
    P("קריאות בגדלים שונים: $q$. שווה אחת, יש לוג. קטן מאחת, השורש שולט.", do=show("r-1"),
      say="קריאות בגדלים שונים: קְיוּ. שווה אחת, יש לוג. קטן מאחת, השורש שולט."),
    P("משפט האב: הרף, ההשוואה, ובמקרה 3 גם סדירות. ובשאלות על $a$, הערך הקריטי $b^k$.", do=show("r-2"),
      say="משפט האב: הרף, ההשוואה, ובמקרה שלוש גם סדירות. ובשאלות על אֵיי, הערך הקריטי בִּי בחזקת קֵיי."),
    P("ועכשיו תורכם: שש שאלות מהמבחנים מחכות ברמה הזו. בהצלחה!", do=show("r-3"), hold=0.6),
], stage='<div class="stack"><div class="bigmath" style="direction:rtl">צורה ← שיטה ← חישוב</div></div>',
   panel=st.card("r-1", "rule", "🔑 גדלים שונים: $q$")
         + st.card("r-2", "rule", "🔑 משפט האב: רף, השוואה, סדירות")
         + st.card("r-3", "trap", "⚠️ מסיחים הם לרוב ״שלב ביניים״: בלי ה-$\\log$, או הרף במקום $f$"))

VIDEO = Video("R08", "recurrences", "מבחן מסכם", [title, pick, q1, q2, q3, recap],
              bank={"24B-A-Q19": "a", "24B-A-Q22": "c", "24B-B-Q10": "c"})
