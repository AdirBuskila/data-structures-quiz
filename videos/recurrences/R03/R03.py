# -*- coding: utf-8 -*-
"""R03 · עץ הרקורסיה — video script (build: tools/video/vid.py R03).

Source: courses/recurrences/C03.js (lesson + goal). Exam anchor: 23S-A-Q4b (WHAT: three calls on thirds and a print
loop, T(n)=3T(n/3)+n+1, draw 3 levels -> Theta(n log n)), an open question that no guided quiz uses. 22S-B-Q4a is its
twin and is not touched. The printed pseudo code of 23S-A-Q4b has a bug in the split bounds (noted in the bank
solution), so the video states the intended split (three equal thirds) in words instead of showing the code.
Worked examples are new recurrences: 3T(n/4)+n (sums shrink, root dominates, Theta(n)) and 4T(n/3)+n (sums grow,
leaves dominate, Theta(n^{log_3 4})). Exact closed forms for powers of b are asserted below.
Avoided on purpose: every C03 quiz case (3T(n/2)+n level sum, 2T(n/2)+n, 4T(n/2)+n, 2T(n/2)+n^2, leaves of 4T(n/2)
at n=64, 2T(n/2)+1), the planned 2T(n/4)+n and 8T(n/2)+n^2 (8^{log n}=n^3 would answer C04-Q1, log_2 8).
"""
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_recurrences as w


# ---------------------------------------------------------------- examples (verified)
def rec(a, b, f, n, base=1):
    return base if n <= 1 else a * rec(a, b, f, n // b, base) + f(n)


for k in range(0, 14):
    n = 4 ** k
    assert rec(3, 4, lambda m: m, n) == 4 * n - 3 * 3 ** k          # 3T(n/4)+n = 4n - 3 n^{log_4 3}
    assert n <= rec(3, 4, lambda m: m, n) < 4 * n                    # root alone >= n; geometric sum < 4n
    lv = [3 ** i * (n // 4 ** i) for i in range(k)]                  # level sums n (3/4)^i
    assert all(4 * lv[i + 1] == 3 * lv[i] for i in range(k - 1))
for k in range(0, 14):
    n = 3 ** k
    assert rec(4, 3, lambda m: m, n) == 4 * 4 ** k - 3 * n           # 4T(n/3)+n = 4 n^{log_3 4} - 3n
    lv = [4 ** i * (n // 3 ** i) for i in range(k)]                  # level sums n (4/3)^i
    assert all(3 * lv[i + 1] == 4 * lv[i] for i in range(k - 1))
    assert 4 ** k == round(n ** math.log(4, 3))                      # leaves: 4^{log_3 n} = n^{log_3 4}
assert abs(math.log(4, 3) - 1.262) < 1e-3 and abs(math.log(3, 4) - 0.792) < 1e-3
assert rec(3, 4, lambda m: m, 4) == 7 and rec(4, 3, lambda m: m, 3) == 7

# exam 23S-A-Q4b: WHAT(A[i..j]) = if i<j: WHAT on each third; print A[i..j]
Q = BANK["23S-A-Q4b"]
assert "WHAT" in Q["question"] and Q.get("correctId") is None
assert "3T(n/3)+n+1" in Q["solution"].replace(" ", "") and "\\Theta(n \\log n)" in Q["solution"]


def what(i, j, cnt):
    cnt[0] += 1                                  # the test i<j
    if i < j:
        t = (j - i + 1) // 3                     # three equal thirds (n a power of 3): the intended split
        what(i, i + t - 1, cnt)
        what(i + t, i + 2 * t - 1, cnt)
        what(i + 2 * t, j, cnt)
        cnt[0] += j - i + 1                      # the print loop over the n cells of this call


for k in range(0, 9):
    n = 3 ** k
    c = [0]
    what(1, n, c)
    assert c[0] == rec(3, 3, lambda m: m + 1, n)                     # T(n) = 3T(n/3) + n + 1, T(1) = 1
    assert c[0] == k * n + (3 * n - 1) // 2                          # n per level, log_3 n levels, plus the +1s
assert [3 ** i * (81 // 3 ** i) for i in range(4)] == [81] * 4       # every level sums to n

# ---------------------------------------------------------------- stage parts
TG = w.tree("tg", [[("f(n)", None)],
                   [("f(n/b)", 0), ("\\cdots", None), ("f(n/b)", 0)],
                   "\\vdots",
                   "T(1)\\quad T(1)\\quad\\cdots\\quad T(1)"],
            sums={0: "f(n)", 1: "a\\cdot f(n/b)", 2: "a^i f(n/b^i)", 3: "a^{\\log_b n}=n^{\\log_b a}"},
            w=600, sumw=400)
T1 = w.tree("ta", [[("n", None)],
                   [("n/4", 0), ("n/4", 0), ("n/4", 0)],
                   [("n/16", j // 3) for j in range(9)],
                   "\\vdots",
                   "T(1)\\quad\\cdots\\quad T(1)"],
            sums={0: "n", 1: "\\tfrac34\\,n", 2: "(\\tfrac34)^2\\,n", 4: "n^{\\log_4 3}\\approx n^{0.79}"},
            w=660, sumw=330, font=25)
T2 = w.tree("tb", [[("n", None)],
                   [("n/3", 0), ("n/3", 0), ("n/3", 0), ("n/3", 0)],
                   "16\\times n/9",
                   "\\vdots",
                   "T(1)\\quad\\cdots\\quad T(1)"],
            sums={0: "n", 1: "\\tfrac43\\,n", 2: "(\\tfrac43)^2\\,n", 4: "4^{\\log_3 n}=n^{\\log_3 4}"},
            w=620, sumw=380)
TX = w.tree("tx", [[("n", None)],
                   [("n/3", 0), ("n/3", 0), ("n/3", 0)],
                   [("n/9", j // 3) for j in range(9)],
                   "\\vdots",
                   "T(1)\\quad\\cdots\\quad T(1)"],
            sums={0: "n", 1: "3\\cdot\\tfrac n3=n", 2: "9\\cdot\\tfrac n9=n", 4: "n"},
            w=660, sumw=330, font=25)

TY = TX.replace('id="tx-', 'id="ty-').replace("tx-", "ty-")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נצייר את עץ הרקורסיה של נוסחה, ונסכום אותו רמה אחרי רמה."),
    P("נראה שלוש התנהגויות: סכומים שקטנים, סכומים שגדלים, וסכומים שווים."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">R03 · נוסחאות נסיגה</div><h1>עץ הרקורסיה</h1>'
         '<p>לצייר את העץ של $T(n)=aT(n/b)+f(n)$, לסכום כל רמה, ולהחליט איזו רמה שולטת בסכום.</p>', layout="title")

idea = Scene("idea", "המבנה", [
    P("בעץ הרקורסיה כל צומת הוא קריאה אחת, ובתוכו כתובה העבודה שלה מחוץ לקריאות.", do=show("tg-L0")),
    P("השורש עושה $f(n)$, ויש לו $a$ ילדים, כל אחד על קלט בגודל $n/b$.", do=show("tg-L1"),
      say="השורש עושה אֶף של אֶן, ויש לו אֵיי ילדים, כל אחד על קלט בגודל אֶן חלקי בִּי."),
    P("ברמה $i$ יש $a$ בחזקת $i$ צמתים, כל אחד על $n/b^i$. זה הסכום של הרמה.", do=show("tg-L2", "tg-s0", "tg-s1", "tg-s2"),
      say="ברמה אַיי יש אֵיי בחזקת אַיי צמתים, כל אחד על אֶן חלקי בִּי בחזקת אַיי. זה הסכום של הרמה."),
    P("הקלט מגיע לגודל אחת אחרי $\\log_b n$ רמות. שם נמצאים העלים.", do=show("tg-L3", "i-c1"),
      say="הקלט מגיע לגודל אחת אחרי לוג בבסיס בִּי של אֶן רמות. שם נמצאים העלים."),
    P("ומספר העלים הוא $a$ בחזקת מספר הרמות, וזה שווה ל-$n$ בחזקת לוג בבסיס $b$ של $a$.", do=show("tg-s3", "i-c2"),
      say="ומספר העלים הוא אֵיי בחזקת מספר הרמות, וזה שווה לאֶן בחזקת לוג בבסיס בִּי של אֵיי.", hold=0.3),
    P("הפתרון הוא סכום כל הרמות. ומה שקובע אותו הוא איך הסכומים משתנים מרמה לרמה.", do=show("i-c3")),
    P("קטנים: השורש שולט. גדלים: העלים שולטים. שווים: כופלים במספר הרמות.", do=show("i-r"), hold=0.4),
], stage=f'<div class="stack">{TG}</div>',
   panel=st.card("i-c1", "ex", "עומק: $\\log_b n$ רמות")
         + st.card("i-c2", "ex", "עלים: $a^{\\log_b n}=n^{\\log_b a}$")
         + st.card("i-c3", "plain", "$T(n)$ = סכום כל הרמות")
         + st.card("i-r", "rule", "🔑 קטנים: השורש. גדלים: העלים. שווים: × מספר הרמות"))

ex1 = Scene("ex1", "סכומים שקטנים", [
    P("נתחיל ב-$T(n)=3T(n/4)+n$. בשורש העבודה היא $n$.", do=show("ta-L0", "ta-s0"),
      say="נתחיל בטִי של אֶן שווה שלוש טִי של אֶן חלקי ארבע, ועוד אֶן. בשורש העבודה היא אֶן."),
    P("ברמה הבאה שלושה צמתים, כל אחד על רבע מהקלט. הסכום: שלושה רבעים של $n$.", do=show("ta-L1", "ta-s1")),
    P("ברמה שאחריה תשעה צמתים, כל אחד $n/16$. הסכום: תשע שש עשרה, כלומר שלושה רבעים בריבוע.",
      do=show("ta-L2", "ta-s2"),
      say="ברמה שאחריה תשעה צמתים, כל אחד אֶן חלקי שש עשרה. הסכום: תשע חלקי שש עשרה, כלומר שלושה רבעים בריבוע."),
    P("כלומר בכל רמה הסכום מוכפל בשלושה רבעים. זו סדרה הנדסית יורדת.", do=show("ta-L3", "ta-L4", "ta-s4", "a-c1"),
      hold=0.3),
    P("וסדרה הנדסית יורדת קטנה מהאיבר הראשון חלקי אחת פחות המנה: $n$ חלקי רבע, כלומר $4n$.", do=show("a-c2"),
      say="וסדרה הנדסית יורדת קטנה מהאיבר הראשון חלקי אחת פחות המנה: אֶן חלקי רבע, כלומר ארבע אֶן."),
    P("ומלמטה, השורש לבדו כבר נותן $n$. לכן $T(n)=\\Theta(n)$: השורש שולט.", do=show("a-r"),
      say="ומלמטה, השורש לבדו כבר נותן אֶן. לכן טִי של אֶן שווה תטא של אֶן: השורש שולט."),
    P("המלכודת: לכפול את $n$ במספר הרמות ולקבל $n\\log n$. זה נכון רק כשכל הרמות שוות.", do=show("a-t"),
      say="המלכודת: לכפול את אֶן במספר הרמות ולקבל אֶן לוג אֶן. זה נכון רק כשכל הרמות שוות."),
    P("וכאן הן קטנות כל כך מהר, שכל הרמות יחד הן פחות מארבע פעמים השורש.", hold=0.4),
], stage=f'<div class="stack">{T1}</div>',
   panel=st.card("a-c1", "ex", "רמה $i$: $(\\tfrac34)^i\\,n$, סדרה יורדת")
         + st.card("a-c2", "ex", "סכום $<\\dfrac{n}{1-3/4}=4n$")
         + st.card("a-r", "rule", "🔑 $T(n)=\\Theta(n)$: השורש שולט")
         + st.card("a-t", "trap", "⚠️ $n\\log n$ רק כשכל הרמות שוות"))

ex2 = Scene("ex2", "סכומים שגדלים", [
    P("עכשיו $T(n)=4T(n/3)+n$. ארבע קריאות, כל אחת על שליש.", do=show("tb-L0", "tb-s0"),
      say="עכשיו טִי של אֶן שווה ארבע טִי של אֶן חלקי שלוש, ועוד אֶן. ארבע קריאות, כל אחת על שליש."),
    P("ברמה הראשונה ארבעה צמתים של $n/3$. הסכום: ארבעה שלישים של $n$.", do=show("tb-L1", "tb-s1"),
      say="ברמה הראשונה ארבעה צמתים של אֶן חלקי שלוש. הסכום: ארבעה שלישים של אֶן."),
    P("ברמה השנייה שש עשרה צמתים של $n/9$. הסכום מוכפל שוב בארבעה שלישים.", do=show("tb-L2", "tb-s2"),
      say="ברמה השנייה שש עשרה צמתים של אֶן חלקי תשע. הסכום מוכפל שוב בארבעה שלישים."),
    P("הפעם המנה גדולה מאחת. הסדרה עולה, והאיבר הגדול ביותר הוא האחרון: העלים.",
      do=show("tb-L3", "tb-L4", "b-c1"), hold=0.3),
    P("כמה עלים? ארבע בחזקת מספר הרמות, שהוא לוג בבסיס שלוש של $n$.", do=show("tb-s4"),
      say="כמה עלים? ארבע בחזקת מספר הרמות, שהוא לוג בבסיס שלוש של אֶן."),
    P("וזה $n$ בחזקת לוג בבסיס שלוש של ארבע. בערך $n$ בחזקת אחת נקודה עשרים ושש.", do=show("b-c2"),
      say="וזה אֶן בחזקת לוג בבסיס שלוש של ארבע. בערך אֶן בחזקת אחת נקודה עשרים ושש."),
    P("בסדרה הנדסית עולה הסכום הוא פעמים קבוע מהאיבר האחרון. לכן $T(n)$ הוא תטא של מספר העלים.",
      do=show("b-r"),
      say="בסדרה הנדסית עולה הסכום הוא פעמים קבוע מהאיבר האחרון. לכן טִי של אֶן הוא תטא של מספר העלים."),
    P("ובחזקות של שלוש אפשר לחשב בדיוק: ארבע כפול מספר העלים, פחות שלוש $n$.", do=show("b-k"),
      say="ובחזקות של שלוש אפשר לחשב בדיוק: ארבע כפול מספר העלים, פחות שלוש אֶן."),
    P("המלכודת: לחשוב שיש $n$ עלים. יש $n$ עלים רק כש-$a$ שווה ל-$b$.", do=show("b-t"), hold=0.4,
      say="המלכודת: לחשוב שיש אֶן עלים. יש אֶן עלים רק כשאֵיי שווה לבִּי."),
], stage=f'<div class="stack">{T2}</div>',
   panel=st.card("b-c1", "ex", "רמה $i$: $(\\tfrac43)^i\\,n$, סדרה עולה")
         + st.card("b-c2", "ex", "עלים: $n^{\\log_3 4}\\approx n^{1.26}$")
         + st.card("b-r", "rule", "🔑 $T(n)=\\Theta(n^{\\log_3 4})$: העלים שולטים")
         + st.card("b-k", "ex", "$n=3^k$: $T(n)=4n^{\\log_3 4}-3n$")
         + st.card("b-t", "trap", "⚠️ מספר העלים הוא $n^{\\log_b a}$, לא $n$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>הפונקציה <span dir="ltr">WHAT(A[i..j])</span> קוראת '
        'לעצמה על כל אחד משלושת השלישים של הקטע, ואז מדפיסה את כל איבריו. כתבו את הנוסחה, ציירו שלוש רמות '
        'של העץ ומצאו נוסחה סגורה.</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: הפונקציה WHAT מקבלת קטע של מערך, וקוראת לעצמה על כל אחד משלושת השלישים שלו.",
      say="שאלה ממבחן: הפונקציה ווֹט מקבלת קטע של מערך, וקוראת לעצמה על כל אחד משלושת השלישים שלו."),
    P("אחרי שלוש הקריאות היא מדפיסה את כל $n$ האיברים של הקטע, ולפני כן בודקת תנאי אחד."),
    P("לכן הנוסחה: $T(n)=3T(n/3)+n+1$.", do=show("x-r1"),
      say="לכן הנוסחה: טִי של אֶן שווה שלוש טִי של אֶן חלקי שלוש, ועוד אֶן, ועוד אחת."),
    P("את האחת נזניח בציור. בשורש העבודה היא $n$.", do=show("tx-L0", "tx-s0")),
    P("ברמה הראשונה שלושה צמתים של $n/3$, וביחד שוב $n$.", do=show("tx-L1", "tx-s1"),
      say="ברמה הראשונה שלושה צמתים של אֶן חלקי שלוש, וביחד שוב אֶן."),
    P("ברמה השנייה תשעה צמתים של $n/9$, ושוב $n$. כאן כל הרמות שוות.", do=show("tx-L2", "tx-s2"),
      say="ברמה השנייה תשעה צמתים של אֶן חלקי תשע, ושוב אֶן. כאן כל הרמות שוות."),
    P("העץ נגמר כש-$n/3^k=1$, כלומר אחרי לוג בבסיס שלוש של $n$ רמות.", do=show("tx-L3", "tx-L4", "tx-s4", "x-c1"),
      say="העץ נגמר כשאֶן חלקי שלוש בחזקת קֵיי שווה אחת, כלומר אחרי לוג בבסיס שלוש של אֶן רמות.", hold=0.3),
    P("סכום כל הרמות: $n$ כפול מספר הרמות. לכן $T(n)=\\Theta(n\\log n)$.", do=show("x-r2"),
      say="סכום כל הרמות: אֶן כפול מספר הרמות. לכן טִי של אֶן שווה תטא של אֶן לוג אֶן."),
], stage=f'<div class="stack">{TX}</div>',
   panel=STEM
         + st.card("x-r1", "rule", "🔑 $T(n)=3T(n/3)+n+1$")
         + st.card("x-c1", "ex", "$\\log_3 n$ רמות, בכל אחת $n$")
         + st.card("x-r2", "rule", "🔑 $T(n)=\\Theta(n\\log n)$")
         )

exam2 = Scene("exam2", "שאלה ממבחן: המלכודת", [
    P("והאחת שהזנחנו? יש אחת לכל צומת, כלומר פחות מ-$2n$ בסך הכול. זה לא משנה את הסדר.", do=show("ty-L0","ty-L1","ty-L2","ty-L3","ty-L4","ty-s0","ty-s1","ty-s2","ty-s4","y-r2","x-c2"),
      say="והאחת שהזנחנו? יש אחת לכל צומת, כלומר פחות משתיים אֶן בסך הכול. זה לא משנה את הסדר."),
    P("המלכודת: לכתוב $\\Theta(n)$, כי בשורש יש רק $n$. כשהרמות שוות, כל אחת מהן נספרת.", do=show("x-t"),
      say="המלכודת: לכתוב תטא של אֶן, כי בשורש יש רק אֶן. כשהרמות שוות, כל אחת מהן נספרת."),
    P("ובהרצה על 81 איברים: ארבע רמות של 81, ועוד הבדיקות. בדיוק כמו הנוסחה.", hold=0.5),
], stage=f'<div class="stack">{TY}</div>',
   panel=st.card("y-r2", "rule", "🔑 $T(n)=\\Theta(n\\log n)$")
         + st.card("x-c2", "plain", "ה-$1$ בכל צומת: פחות מ-$2n$ בסך הכול")
         + st.card("x-t", "trap", "⚠️ רמות שוות: כופלים במספר הרמות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ברמה $i$ יש $a^i$ צמתים בגודל $n/b^i$, ויש $\\log_b n$ רמות.", do=show("r-1"),
      say="לסיכום: ברמה אַיי יש אֵיי בחזקת אַיי צמתים בגודל אֶן חלקי בִּי בחזקת אַיי, ויש לוג בבסיס בִּי של אֶן רמות."),
    P("סכומים שקטנים: השורש שולט. סכומים שגדלים: העלים שולטים, ויש $n^{\\log_b a}$ עלים.", do=show("r-2"),
      say="סכומים שקטנים: השורש שולט. סכומים שגדלים: העלים שולטים, ויש אֶן בחזקת לוג בבסיס בִּי של אֵיי עלים."),
    P("וסכומים שווים: כופלים במספר הרמות, ומקבלים גורם של $\\log n$.", do=show("r-3")),
    P("ברמה הבאה נראה איך משפט האב עושה את ההשוואה הזו בלי לצייר. נתראה שם.", do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$T(n)=\\sum_{i=0}^{\\log_b n} a^i f(n/b^i)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 רמה $i$: $a^i$ צמתים בגודל $n/b^i$")
         + st.card("r-2", "rule", "🔑 קטנים: $\\Theta(f(n))$. גדלים: $\\Theta(n^{\\log_b a})$")
         + st.card("r-3", "rule", "🔑 שווים: סכום רמה × $\\log n$")
         + st.card("r-4", "trap", "⚠️ $\\log n$ מופיע רק כשהרמות שוות"))

VIDEO = Video("R03", "recurrences", "עץ הרקורסיה", [title, idea, ex1, ex2, exam, exam2, recap],
              bank={"23S-A-Q4b": None})
