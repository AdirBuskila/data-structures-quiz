# -*- coding: utf-8 -*-
"""R05 · משפט האב: פרטים ומלכודות — video script (build: tools/video/vid.py R05).

Source: courses/recurrences/C05.js (lesson + goal). Exam anchor: 24B-A-Q23 (lowest a for aT(n/4)+n with complexity
above n: the critical value 4^1 = 4, key "c"), a bank MCQ that no guided quiz uses. Its stem keeps a stale parenthesis
from another version ("T(n) > θ(n^2)", noted in the bank explanation); the video shows the main sentence only.
Worked examples are new recurrences: 4T(n/sqrt2)+n^3 (root base: log_{sqrt2} 4 = 4, case 1, Theta(n^4)) and
16T(n/4)+5n^2+n log n+100 (constants and small terms dropped: case 2, Theta(n^2 log n)).
Avoided on purpose: every C05 quiz case (T(n/4)+1024, 2T(n/4)+sqrt n, 2T(n/sqrt2)+n+sqrt n, 3T(n/9)+n twice,
aT(n/3)+n^2), 24B-A-Q24 / 24B-B-Q11 / 24S-A-Q10 / 25S-B-Q5c (= quiz items), the planned 4T(n/16)+sqrt n (same answer
shape as C05-Q2) and 2T(n/2)+n+log n (answers C04-Q3 by dropping log n). No a=1 example (C05-Q1).
Every verdict: exact logs in sympy, and the ratio T(n)/answer at n=b^40 vs b^80 in mpmath.
"""
import sympy as sp
from mpmath import mp, mpf, sqrt as msqrt, log as mlog
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w

mp.dps = 60


def T_num(a, b, f, k):
    n = mpf(b) ** k
    return sum(mpf(a) ** i * f(n / mpf(b) ** i) for i in range(k)) + mpf(a) ** k


def stable(a, b, f, g, k1=40, k2=80):
    r1 = T_num(a, b, f, k1) / g(mpf(b) ** k1)
    r2 = T_num(a, b, f, k2) / g(mpf(b) ** k2)
    return abs(r2 / r1 - 1) < 0.05


# ex1: 4T(n/sqrt2)+n^3
assert sp.simplify(sp.log(4, sp.sqrt(2))) == 4 and sp.sqrt(2) ** 4 == 4
assert sp.log(4, 2) == 2                                          # the wrong base 2 would give threshold n^2
R2 = msqrt(2)
assert stable(4, R2, lambda n: n ** 3, lambda n: n ** 4, 80, 160)
assert not stable(4, R2, lambda n: n ** 3, lambda n: n ** 3, 80, 160)
# ex2: 16T(n/4)+5n^2+n log n+100
assert sp.log(16, 4) == 2
f2 = lambda n: 5 * n ** 2 + n * mlog(n, 2) + 100
assert stable(16, 4, f2, lambda n: n ** 2 * mlog(n))
assert not stable(16, 4, f2, lambda n: n ** 2)

# exam 24B-A-Q23: lowest a for aT(n/4)+n above n
Q = BANK["24B-A-Q23"]
assert Q["correctId"] == "c" and "aT(n/4)+n" in Q["question"].replace(" ", "")
VAL = {o["id"]: o["value"].strip("$") for o in Q["options"]}
assert VAL == {"a": "2", "b": "3.5", "c": "4", "d": "6"}
lin = lambda n: n
assert stable(2, 4, lin, lambda n: n) and stable(3.5, 4, lin, lambda n: n)          # a < 4: Theta(n), not above n
assert stable(4, 4, lin, lambda n: n * mlog(n)) and not stable(4, 4, lin, lambda n: n)  # a = 4: n log n
e6 = mlog(6) / mlog(4)
assert stable(6, 4, lin, lambda n: n ** e6) and abs(float(e6) - 1.29) < 0.01           # a = 6: n^{log_4 6}
assert float(sp.log(sp.Rational(7, 2), 4)) < 1 and sp.Rational(2, 4) < 1 and sp.Rational(7, 8) < 1  # regularity a/4 < 1
OPTS = [(k, f"${VAL[k]}$") for k in "abcd"]


def cmp(pfx, thr, op, f, size=44):
    return w.eq(pfx, [("l", thr, "p-a"), ("op", op, ""), ("r", f, "p-f")], size=size)


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נפעיל את משפט האב על נוסחאות שלא נראות כמו בתרגיל."),
    P("בסיס חלוקה עם שורש, קבועים ואיברים קטנים, ושאלות על הערך הנמוך ביותר של $a$.",
      say="בסיס חלוקה עם שורש, קבועים ואיברים קטנים, ושאלות על הערך הנמוך ביותר של אֵיי."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R05 · נוסחאות נסיגה</div><h1>משפט האב: פרטים ומלכודות</h1>'
         '<p>לנקות את הנוסחה לפני שמפעילים את המשפט: שורשים בבסיס, קבועים, איברים קטנים, והערך הקריטי של $a$.</p>',
   layout="title")

ex1 = Scene("ex1", "שורש בבסיס", [
    P("נתחיל ב-$T(n)=4T(n/\\sqrt2)+n^3$. כל קריאה מחלקת את הקלט בשורש שתיים.", do=show("a-eq"),
      say="נתחיל בטִי של אֶן שווה ארבע טִי של אֶן חלקי שורש שתיים, ועוד אֶן בשלישית. כל קריאה מחלקת את הקלט בשורש שתיים."),
    P("כאן $a=4$, ו-$b$ הוא שורש שתיים, לא שתיים. צריך לוג בבסיס שורש שתיים של ארבע.",
      say="כאן אֵיי שווה ארבע, ובִּי הוא שורש שתיים, לא שתיים. צריך לוג בבסיס שורש שתיים של ארבע."),
    P("במקום נוסחה, שואלים: באיזו חזקה צריך להעלות את שורש שתיים כדי לקבל ארבע?", do=show("a-c1")),
    P("שורש שתיים בריבוע הוא שתיים, ובחזקת ארבע הוא ארבע. לכן הלוג הוא ארבע, והרף $n^4$.",
      do=show("ca-l", "a-pw"),
      say="שורש שתיים בריבוע הוא שתיים, ובחזקת ארבע הוא ארבע. לכן הלוג הוא ארבע, והרף אֶן בחזקת ארבע."),
    P("ו-$f(n)=n^3$ קטנה מהרף בפער של $n$. זה מקרה 1, והפתרון הוא הרף: $\\Theta(n^4)$.",
      do=show("ca-op", "ca-r", "a-res", "a-r"), hold=0.3,
      say="ואֶף של אֶן, אֶן בשלישית, קטנה מהרף בפער של אֶן. זה מקרה אחד, והפתרון הוא הרף: תטא של אֶן בחזקת ארבע."),
    P("המלכודת: לקרוא את הבסיס כשתיים. אז הרף יוצא $n^2$, ונראה כאילו $f$ גדולה ממנו.", do=show("a-t"),
      say="המלכודת: לקרוא את הבסיס כשתיים. אז הרף יוצא אֶן בריבוע, ונראה כאילו אֶף גדולה ממנו."),
    P("וזה מוביל למקרה 3 ולתשובה $n^3$, שגויה. חלוקה בשורש שתיים מקטינה לאט, ולכן יש יותר רמות ויותר עלים.",
      hold=0.4,
      say="וזה מוביל למקרה שלוש ולתשובה אֶן בשלישית, שגויה. חלוקה בשורש שתיים מקטינה לאט, ולכן יש יותר רמות ויותר עלים."),
], stage='<div class="stack">'
         '<div id="a-eq" class="bigmath h">$T(n)=4T(n/\\sqrt2)+n^3$</div>'
         '<div id="a-pw" class="bigmath h" style="font-size:42px">$(\\sqrt2)^2=2,\\quad(\\sqrt2)^4=4$</div>'
         + cmp("ca", "n^{\\log_{\\sqrt2}4}=n^4", ">", "n^3", size=42)
         + '<div id="a-res" class="bigmath h">$\\Theta(n^4)$</div></div>',
   panel=st.card("a-c1", "ex", "$\\log_b a$ = החזקה של $b$ שנותנת $a$")
         + st.card("a-r", "rule", "🔑 $\\log_{\\sqrt2}4=4$: מקרה 1, $\\Theta(n^4)$")
         + st.card("a-t", "trap", "⚠️ $b=\\sqrt2$, לא $2$: עם $2$ יוצא רף $n^2$ ותשובה שגויה"))

ex2 = Scene("ex2", "קבועים ואיברים קטנים", [
    P("עכשיו $f$ מבולגנת: $T(n)=16T(n/4)+5n^2+n\\log n+100$.", do=show("b-eq"),
      say="עכשיו אֶף מבולגנת: טִי של אֶן שווה שש עשרה טִי של אֶן חלקי ארבע, ועוד חמש אֶן בריבוע, ועוד אֶן לוג אֶן, ועוד מאה."),
    P("לפני המשפט, מנקים את $f$. הקבוע חמש לא משנה סדר גודל: $5n^2$ הוא $\\Theta(n^2)$.", do=show("b-c1"),
      say="לפני המשפט, מנקים את אֶף. הקבוע חמש לא משנה סדר גודל: חמש אֶן בריבוע הוא תטא של אֶן בריבוע."),
    P("ו-$n\\log n$ ומאה קטנים מ-$n^2$. לכן כל $f$ היא $\\Theta(n^2)$: האיבר הדומיננטי קובע.", do=show("b-f"),
      say="ואֶן לוג אֶן ומאה קטנים מאֶן בריבוע. לכן כל אֶף היא תטא של אֶן בריבוע: האיבר הדומיננטי קובע."),
    P("עכשיו הרף: לוג בבסיס ארבע של שש עשרה הוא שתיים, כי ארבע בריבוע זה שש עשרה.", do=show("cb-l"),
      hold=0.3),
    P("הרף $n^2$, ו-$f$ היא $\\Theta(n^2)$. הן שוות: מקרה 2.", do=show("cb-op", "cb-r"),
      say="הרף אֶן בריבוע, ואֶף היא תטא של אֶן בריבוע. הן שוות: מקרה שתיים."),
    P("ולכן $T(n)=\\Theta(n^2\\log n)$.", do=show("b-res", "b-r"),
      say="ולכן טִי של אֶן שווה תטא של אֶן בריבוע לוג אֶן."),
    P("המלכודת: לראות $n\\log n$ בתוך $f$ ולחשוב שהלוג משנה את המקרה. איבר קטן לא משנה כלום.", do=show("b-t"),
      hold=0.4,
      say="המלכודת: לראות אֶן לוג אֶן בתוך אֶף ולחשוב שהלוג משנה את המקרה. איבר קטן לא משנה כלום."),
], stage='<div class="stack">'
         '<div id="b-eq" class="bigmath h" style="font-size:46px">$T(n)=16T(n/4)+5n^2+n\\log n+100$</div>'
         '<div id="b-f" class="bigmath h" style="font-size:44px">$f(n)=\\Theta(n^2)$</div>'
         + cmp("cb", "n^{\\log_4 16}=n^2", "=", "\\Theta(n^2)", size=42)
         + '<div id="b-res" class="bigmath h">$\\Theta(n^2\\log n)$</div></div>',
   panel=st.card("b-c1", "ex", "קבועים נעלמים; האיבר הגדול ב-$f$ קובע")
         + st.card("b-r", "rule", "🔑 מקרה 2: $\\Theta(n^2\\log n)$")
         + st.card("b-t", "trap", "⚠️ $n\\log n$ קטן מ-$n^2$: לא משנה את המקרה"))

crit = Scene("crit", "הערך הקריטי של a", [
    P("ועכשיו סוג שאלה שחוזר במבחנים: נותנים נוסחה עם $a$ לא ידוע, ושואלים מתי הסיבוכיות גדלה.",
      say="ועכשיו סוג שאלה שחוזר במבחנים: נותנים נוסחה עם אֵיי לא ידוע, ושואלים מתי הסיבוכיות גדלה."),
    P("בנוסחה $aT(n/b)+n^k$, הרף שווה ל-$f$ בדיוק כש-$\\log_b a=k$, כלומר כש-$a=b^k$.", do=show("k-1"),
      say="בנוסחה אֵיי טִי של אֶן חלקי בִּי ועוד אֶן בחזקת קֵיי, הרף שווה לאֶף בדיוק כשלוג בבסיס בִּי של אֵיי שווה קֵיי, כלומר כשאֵיי שווה בִּי בחזקת קֵיי."),
    P("מתחת לערך הזה, מקרה 3: התשובה היא $n^k$ בדיוק, לא יותר.", do=show("k-2", "ks", "ks-r0"),
      say="מתחת לערך הזה, מקרה שלוש: התשובה היא אֶן בחזקת קֵיי בדיוק, לא יותר."),
    P("בערך עצמו, מקרה 2: נוסף גורם של לוג. ומעליו, מקרה 1: החזקה עצמה גדלה.",
      do=hide("ks-r0") + show("ks-r1", "ks-r2"), hold=0.3),
    P("לכן הסיבוכיות גדולה מ-$n^k$ מהערך הקריטי ומעלה, כולל הערך עצמו.", do=show("k-r"),
      say="לכן הסיבוכיות גדולה מאֶן בחזקת קֵיי מהערך הקריטי ומעלה, כולל הערך עצמו."),
    P("המלכודת: לחשוב ש״גדול מ-$n^k$״ דורש חזקה גדולה יותר. גם גורם של לוג הוא כבר גדול יותר.",
      do=hide("ks-r1", "ks-r2") + show("k-t"), hold=0.4,
      say="המלכודת: לחשוב שגדול מאֶן בחזקת קֵיי דורש חזקה גדולה יותר. גם גורם של לוג הוא כבר גדול יותר."),
], stage='<div class="stack">'
         '<div id="k-1" class="bigmath h">$T(n)=a\\,T(n/b)+n^k$</div>'
         '<div id="k-2" class="bigmath h" style="font-size:44px">$a=b^k\\iff n^{\\log_b a}=n^k$</div>'
         + '<div id="ks" class="h">' + w.cases("ks", [
             ("$a<b^k$", "מקרה 3", "$\\Theta(n^k)$"),
             ("$a=b^k$", "מקרה 2", "$\\Theta(n^k\\log n)$"),
             ("$a>b^k$", "מקרה 1", "$\\Theta(n^{\\log_b a})$")], size=34, width=700).replace(
             'class="rc-cases" id="ks"', 'class="rc-cases" id="ks-t"') + '</div></div>',
   panel=st.card("k-r", "rule", "🔑 ערך קריטי: $a=b^k$")
         + st.card("k-t", "trap", "⚠️ $n^k\\log n$ כבר גדול מ-$n^k$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונה $T(n)=aT(n/4)+n$. מהו הערך הנמוך ביותר '
        'מבין הבאים של $a$, שעבורו הסיבוכיות גדולה מ-$n$?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: נתונה $T(n)=aT(n/4)+n$. מהו הערך הנמוך ביותר של $a$ שנותן סיבוכיות גדולה מ-$n$?",
      say="שאלה ממבחן: נתונה טִי של אֶן שווה אֵיי טִי של אֶן חלקי ארבע, ועוד אֶן. מהו הערך הנמוך ביותר של אֵיי שנותן סיבוכיות גדולה מאֶן?"),
    P("כאן $b=4$, ו-$f(n)=n$, כלומר $k=1$. הערך הקריטי הוא ארבע בחזקת אחת: ארבע.", do=show("x-c1"),
      say="כאן בִּי שווה ארבע, ואֶף של אֶן שווה אֶן, כלומר קֵיי שווה אחת. הערך הקריטי הוא ארבע בחזקת אחת: ארבע."),
    P("עבור שתיים: הלוג בבסיס ארבע הוא חצי. הרף שורש $n$, קטן מ-$n$: מקרה 3, והתשובה $\\Theta(n)$.",
      do=show("q-x-a", "q-n-a"),
      say="עבור שתיים: הלוג בבסיס ארבע הוא חצי. הרף שורש אֶן, קטן מאֶן: מקרה שלוש, והתשובה תטא של אֶן."),
    P("וגם הסדירות מתקיימת: $a$ חלקי ארבע קטן מאחת. אז זה לא גדול מ-$n$.",
      say="וגם הסדירות מתקיימת: אֵיי חלקי ארבע קטן מאחת. אז זה לא גדול מאֶן."),
    P("עבור שלוש וחצי: עדיין מתחת לארבע. הלוג קטן מאחת, ושוב $\\Theta(n)$.", do=show("q-x-b", "q-n-b"),
      say="עבור שלוש וחצי: עדיין מתחת לארבע. הלוג קטן מאחת, ושוב תטא של אֶן."),
    P("עבור ארבע: הרף בדיוק $n$. מקרה 2, והתשובה $\\Theta(n\\log n)$. זה כבר גדול מ-$n$.",
      do=show("q-ok-c", "q-n-c"), hold=0.3,
      say="עבור ארבע: הרף בדיוק אֶן. מקרה שתיים, והתשובה תטא של אֶן לוג אֶן. זה כבר גדול מאֶן."),
    P("ושש? גם היא נותנת סיבוכיות גדולה מ-$n$, בערך $n$ בחזקת אחת נקודה עשרים ותשע. אבל היא לא הנמוכה.",
      do=show("q-x-d", "q-n-d"),
      say="ושש? גם היא נותנת סיבוכיות גדולה מאֶן, בערך אֶן בחזקת אחת נקודה עשרים ותשע. אבל היא לא הנמוכה."),
    P("לכן התשובה היא ארבע: הערך הקטן ברשימה שהוא לפחות הערך הקריטי.", do=show("x-r")),
    P("המלכודת: לבחור שש, כי מחפשים חזקה גדולה מאחת. אבל כבר בארבע יש גורם של לוג.", do=show("x-t"),
      hold=0.5),
], stage=f'<div class="stack" style="width:900px">{st.options("q", OPTS, notes={"a": "$\\Theta(n)$", "b": "$\\Theta(n)$", "c": "$\\Theta(n\\log n)$", "d": "$\\approx n^{1.29}$, לא הנמוך"})}</div>',
   panel=STEM
         + st.card("x-c1", "ex", "ערך קריטי: $4^1=4$")
         + st.card("x-r", "rule", "🔑 התשובה: $a=4$")
         + st.card("x-t", "trap", "⚠️ $n\\log n$ כבר גדול מ-$n$: לא צריך חזקה גדולה יותר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לוג בבסיס $b$ של $a$ הוא החזקה של $b$ שנותנת $a$. עם שורש בבסיס, החזקה גדלה.", do=show("r-1"),
      say="לסיכום: לוג בבסיס בִּי של אֵיי הוא החזקה של בִּי שנותנת אֵיי. עם שורש בבסיס, החזקה גדלה."),
    P("ב-$f$ מוחקים קבועים ואיברים קטנים. רק האיבר הדומיננטי משתתף בהשוואה.", do=show("r-2"),
      say="באֶף מוחקים קבועים ואיברים קטנים. רק האיבר הדומיננטי משתתף בהשוואה."),
    P("ובשאלות על $a$: הערך הקריטי הוא $b^k$, ושם כבר מופיע לוג.", do=show("r-3"),
      say="ובשאלות על אֵיי: הערך הקריטי הוא בִּי בחזקת קֵיי, ושם כבר מופיע לוג."),
    P("ברמה הבאה נראה מתי משפט האב לא עובד בכלל, ומה עושים אז. נתראה שם.", do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$a=b^k$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\log_{\\sqrt2}4=4$: שואלים איזו חזקה של $b$ נותנת $a$")
         + st.card("r-2", "rule", "🔑 $f$: רק האיבר הדומיננטי, בלי קבועים")
         + st.card("r-3", "rule", "🔑 ערך קריטי $a=b^k$: מקרה 2")
         + st.card("r-4", "trap", "⚠️ ״גדול מ-$n^k$״ כולל $n^k\\log n$"))

VIDEO = Video("R05", "recurrences", "משפט האב: פרטים ומלכודות", [title, ex1, ex2, crit, exam, recap],
              bank={"24B-A-Q23": "c"})
