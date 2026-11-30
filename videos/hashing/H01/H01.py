# -*- coding: utf-8 -*-
"""H01 · פונקציית גיבוב, התנגשות ושרשור — video script (build: tools/video/vid.py H01).

Source: courses/hashing/C01.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): chaining with
m=8, h(k)=k mod 8, head insertion of 17, 9, 30, 41, 25, 6; load factor, a successful and a failed search, worst case.
The plan gives no bank anchor here: SAMP-1-Q1c and 22S-A-Q1c are content twins of quiz items C01-Q6 / C01-Q5.
Worked examples are new: m=9, h(k)=k mod 9, keys 31, 14, 58, 27, 49, 72 (collision of 31 and 58; chains; alpha=6/9;
searches for 49, 31 and the missing 85).
Avoided on purpose: every C01 quiz case (23 mod 7, the keys 12..47 mod 7, alpha=15/10, the chain 3,8,13,18 with m=5,
the random() hash, the 2n-table that sends everything to 3 cells) and the lesson's examples. Every cell, chain,
count and load factor below is computed with the course simulator (tools/verify/needhelp/hashing/sim.py).
"""
from fractions import Fraction
from vid import P, Scene, Video, show, hide
import stage as st
import w_hashing as w
from hashing import sim

# ---------------------------------------------------------------- worked example (m = 9)
M1 = 9
h1 = lambda k: k % M1
K1 = [31, 14, 58, 27, 49, 72]
assert divmod(31, 9) == (3, 4) and h1(58) == 4 and h1(31) == h1(58)          # the collision of the idea scene
C1 = sim.Chain(M1, h1)
for k in K1:
    C1.insert(k)
assert C1.t[4] == [49, 58, 31] and C1.t[0] == [72, 27] and C1.t[5] == [14]
assert Fraction(len(K1), M1) == Fraction(2, 3)
assert C1.search_cost(49) == 1 and C1.search_cost(31) == 3
assert h1(85) == 4 and 85 not in C1.t[4] and C1.search_cost(85) == 3           # a miss scans the whole list
H1 = w.chain_history(M1, h1, K1)
assert H1[4][-1] == C1.t[4] and H1[0][-1] == C1.t[0]

# ---------------------------------------------------------------- exam-style question (m = 8), original
M2 = 8
h2 = lambda k: k % M2
K2 = [17, 9, 30, 41, 25, 6]
C2 = sim.Chain(M2, h2)
for k in K2:
    C2.insert(k)
assert C2.t[1] == [25, 41, 9, 17] and C2.t[6] == [6, 30] and sum(map(len, C2.t)) == 6
assert Fraction(6, 8) == Fraction(3, 4)
assert C2.search_cost(9) == 3                                                   # 25, 41, 9
assert h2(33) == 1 and C2.search_cost(33) == 4                                  # the whole list of cell 1
H2 = w.chain_history(M2, h2, K2)


def insert_do(pfx, hist, h, keys, n, strip):
    """actions for inserting keys[n]: the row of its cell goes to its next version"""
    k = keys[n]
    c = h(k)
    j = sum(1 for x in keys[:n + 1] if h(x) == c)        # version after this insertion
    acts = hide(f"{pfx}-c-{c}-{j - 1}") + show(f"{pfx}-c-{c}-{j}", f"{strip}-k-{n}")
    if n:
        acts += hide(f"{strip}-k-{n - 1}") + show(f"{strip}-d-{n - 1}")
    return acts


# ---------------------------------------------------------------- stage parts
T0 = w.table("t0", M1, cells={4: [31, 58]}, cw=88)
CH1 = w.chains("c1", M1, H1)
S1 = w.keys_strip("k1", K1)
CH2 = w.chains("c2", M2, H2)
S2 = w.keys_strip("k2", K2)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את טבלת הגיבוב: לאיזה תא מגיע מפתח, ומה עושים כששני מפתחות רוצים את אותו תא."),
    P("נלמד את שיטת השרשור, נחשב גורם עומס, ונספור כמה עולה חיפוש.", hold=0.4),
], stage='<div class="kicker">H01 · טבלאות גיבוב</div><h1>פונקציית גיבוב, התנגשות ושרשור</h1>'
         '<p>לחשב לאיזה תא מגיע מפתח, לזהות התנגשות, לחשב גורם עומס ולהסביר מה עולה חיפוש בשרשור.</p>',
   layout="title")

idea = Scene("idea", "תא הבית", [
    P("טבלת גיבוב היא מערך של $m$ תאים, ממוספרים מאפס ועד $m$ פחות אחת.", do=show("t0"),
      say="טבלת גיבוב היא מערך של אֶם תאים, ממוספרים מאפס ועד אֶם פחות אחת."),
    P("פונקציית הגיבוב אומרת לכל מפתח באיזה תא הוא יושב. בקורס משתמשים הרבה בפונקציה $h(k)=k \\bmod m$.",
      do=show("i-f")),
    P("כלומר השארית של המפתח בחלוקה בגודל הטבלה. כאן $m=9$.", do=show("i-m")),
    P("ניקח את המפתח $31$. $31=3\\cdot 9+4$, ולכן השארית היא ארבע.", do=show("i-c1")),
    P("המפתח $31$ יושב בתא ארבע. לתא הזה קוראים תא הבית שלו.", do=show("t0-hl-4", "t0-v-4-31")),
    P("עכשיו מגיע המפתח $58$. $58=6\\cdot 9+4$, אז גם הוא רוצה את תא ארבע.", do=show("i-c2", "t0-x-4")),
    P("זו **התנגשות**: שני מפתחות שונים עם אותו תא בית.", do=show("i-r")),
    P("התנגשויות הן לא תקלה נדירה. יש הרבה יותר מפתחות אפשריים מתאים, ולכן הן יקרו תמיד."),
    P("השאלה היא רק איך מטפלים בהן. השיטה הראשונה: שרשור.", hold=0.4),
], stage=f'<div class="hs-stack">{T0}</div>',
   panel=st.card("i-f", "rule", "🔑 $h(k)=k \\bmod m$: השארית בחלוקה ב-$m$")
         + st.card("i-m", "plain", "כאן $m=9$")
         + st.card("i-c1", "ex", "$31=3\\cdot 9+4$, ולכן $h(31)=4$")
         + st.card("i-c2", "ex", "$58=6\\cdot 9+4$, ולכן $h(58)=4$")
         + st.card("i-r", "trap", "⚠️ התנגשות: שני מפתחות שונים, אותו תא בית"))

ex1 = Scene("ex1", "שרשור", [
    P("בשרשור כל תא מחזיק **רשימה מקושרת** של כל המפתחות שהגיעו אליו. כרגע כל הרשימות ריקות.",
      do=show("c1", "k1")),
    P("מפתח חדש נכנס לראש הרשימה של התא שלו. נכניס את המפתחות לפי הסדר."),
    P("$31$ הולך לתא ארבע, ו-$14$ לתא חמש.", do=insert_do("c1", H1, h1, K1, 0, "k1")
      + insert_do("c1", H1, h1, K1, 1, "k1") + hide("k1-k-0")),
    P("$58$ מתנגש עם $31$ בתא ארבע. אין בעיה: הוא נכנס לראש הרשימה, לפני $31$.",
      do=insert_do("c1", H1, h1, K1, 2, "k1") + show("c1-r-4")),
    P("$27$ מתחלק בתשע, אז הוא הולך לתא אפס.", do=hide("c1-r-4") + insert_do("c1", H1, h1, K1, 3, "k1")),
    P("$49$ נותן שארית ארבע, ונכנס לראש הרשימה של תא ארבע. ו-$72$ מתחלק בתשע, ולכן תא אפס.",
      do=insert_do("c1", H1, h1, K1, 4, "k1") + insert_do("c1", H1, h1, K1, 5, "k1") + hide("k1-k-4")
      + show("k1-d-5")),
    P("גורם העומס הוא מספר המפתחות חלקי מספר התאים: $\\alpha=6/9=2/3$.", do=hide("k1-k-5") + show("a-f")),
    P("בשרשור $\\alpha$ הוא האורך הממוצע של רשימה. והוא יכול להיות גם גדול מאחת.",
      say="בשרשור אלפא הוא האורך הממוצע של רשימה. והוא יכול להיות גם גדול מאחת."),
    P("חיפוש: מחשבים את תא הבית, וסורקים רק את הרשימה שלו. חיפוש $49$ מוצא אותו מיד, בראש הרשימה.",
      do=show("c1-r-4", "c1-c-4-3-h-0", "a-s")),
    P("חיפוש $31$ עובר על $49$, על $58$, ורק אז מוצא את $31$: שלושה איברים.",
      do=show("c1-c-4-3-h-1", "c1-c-4-3-h-2")),
    P("וחיפוש של $85$, שלא נמצא בטבלה? $85$ נותן שארית ארבע, ולכן סורקים את כל הרשימה. שלושה איברים, ולא מצאנו.",
      do=show("a-m")),
    P("שימו לב: חיפוש כושל עובר על **כל** הרשימה של התא, כי המפתח יכול להיות בכל מקום בה.", hold=0.4),
], stage=f'<div class="hs-stack">{S1}{CH1}</div>',
   panel=st.card("a-f", "rule", "🔑 $\\alpha=\\frac{n}{m}=\\frac{6}{9}=\\frac{2}{3}$")
         + st.card("a-s", "ex", "חיפוש $49$: איבר אחד. חיפוש $31$: שלושה")
         + st.card("a-m", "ex", "חיפוש $85$ (לא נמצא): כל הרשימה, שלושה"))

cost = Scene("cost", "כמה עולה חיפוש", [
    P("אם הפונקציה מפזרת את המפתחות באופן אחיד, אורך רשימה ממוצע הוא $\\alpha$.", do=show("s-1"),
      say="אם הפונקציה מפזרת את המפתחות באופן אחיד, אורך רשימה ממוצע הוא אלפא."),
    P("ולכן חיפוש עולה בממוצע $O(1+\\alpha)$: אחת בשביל חישוב התא, ועוד $\\alpha$ לסריקת הרשימה.",
      say="ולכן חיפוש עולה בממוצע אוֹ של אחת ועוד אלפא: אחת בשביל חישוב התא, ועוד אלפא לסריקת הרשימה.",
      do=show("s-2")),
    P("כש-$\\alpha$ קבוע, זה $O(1)$ בממוצע.", say="כשאלפא קבוע, זה אוֹ של אחת בממוצע.", do=show("s-3")),
    P("אבל זה ממוצע, לא הבטחה. במקרה הגרוע כל המפתחות נופלים לאותו תא.", do=show("s-4")),
    P("ואז יש רשימה אחת באורך $n$, וחיפוש סורק את כולה: $\\Theta(n)$.", do=show("s-5"), hold=0.4),
], stage='<div class="stack"><div class="bigmath">$O(1+\\alpha)$</div></div>',
   panel=st.card("s-1", "plain", "פיזור אחיד: אורך רשימה ממוצע $\\alpha$")
         + st.card("s-2", "rule", "🔑 חיפוש בממוצע: $O(1+\\alpha)$")
         + st.card("s-3", "ex", "$\\alpha$ קבוע: $O(1)$ בממוצע")
         + st.card("s-4", "trap", "⚠️ מקרה גרוע: כל המפתחות באותו תא")
         + st.card("s-5", "trap", "⚠️ אז חיפוש עולה $\\Theta(n)$"))

STEM = ('<div class="qstem hs-q"><span class="qid">בסגנון מבחן</span>טבלת גיבוב בשיטת השרשור בגודל $m=8$ '
        'עם $h(k)=k \\bmod 8$. מפתח חדש נכנס לראש הרשימה. מכניסים בסדר $17, 9, 30, 41, 25, 6$. '
        '(א) מהו $\\alpha$? (ב) כמה איברים נבדקים בחיפוש $9$? (ג) ובחיפוש $33$?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: טבלת שרשור בגודל שמונה, ומכניסים שישה מפתחות. נבנה את הטבלה קודם.", do=show("c2", "k2")),
    P("$17$ ו-$9$ נותנים שארית אחת. $9$ נכנס לראש, לפני $17$.",
      do=insert_do("c2", H2, h2, K2, 0, "k2") + insert_do("c2", H2, h2, K2, 1, "k2") + hide("k2-k-0")),
    P("$30$ נותן שש. $41$ ו-$25$ שוב נותנים אחת, וכל אחד נכנס לראש הרשימה.",
      do=insert_do("c2", H2, h2, K2, 2, "k2") + insert_do("c2", H2, h2, K2, 3, "k2")
      + insert_do("c2", H2, h2, K2, 4, "k2") + hide("k2-k-2", "k2-k-3") + show("k2-d-3")),
    P("ו-$6$ נכנס לתא שש, לפני $30$. בתא אחת יש עכשיו ארבעה מפתחות.",
      do=insert_do("c2", H2, h2, K2, 5, "k2") + hide("k2-k-4") + show("k2-d-5")),
    P("סעיף א: שישה מפתחות ושמונה תאים. $\\alpha=6/8=3/4$.", do=hide("k2-k-5") + show("x-a")),
    P("סעיף ב: $9$ בתא אחת. סורקים $25$, $41$, ורק אז $9$: שלושה איברים.",
      do=show("c2-r-1", "c2-c-1-4-h-0", "c2-c-1-4-h-1", "c2-c-1-4-h-2", "x-b")),
    P("סעיף ג: $33$ נותן שארית אחת, אבל הוא לא בטבלה. סורקים את כל הרשימה: ארבעה איברים.",
      do=show("c2-c-1-4-h-3", "x-c")),
    P("המלכודת: לחשוב שגורם עומס נמוך מבטיח חיפוש קצר. $\\alpha$ כאן פחות מאחת, ובכל זאת סרקנו ארבעה.",
      say="המלכודת: לחשוב שגורם עומס נמוך מבטיח חיפוש קצר. אלפא כאן פחות מאחת, ובכל זאת סרקנו ארבעה.",
      do=show("x-t")),
    P("כי $\\alpha$ הוא ממוצע. מה שקובע את החיפוש הוא האורך של הרשימה **הספציפית**.", hold=0.5,
      say="כי אלפא הוא ממוצע. מה שקובע את החיפוש הוא האורך של הרשימה הספציפית."),
], stage=f'<div class="hs-stack">{S2}{CH2}</div>',
   panel=STEM
         + st.card("x-a", "rule", "א. $\\alpha=\\frac{6}{8}=\\frac{3}{4}$")
         + st.card("x-b", "rule", "ב. $25\\to 41\\to 9$: שלושה איברים")
         + st.card("x-c", "rule", "ג. $33$ לא נמצא: ארבעה איברים")
         + st.card("x-t", "trap", "⚠️ $\\alpha$ קטן, ובכל זאת רשימה ארוכה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: תא הבית של מפתח הוא $h(k)$, כאן השארית בחלוקה ב-$m$.", do=show("r-1")),
    P("התנגשות היא שני מפתחות עם אותו תא בית. בשרשור הם פשוט חולקים רשימה.", do=show("r-2")),
    P("גורם העומס הוא $n$ חלקי $m$, והחיפוש סורק רק את הרשימה של תא הבית.", do=show("r-3")),
    P("בממוצע זה $O(1+\\alpha)$, ובמקרה הגרוע $\\Theta(n)$. ברמה הבאה: כתובת פתוחה. נתראה שם.",
      say="בממוצע זה אוֹ של אחת ועוד אלפא, ובמקרה הגרוע תטא של אֶן. ברמה הבאה: כתובת פתוחה. נתראה שם.",
      do=show("r-4"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$h(k)=k \\bmod m \\qquad \\alpha=\\frac{n}{m}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 תא הבית: $h(k)=k \\bmod m$")
         + st.card("r-2", "rule", "🔑 התנגשות: אותו תא בית; בשרשור, אותה רשימה")
         + st.card("r-3", "rule", "🔑 $\\alpha=n/m$; חיפוש סורק רשימה אחת")
         + st.card("r-4", "trap", "⚠️ ממוצע $O(1+\\alpha)$, מקרה גרוע $\\Theta(n)$"))

VIDEO = Video("H01", "hashing", "פונקציית גיבוב, התנגשות ושרשור", [title, idea, ex1, cost, exam, recap], bank={})
