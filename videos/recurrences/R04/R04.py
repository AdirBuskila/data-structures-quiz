# -*- coding: utf-8 -*-
"""R04 · משפט האב: שלושת המקרים — video script (build: tools/video/vid.py R04).

Source: courses/recurrences/C04.js (lesson + goal). Exam anchor: 25A-A-Q2b (3T(n/2)+n^2 by the master theorem: case 3
with the regularity check, Theta(n^2)), an open question that no guided quiz uses. 24B-B-Q10 (T(n/3)+n^2) is left
for R08.
Worked examples are new recurrences, one per case: 16T(n/2)+n^3 (case 1, Theta(n^4)), 27T(n/3)+n^3 (case 2,
Theta(n^3 log n)), 5T(n/4)+n^2 (case 3 with regularity c=5/16, Theta(n^2)).
Avoided on purpose: every C04 quiz case (8T(n/2)+n, 9T(n/3)+n, 2T(n/2)+n, T(n/2)+n, 4T(n/2)+n^3, 7T(n/2)+n^2), the
planned 5T(n/2)+n^2 (numeric twin of boss 24B-B-Q9, 6T(n/2)+n^2) and 2T(n/4)+n (log_4 2 = 1/2 is the threshold of
C05-Q2, 2T(n/4)+sqrt n).
Each verdict is checked twice: exact log_b a / regularity in sympy, and the ratio T(n)/answer at n=b^40 vs b^80.
"""
import sympy as sp
from mpmath import mp, mpf, log as mlog
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w

mp.dps = 60


def T_num(a, b, f, k):
    """T(b^k) for T(n)=aT(n/b)+f(n), T(1)=1, summed level by level"""
    n = mpf(b) ** k
    return sum(mpf(a) ** i * f(n / mpf(b) ** i) for i in range(k)) + mpf(a) ** k


def stable(a, b, f, g, k1=40, k2=80):
    r1 = T_num(a, b, f, k1) / g(mpf(b) ** k1)
    r2 = T_num(a, b, f, k2) / g(mpf(b) ** k2)
    return abs(r2 / r1 - 1) < 0.05


def master(a, b, k):
    """f(n) = n^k: (case, answer exponent, log factor)"""
    e = sp.log(a, b)
    e = sp.nsimplify(e)
    if sp.simplify(e - k) == 0:
        return 2
    return 1 if e > k else 3


# case 1: 16T(n/2)+n^3
assert sp.log(16, 2) == 4 and master(16, 2, 3) == 1
assert stable(16, 2, lambda n: n ** 3, lambda n: n ** 4)
assert not stable(16, 2, lambda n: n ** 3, lambda n: n ** 3 * mlog(n))
# case 2: 27T(n/3)+n^3
assert sp.log(27, 3) == 3 and master(27, 3, 3) == 2
assert stable(27, 3, lambda n: n ** 3, lambda n: n ** 3 * mlog(n))
assert not stable(27, 3, lambda n: n ** 3, lambda n: n ** 3)
# case 3: 5T(n/4)+n^2, regularity 5 (n/4)^2 = 5/16 n^2
L45 = sp.log(5, 4)
assert 1 < L45 < 2 and abs(float(L45) - 1.16) < 0.01 and master(5, 4, 2) == 3
n_ = sp.symbols("n", positive=True)
assert sp.simplify(5 * (n_ / 4) ** 2 / n_ ** 2) == sp.Rational(5, 16)
assert stable(5, 4, lambda n: n ** 2, lambda n: n ** 2)
assert not stable(5, 4, lambda n: n ** 2, lambda n: n ** 2 * mlog(n))

# exam 25A-A-Q2b: 3T(n/2)+n^2
Q = BANK["25A-A-Q2b"]
assert "3T(n/2)+n^2" in Q["question"].replace(" ", "") and Q.get("correctId") is None
assert "\\Theta(n^2)" in Q["solution"].replace(" ", "")
L23 = sp.log(3, 2)
assert 1 < L23 < 2 and abs(float(L23) - 1.585) < 0.001 and master(3, 2, 2) == 3
assert sp.simplify(3 * (n_ / 2) ** 2 / n_ ** 2) == sp.Rational(3, 4)
assert stable(3, 2, lambda n: n ** 2, lambda n: n ** 2)
assert not stable(3, 2, lambda n: n ** 2, lambda n: n ** L23.evalf(60))
assert 2 ** 1 < 3 < 2 ** 2 and 4 ** 1 < 5 < 4 ** 2


# ---------------------------------------------------------------- stage parts
def cmp(pfx, thr, op, f, size=44):
    return w.eq(pfx, [("l", thr, "p-a"), ("op", op, ""), ("r", f, "p-f")], size=size)


CASES = w.cases("cs", [
    ("מקרה 1", "$f$ קטנה מהרף בחזקה: $f=O(n^{\\log_b a-\\varepsilon})$", "$\\Theta(n^{\\log_b a})$"),
    ("מקרה 2", "$f$ שווה לרף: $f=\\Theta(n^{\\log_b a})$", "$\\Theta(n^{\\log_b a}\\log n)$"),
    ("מקרה 3", "$f$ גדולה בחזקה: $f=\\Omega(n^{\\log_b a+\\varepsilon})$, וסדירה", "$\\Theta(f(n))$"),
], size=28, width=1040)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את משפט האב: דרך לפתור נוסחת נסיגה בשלושה צעדים, בלי לצייר עץ."),
    P("נעבור על שלושת המקרים שלו, עם דוגמה לכל מקרה."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">R04 · נוסחאות נסיגה</div><h1>משפט האב: שלושת המקרים</h1>'
         '<p>לחשב את הרף $n^{\\log_b a}$, להשוות אליו את $f(n)$, ולבחור מקרה.</p>', layout="title")

for k in range(1, 30):                       # exam: T(2^k) = 4n^2 - 3*3^k, so T(n)/n^2 -> 4
    n = 2 ** k
    t = sum(3 ** i * (n // 2 ** i) ** 2 for i in range(k)) + 3 ** k
    assert t == 4 * n * n - 3 * 3 ** k

RCASES = CASES.replace('id="cs', 'id="rc')

idea = Scene("idea", "שלושה מקרים", [
    P("משפט האב פותר נוסחאות מהצורה $T(n)=aT(n/b)+f(n)$.", do=show("i-eq"),
      say="משפט האב פותר נוסחאות מהצורה טִי של אֶן שווה אֵיי טִי של אֶן חלקי בִּי, ועוד אֶף של אֶן."),
    P("הרעיון הוא מה שראינו בעץ: משווים את העבודה בשורש, $f(n)$, לעבודה בעלים.",
      say="הרעיון הוא מה שראינו בעץ: משווים את העבודה בשורש, אֶף של אֶן, לעבודה בעלים."),
    P("בעלים יש $n$ בחזקת לוג בבסיס $b$ של $a$ צמתים. לזה נקרא **הרף**.", do=show("i-c1"),
      say="בעלים יש אֶן בחזקת לוג בבסיס בִּי של אֵיי צמתים. לזה נקרא הרף."),
    P("מקרה 1: $f$ קטנה מהרף בחזקה של $n$. העלים שולטים, והפתרון הוא הרף.", do=show("cs", "cs-r0"),
      say="מקרה אחד: אֶף קטנה מהרף בחזקה של אֶן. העלים שולטים, והפתרון הוא הרף."),
    P("מקרה 2: $f$ שווה לרף. כל הרמות שוות, ולכן מוסיפים גורם של $\\log n$.", do=hide("cs-r0") + show("cs-r1"),
      say="מקרה שתיים: אֶף שווה לרף. כל הרמות שוות, ולכן מוסיפים גורם של לוג אֶן."),
    P("מקרה 3: $f$ גדולה מהרף בחזקה. השורש שולט, והפתרון הוא $f$ עצמה.", do=hide("cs-r1") + show("cs-r2"),
      say="מקרה שלוש: אֶף גדולה מהרף בחזקה. השורש שולט, והפתרון הוא אֶף עצמה."),
    P("ובמקרה 3 יש עוד תנאי, סדירות: $a$ כפול $f(n/b)$ לכל היותר $c$ כפול $f(n)$, עם $c<1$.",
      do=show("i-c2"), hold=0.3,
      say="ובמקרה שלוש יש עוד תנאי, סדירות: אֵיי כפול אֶף של אֶן חלקי בִּי, לכל היותר סִי כפול אֶף של אֶן, עם סִי קטן מאחת."),
    P("ו״בחזקה״ פירושו פער של $n$ בחזקת אפסילון, לאיזשהו אפסילון חיובי. גורם של לוג לא מספיק.",
      do=hide("cs-r2") + show("i-t"), hold=0.4,
      say="ובחזקה פירושו פער של אֶן בחזקת אפסילון, לאיזשהו אפסילון חיובי. גורם של לוג לא מספיק."),
], stage=f'<div class="stack"><div id="i-eq" class="bigmath h">$T(n)=aT(n/b)+f(n)$</div>'
         f'<div id="i-c1" class="bigmath h" style="font-size:44px">$f(n)\\quad\\longleftrightarrow\\quad n^{{\\log_b a}}$</div>'
         f'<div id="cs" class="h">{CASES}</div></div>'.replace('<table class="rc-cases" id="cs"', '<table class="rc-cases" id="cs-t"'),
   panel=st.card("i-c2", "ex", "סדירות במקרה 3: $a\\,f(n/b)\\le c\\,f(n)$ עם $c<1$")
         + st.card("i-t", "trap", "⚠️ ״בחזקה״: פער של $n^{\\varepsilon}$, לא רק $\\log n$"))

ex1 = Scene("ex1", "מקרה 1 ומקרה 2", [
    P("נתחיל ב-$T(n)=16T(n/2)+n^3$. כאן $a=16$ ו-$b=2$.", do=show("a-eq"),
      say="נתחיל בטִי של אֶן שווה שש עשרה טִי של אֶן חלקי שתיים, ועוד אֶן בשלישית. כאן אֵיי שווה שש עשרה, ובִּי שווה שתיים."),
    P("צעד ראשון, הרף: לוג בבסיס שתיים של שש עשרה הוא ארבע, כי שתיים בחזקת ארבע זה שש עשרה.", do=show("ca-l")),
    P("צעד שני: משווים לרף את $f(n)=n^3$. היא קטנה ממנו, בפער של $n$ בחזקת אחת.", do=show("ca-op", "ca-r"),
      say="צעד שני: משווים לרף את אֶף של אֶן, שהיא אֶן בשלישית. היא קטנה ממנו, בפער של אֶן בחזקת אחת."),
    P("זה פער בחזקה, עם אפסילון שווה אחת. צעד שלישי: מקרה 1, והפתרון הוא הרף.", do=show("a-c"),
      say="זה פער בחזקה, עם אפסילון שווה אחת. צעד שלישי: מקרה אחד, והפתרון הוא הרף."),
    P("כלומר $T(n)=\\Theta(n^4)$.", do=show("a-res"), hold=0.3,
      say="כלומר טִי של אֶן שווה תטא של אֶן בחזקת ארבע."),
    P("עכשיו $T(n)=27T(n/3)+n^3$. לוג בבסיס שלוש של עשרים ושבע הוא שלוש, והרף הוא $n^3$.",
      do=show("b-eq", "cb-l"),
      say="עכשיו טִי של אֶן שווה עשרים ושבע טִי של אֶן חלקי שלוש, ועוד אֶן בשלישית. לוג בבסיס שלוש של עשרים ושבע הוא שלוש, והרף הוא אֶן בשלישית."),
    P("ו-$f(n)$ היא בדיוק $n^3$. היא שווה לרף, וזה מקרה 2.", do=show("cb-op", "cb-r", "b-c"),
      say="ואֶף של אֶן היא בדיוק אֶן בשלישית. היא שווה לרף, וזה מקרה שתיים."),
    P("במקרה 2 כופלים את הרף בלוג: $T(n)=\\Theta(n^3\\log n)$.", do=show("b-res"),
      say="במקרה שתיים כופלים את הרף בלוג: טִי של אֶן שווה תטא של אֶן בשלישית לוג אֶן."),
    P("המלכודת: לשכוח את הלוג. כשהרף שווה ל-$f$, כל הרמות שוות, וכופלים במספר הרמות.", do=show("b-t"),
      hold=0.4, say="המלכודת: לשכוח את הלוג. כשהרף שווה לאֶף, כל הרמות שוות, וכופלים במספר הרמות."),
], stage='<div class="stack" style="gap:16px">'
         '<div id="a-eq" class="bigmath h" style="font-size:44px">$T(n)=16T(n/2)+n^3$</div>'
         + cmp("ca", "n^{\\log_2 16}=n^4", ">", "n^3", size=40)
         + '<div id="a-res" class="bigmath h" style="font-size:42px">$\\Theta(n^4)$</div>'
         '<div id="b-eq" class="bigmath h" style="font-size:44px">$T(n)=27T(n/3)+n^3$</div>'
         + cmp("cb", "n^{\\log_3 27}=n^3", "=", "n^3", size=40)
         + '<div id="b-res" class="bigmath h" style="font-size:42px">$\\Theta(n^3\\log n)$</div></div>',
   panel=st.card("a-c", "rule", "🔑 $n^3$ קטנה מ-$n^4$ בפער $n^1$: מקרה 1")
         + st.card("b-c", "rule", "🔑 $f$ שווה לרף: מקרה 2, מוסיפים $\\log n$")
         + st.card("b-t", "trap", "⚠️ במקרה 2 התשובה היא <b>לא</b> הרף לבדו"))

ex2 = Scene("ex2", "מקרה 3", [
    P("ומקרה 3: $T(n)=5T(n/4)+n^2$.", do=show("c-eq"),
      say="ומקרה שלוש: טִי של אֶן שווה חמש טִי של אֶן חלקי ארבע, ועוד אֶן בריבוע."),
    P("לוג בבסיס ארבע של חמש הוא לא מספר שלם. אבל ארבע קטן מחמש, וחמש קטן משש עשרה.", do=show("c-c1")),
    P("לכן הלוג בין אחת לשתיים, בערך אחת נקודה שש עשרה. הרף קטן מ-$n^2$.", do=show("cc-l", "cc-op", "cc-r"),
      say="לכן הלוג בין אחת לשתיים, בערך אחת נקודה שש עשרה. הרף קטן מאֶן בריבוע."),
    P("ו-$f(n)=n^2$ גדולה ממנו בחזקה: אפסילון שווה חצי, למשל, עובד.",
      say="ואֶף של אֶן, אֶן בריבוע, גדולה ממנו בחזקה: אפסילון שווה חצי, למשל, עובד."),
    P("לפני שכותבים תשובה, בודקים סדירות: חמש כפול $f(n/4)$ הוא חמש חלקי שש עשרה של $n^2$.", do=show("c-reg"),
      say="לפני שכותבים תשובה, בודקים סדירות: חמש כפול אֶף של אֶן חלקי ארבע, הוא חמש חלקי שש עשרה כפול אֶן בריבוע."),
    P("עם $c$ שווה חמש חלקי שש עשרה, שקטן מאחת, התנאי מתקיים.", do=show("c-c2"), hold=0.3,
      say="עם סִי שווה חמש חלקי שש עשרה, שקטן מאחת, התנאי מתקיים."),
    P("לכן מקרה 3, והפתרון הוא $f$ עצמה: $T(n)=\\Theta(n^2)$.", do=show("c-res"),
      say="לכן מקרה שלוש, והפתרון הוא אֶף עצמה: טִי של אֶן שווה תטא של אֶן בריבוע."),
    P("המלכודת: לכתוב את הרף בתור תשובה. במקרה 3 השורש שולט, והתשובה היא $f$.", do=show("c-t"), hold=0.4,
      say="המלכודת: לכתוב את הרף בתור תשובה. במקרה שלוש השורש שולט, והתשובה היא אֶף."),
], stage='<div class="stack">'
         '<div id="c-eq" class="bigmath h">$T(n)=5T(n/4)+n^2$</div>'
         + cmp("cc", "n^{\\log_4 5}\\approx n^{1.16}", "<", "n^2")
         + '<div id="c-reg" class="bigmath h" style="font-size:42px">$5\\,f(n/4)=\\tfrac{5}{16}\\,n^2\\le c\\cdot n^2$</div>'
         '<div id="c-res" class="bigmath h">$\\Theta(n^2)$</div></div>',
   panel=st.card("c-c1", "ex", "$4<5<16$, ולכן $1<\\log_4 5<2$")
         + st.card("c-c2", "rule", "🔑 סדירות: $c=\\tfrac{5}{16}<1$ ✓")
         + st.card("c-t", "trap", "⚠️ מקרה 3: התשובה היא $f(n)$, לא הרף"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>זמן הריצה של אלגוריתם הוא $T(n)=3T(n/2)+n^2$. '
        'פתרו בשיטת האב, ופרטו איזה מקרה רלוונטי ומדוע.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("סעיף ממבחן: זמן הריצה הוא $T(n)=3T(n/2)+n^2$. פותרים בשיטת האב, ומסבירים איזה מקרה.",
      do=show("x-eq"),
      say="סעיף ממבחן: זמן הריצה הוא טִי של אֶן שווה שלוש טִי של אֶן חלקי שתיים, ועוד אֶן בריבוע. פותרים בשיטת האב, ומסבירים איזה מקרה."),
    P("צעד ראשון: $a=3$ ו-$b=2$, והרף הוא $n$ בחזקת לוג בבסיס שתיים של שלוש.",
      say="צעד ראשון: אֵיי שווה שלוש ובִּי שווה שתיים, והרף הוא אֶן בחזקת לוג בבסיס שתיים של שלוש."),
    P("שתיים קטן משלוש, ושלוש קטן מארבע. לכן הלוג בין אחת לשתיים, בערך אחת נקודה חמישים ושמונה.",
      do=show("cx-l", "x-c1")),
    P("צעד שני: $f(n)=n^2$ גדולה מהרף בחזקה. אפסילון של שתי עשיריות, למשל, עובד.", do=show("cx-op", "cx-r"),
      say="צעד שני: אֶף של אֶן, אֶן בריבוע, גדולה מהרף בחזקה. אפסילון של שתי עשיריות, למשל, עובד."),
    P("לכן זה מקרה 3. ובודקים סדירות: שלוש כפול $n/2$ בריבוע הוא שלושה רבעים של $n^2$.", do=show("x-reg"),
      say="לכן זה מקרה שלוש. ובודקים סדירות: שלוש כפול אֶן חלקי שתיים בריבוע, הוא שלושה רבעים של אֶן בריבוע."),
    P("עם $c$ שווה שלושה רבעים, שקטן מאחת, התנאי מתקיים.", do=show("x-c2"), hold=0.3,
      say="עם סִי שווה שלושה רבעים, שקטן מאחת, התנאי מתקיים."),
    P("צעד שלישי: $T(n)=\\Theta(n^2)$.", do=show("x-res"),
      say="צעד שלישי: טִי של אֶן שווה תטא של אֶן בריבוע."),
    P("מלכודת ראשונה: לבחור מקרה 1, כי שלוש קריאות נשמעות כמו הרבה. אבל החזקה של הרף רק בערך אחת וחצי.",
      do=show("x-t1"),
      say="מלכודת ראשונה: לבחור מקרה אחד, כי שלוש קריאות נשמעות כמו הרבה. אבל החזקה של הרף רק בערך אחת וחצי."),
    P("מלכודת שנייה: לעצור אחרי ההשוואה. במקרה 3, בלי בדיקת סדירות ההסבר לא שלם.", do=show("x-t2"),
      say="מלכודת שנייה: לעצור אחרי ההשוואה. במקרה שלוש, בלי בדיקת סדירות ההסבר לא שלם."),
    P("ובדיקה: בחזקות של שתיים, $T(n)$ חלקי $n^2$ מתקרב לארבע. בדיוק כמו שמקרה 3 מבטיח.", do=show("x-k"),
      hold=0.5, say="ובדיקה: בחזקות של שתיים, טִי של אֶן חלקי אֶן בריבוע מתקרב לארבע. בדיוק כמו שמקרה שלוש מבטיח."),
], stage='<div class="stack">'
         '<div id="x-eq" class="bigmath h">$T(n)=3T(n/2)+n^2$</div>'
         + cmp("cx", "n^{\\log_2 3}\\approx n^{1.58}", "<", "n^2")
         + '<div id="x-reg" class="bigmath h" style="font-size:42px">$3\\,(\\tfrac n2)^2=\\tfrac34\\,n^2\\le c\\cdot n^2$</div>'
         '<div id="x-res" class="bigmath h">$\\Theta(n^2)$</div></div>',
   panel=STEM
         + st.card("x-c1", "ex", "$2<3<4$, ולכן $1<\\log_2 3<2$")
         + st.card("x-c2", "rule", "🔑 מקרה 3, סדירות עם $c=\\tfrac34$")
         + st.card("x-t1", "trap", "⚠️ $n^{1.58}<n^2$: לא מקרה 1")
         + st.card("x-t2", "trap", "⚠️ מקרה 3 בלי סדירות: הסבר חסר")
         + st.card("x-k", "ex", "$n=2^k$: $T(n)=4n^2-3\\cdot3^k$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום, שלושה צעדים. ראשון: הרף, $n$ בחזקת לוג בבסיס $b$ של $a$.", do=show("r-1"),
      say="לסיכום, שלושה צעדים. ראשון: הרף, אֶן בחזקת לוג בבסיס בִּי של אֵיי."),
    P("שני: משווים אליו את $f$. קטנה בחזקה, שווה, או גדולה בחזקה.", do=show("r-2"),
      say="שני: משווים אליו את אֶף. קטנה בחזקה, שווה, או גדולה בחזקה."),
    P("שלישי: מקרה 1 נותן את הרף. מקרה 2, את הרף כפול לוג. ומקרה 3, את $f$, אחרי בדיקת סדירות.", do=show("r-3"),
      say="שלישי: מקרה אחד נותן את הרף. מקרה שתיים, את הרף כפול לוג. ומקרה שלוש, את אֶף, אחרי בדיקת סדירות."),
    P("ברמה הבאה: קבועים, שורשים, ושאלות על הערך הנמוך ביותר של $a$. נתראה שם.", do=show("r-4"), hold=0.6,
      say="ברמה הבאה: קבועים, שורשים, ושאלות על הערך הנמוך ביותר של אֵיי. נתראה שם."),
], stage=f'<div class="stack">{RCASES}</div>',
   panel=st.card("r-1", "rule", "🔑 הרף: $n^{\\log_b a}$")
         + st.card("r-2", "rule", "🔑 $f$ קטנה / שווה / גדולה, בחזקה")
         + st.card("r-3", "rule", "🔑 הרף, הרף כפול $\\log n$, או $f(n)$")
         + st.card("r-4", "trap", "⚠️ מקרה 3: בודקים סדירות"))

VIDEO = Video("R04", "recurrences", "משפט האב: שלושת המקרים", [title, idea, ex1, ex2, exam, recap],
              bank={"25A-A-Q2b": None})

