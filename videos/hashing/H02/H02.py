# -*- coding: utf-8 -*-
"""H02 · כתובת פתוחה וגיבוב לינארי: הכנסה — video script (build: tools/video/vid.py H02).

Source: courses/hashing/C02.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): linear probing,
m=10, h(k)=k mod 10, insert 47, 38, 59, 77, 18, 68 into an empty table; where does 68 go, and how many collisions
in total. The plan gives no bank anchor here (the linear-table bank items 24B-B-Q24..27 and 25A-A-Q1d share the boss
table of 24B-B-Q25).
Worked example (new): m=13, h(k)=k mod 13, insert 24, 5, 11, 37, 12, 26: a cluster that wraps from cell 12 to 0.
Avoided on purpose: every C02 quiz case (m=11 with 5,16,27; m=10 with 19,29,39; 13,24,35,43 with m=10; m=9 with
18,27,9,36; the missing "% m" bug) and the lesson's example. Every cell and collision count below is computed with the
course simulator (sim.Open + sim.linear) and cross-checked with the widget's trace.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_hashing as w
from hashing import sim

# ---------------------------------------------------------------- worked example (m = 13)
M1 = 13
K1 = [24, 5, 11, 37, 12, 26]
lin1 = sim.linear(lambda k: k % M1, M1)
O1, R1 = sim.build(M1, lin1, K1)
T1, ST1 = w.open_trace(M1, lin1, K1)
assert O1.t == T1 == [37, 12, 26, None, None, 5, None, None, None, None, None, 24, 11]
assert R1 == [(11, 0), (5, 0), (12, 1), (0, 2), (1, 2), (2, 2)]
assert (12 + 1) % 13 == 0                                         # the wrap-around
assert [c for _, c, _ in ST1[3][1]] == [11, 12, 0]                 # 37: 11, 12, then 0
assert [c for _, c, _ in ST1[5][1]] == [0, 1, 2]                   # 26: home 0 is taken by 37, a key of another home
assert sum(c for _, c in R1) == 7
for home in range(M1):                                              # a new key lands in cell 3 iff its home is in the cluster
    probe = sim.Open(M1, sim.linear(lambda k: k, M1))
    probe.t = list(T1)
    assert (probe.insert(home)[0] == 3) == (home in (11, 12, 0, 1, 2, 3)), home

# ---------------------------------------------------------------- exam-style question (m = 10), original
M2 = 10
K2 = [47, 38, 59, 77, 18, 68]
lin2 = sim.linear(lambda k: k % M2, M2)
O2, R2 = sim.build(M2, lin2, K2)
T2, ST2 = w.open_trace(M2, lin2, K2)
assert O2.t == T2 == [77, 18, 68, None, None, None, None, 47, 38, 59]
assert R2 == [(7, 0), (8, 0), (9, 0), (0, 3), (1, 3), (2, 4)]
assert sum(c for _, c in R2) == 10                                 # (ב) collisions in total
assert R2[-1][0] == 2 and 8 + 4 == 12                               # 68 -> cell 2; without mod: cell 12, no such cell


def cells_of(steps):
    out = {}
    for k, _, fin in steps:
        out.setdefault(fin, []).append(k)
    return out


TB1 = w.table("t1", M1, cells=cells_of(ST1), tags=w.probe_tags(ST1), cw=70)
TB2 = w.table("t2", M2, cells=cells_of(ST2), tags=w.probe_tags(ST2), cw=80)
S1 = w.keys_strip("k1", K1)
S2 = w.keys_strip("k2", K2)


def step(pfx, steps, n, strip, prev=True):
    """actions of the phrase that inserts key n: clear key n-1's marks, mark the probes of key n"""
    on, _ = w.probe_do(pfx, steps[n], n)
    acts = []
    if n and prev:
        _, clr = w.probe_do(pfx, steps[n - 1], n - 1)
        acts += clr + hide(f"{strip}-k-{n - 1}") + show(f"{strip}-d-{n - 1}")
    return acts + on + show(f"{strip}-k-{n}")


def done(pfx, steps, n, strip):
    _, clr = w.probe_do(pfx, steps[n], n)
    return clr + hide(f"{strip}-k-{n}") + show(f"{strip}-d-{n}")


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור משרשור לכתובת פתוחה: כל מפתח יושב בתא משלו, בתוך המערך עצמו."),
    P("נלמד להכניס מפתחות בגיבוב לינארי, כולל המעבר מסוף הטבלה לתחילתה, ונספור התנגשויות.", hold=0.4),
], stage='<div class="kicker">H02 · טבלאות גיבוב</div><h1>כתובת פתוחה וגיבוב לינארי: הכנסה</h1>'
         '<p>להכניס סדרת מפתחות לטבלה בגיבוב לינארי, כולל עטיפה סביב סוף הטבלה, ולספור התנגשויות.</p>',
   layout="title")

idea = Scene("idea", "סדרת הבדיקות", [
    P("בכתובת פתוחה אין רשימות. כל תא מחזיק מפתח אחד לכל היותר, ולכן אפשר להכניס לכל היותר $m$ מפתחות.",
      do=show("i-1")),
    P("כשתא הבית תפוס, בודקים תא אחר, ועוד אחד, עד שמוצאים תא פנוי. זו **סדרת הבדיקות** של המפתח.",
      do=show("i-2")),
    P("בגיבוב לינארי הסדרה פשוטה: מתחילים בתא הבית, וזזים כל פעם תא אחד ימינה.", do=show("i-f")),
    P("$i$ הוא מספר הניסיון. בניסיון אפס בודקים את תא הבית, בניסיון אחת את התא שאחריו, וכן הלאה.",
      say="אַיי הוא מספר הניסיון. בניסיון אפס בודקים את תא הבית, בניסיון אחת את התא שאחריו, וכן הלאה."),
    P("וה-$\\bmod m$ בסוף חשוב מאוד: אחרי התא האחרון חוזרים לתא אפס.", do=show("i-w"),
      say="והמוֹד אֶם בסוף חשוב מאוד: אחרי התא האחרון חוזרים לתא אפס."),
    P("כל תא תפוס שבדקנו בדרך הוא **התנגשות**. את התא הפנוי שבו נכנסנו לא סופרים.", do=show("i-c"),
      hold=0.4),
], stage='<div class="stack"><div class="bigmath">$h(k,i)=\\bigl(h(k)+i\\bigr) \\bmod m$</div>'
         '<div class="hs-cap">$i=0,1,2,\\dots$ מספר הניסיון</div></div>',
   panel=st.card("i-1", "plain", "תא אחד, מפתח אחד: $n\\le m$")
         + st.card("i-2", "ex", "תא הבית תפוס? ממשיכים בסדרת הבדיקות")
         + st.card("i-f", "rule", "🔑 לינארי: כל פעם תא אחד הלאה")
         + st.card("i-w", "trap", "⚠️ אחרי התא האחרון בא תא $0$, בזכות $\\bmod m$")
         + st.card("i-c", "rule", "🔑 התנגשויות = תאים תפוסים שנבדקו"))

ex1 = Scene("ex1", "דוגמה: עטיפה", [
    P("טבלה בגודל שלוש עשרה, $h(k)=k \\bmod 13$, ריקה בהתחלה. נכניס שישה מפתחות.", do=show("t1", "k1")),
    P("$24$ נותן שארית אחת עשרה. התא פנוי, והוא נכנס מיד.", do=step("t1", ST1, 0, "k1")),
    P("$5$ נכנס לתא חמש. גם בלי התנגשות.", do=step("t1", ST1, 1, "k1")),
    P("$11$ מגיע לתא אחת עשרה, שתפוס. התנגשות אחת, ובניסיון הבא תא שתים עשרה פנוי.",
      do=step("t1", ST1, 2, "k1")),
    P("$37$ גם נותן אחת עשרה. אחת עשרה תפוס, שתים עשרה תפוס, ואחרי התא האחרון חוזרים לתא אפס.",
      do=step("t1", ST1, 3, "k1")),
    P("$(12+1) \\bmod 13=0$. תא אפס פנוי, ו-$37$ נכנס אליו אחרי שתי התנגשויות.", do=show("a-w"),
      say="שתים עשרה ועוד אחת, מוֹד שלוש עשרה, שווה אפס. תא אפס פנוי, ו-37 נכנס אליו אחרי שתי התנגשויות."),
    P("$12$ מגיע לתא הבית שתים עשרה, תפוס. אחר כך אפס, תפוס. הוא נכנס לתא אחת.", do=step("t1", ST1, 4, "k1")),
    P("ו-$26$, שתא הבית שלו הוא אפס, נתקע בשני תאים תפוסים ונכנס לתא שתיים.",
      do=step("t1", ST1, 5, "k1") + show("a-c")),
    P("שימו לב: הוא התנגש במפתחות עם תא בית **אחר**. הרצף התפוס גדל, וכל מי שנופל בתוכו מאריך אותו.",
      do=done("t1", ST1, 5, "k1")),
    P("לרצף כזה קוראים אשכול. כאן הוא עוטף את סוף הטבלה: מתא אחת עשרה ועד תא שתיים.", do=show("a-r")),
    P("ולמה זה מזיק? מפתח חדש שתא הבית שלו הוא אחד מחמשת התאים של האשכול, ייכנס בסוף לתא שלוש.",
      do=show("t1-hl-3")),
    P("יחד עם תא שלוש עצמו, שישה בתים מתוך שלוש עשרה מובילים לאותו תא. ככל שהאשכול גדל, הוא גדל מהר יותר."),
    P("ובספירה: אפס, אפס, אחת, שתיים, שתיים, שתיים. שבע התנגשויות בשש הכנסות.", do=hide("t1-hl-3")
      + show("a-n"), hold=0.4),
], stage=f'<div class="hs-stack">{S1}{TB1}</div>',
   panel=st.card("a-w", "rule", "🔑 $(12+1)\\bmod 13=0$: חוזרים לתחילת הטבלה")
         + st.card("a-c", "ex", "$26$: בית $0$, תפוס ב-$37$ שהבית שלו $11$")
         + st.card("a-r", "trap", "⚠️ רצף תפוס גדל מעצמו, גם מעל לסוף הטבלה")
         + st.card("a-n", "ex", "התנגשויות: $0+0+1+2+2+2=7$"))

STEM = ('<div class="qstem hs-q"><span class="qid">בסגנון מבחן</span>גיבוב לינארי בטבלה ריקה בגודל $m=10$ עם $h(k)=k \\bmod 10$. '
        'מכניסים בסדר $47, 38, 59, 77, 18, 68$. (א) לאיזה תא ייכנס $68$? '
        '(ב) כמה התנגשויות יהיו בכל ההכנסות יחד?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: טבלה בגודל עשר, ושישה מפתחות. שואלים לאן ייכנס $68$, וכמה התנגשויות יהיו בסך הכול.",
      do=show("t2", "k2")),
    P("$47$, $38$ ו-$59$ נכנסים לתאי הבית שלהם: שבע, שמונה ותשע. אפס התנגשויות.",
      do=step("t2", ST2, 0, "k2") + step("t2", ST2, 1, "k2", prev=False) + step("t2", ST2, 2, "k2", prev=False)),
    P("$77$: שבע, שמונה ותשע תפוסים. אחרי תשע חוזרים לאפס, והוא פנוי. שלוש התנגשויות.",
      do=w.probe_do("t2", ST2[0], 0)[1] + w.probe_do("t2", ST2[1], 1)[1] + w.probe_do("t2", ST2[2], 2)[1]
      + hide("k2-k-0", "k2-k-1", "k2-k-2") + show("k2-d-0", "k2-d-1", "k2-d-2")
      + w.probe_do("t2", ST2[3], 3)[0] + show("k2-k-3")),
    P("$18$: שמונה, תשע ואפס תפוסים, והוא נכנס לתא אחת. עוד שלוש התנגשויות.", do=step("t2", ST2, 4, "k2")),
    P("ועכשיו $68$. שמונה, תשע, אפס ואחת תפוסים. ארבע התנגשויות, והוא נכנס לתא שתיים.",
      do=step("t2", ST2, 5, "k2") + show("x-a")),
    P("סעיף ב: אפס, ועוד שלוש, ועוד שלוש, ועוד ארבע. בסך הכול עשר התנגשויות.", do=show("x-b")),
    P("המלכודת: לשכוח את ה-$\\bmod$. אז אחרי תשע באים תא עשר, אחת עשרה, שתים עשרה, ותאים כאלה לא קיימים.",
      say="המלכודת: לשכוח את המוֹד. אז אחרי תשע באים תא עשר, אחת עשרה, שתים עשרה, ותאים כאלה לא קיימים.",
      do=show("x-t1")),
    P("מלכודת שנייה: לספור את התא הפנוי כהתנגשות. סופרים רק תאים תפוסים שבדקנו.", do=show("x-t2"), hold=0.5),
], stage=f'<div class="hs-stack">{S2}{TB2}</div>',
   panel=STEM
         + st.card("x-a", "rule", "א. $68$: $8,9,0,1$ תפוסים, נכנס לתא $2$")
         + st.card("x-b", "rule", "ב. $0+0+0+3+3+4=10$ התנגשויות")
         + st.card("x-t1", "trap", "⚠️ בלי $\\bmod 10$ אין תא $10$, ואין תא $12$")
         + st.card("x-t2", "trap", "⚠️ התא הפנוי אינו התנגשות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בכתובת פתוחה כל תא מחזיק מפתח אחד, וכשהבית תפוס עוברים בסדרת הבדיקות.", do=show("r-1")),
    P("בגיבוב לינארי זזים תא אחד בכל ניסיון, ותמיד עושים $\\bmod m$: אחרי התא האחרון בא תא אפס.",
      say="בגיבוב לינארי זזים תא אחד בכל ניסיון, ותמיד עושים מוֹד אֶם: אחרי התא האחרון בא תא אפס.",
      do=show("r-2")),
    P("התנגשויות הן התאים התפוסים שבדקנו, ורצפים תפוסים נוטים לגדול.", do=show("r-3")),
    P("ברמה הבאה נחפש ונמחק מטבלה כזו. נתראה שם.", hold=0.6),
], stage='<div class="stack"><div class="bigmath">$h(k,i)=\\bigl(h(k)+i\\bigr) \\bmod m$</div></div>',
   panel=st.card("r-1", "rule", "🔑 תא תפוס? ממשיכים בסדרת הבדיקות")
         + st.card("r-2", "rule", "🔑 לינארי: $+1$ בכל ניסיון, תמיד $\\bmod m$")
         + st.card("r-3", "trap", "⚠️ התנגשויות: רק תאים תפוסים; אשכולות גדלים"))

VIDEO = Video("H02", "hashing", "כתובת פתוחה וגיבוב לינארי: הכנסה", [title, idea, ex1, exam, recap], bank={})
