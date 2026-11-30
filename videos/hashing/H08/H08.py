# -*- coding: utf-8 -*-
"""H08 · מבחן גמר: טבלאות גיבוב — boss walkthrough video (build: tools/video/vid.py H08).

Source: courses/hashing/C08.js (boss). Three real exam items, none of them a boss-quiz id:
  24B-B-Q21  double hashing h(x,i)=(x mod 11 + i((x mod 7)+1)) mod 11, keys 11,5,6,22,7,13: which claim is true (d: 22 -> 2)
  22B-A-Q4b  h(x,i)=((x mod 5)+i(1+x mod 3)) mod 5: three keys with the maximum number of collisions (15,30,45: 3)
  21B-A-Q1e  T/F: with deletions, deleting a key and reinserting it always restores the state (false)
Changed from the plan on purpose: 24B-A-Q31 (keys 1,6,18,16,5,22 with the function of the boss item 24B-A-Q35) would
show 16 landing in cell 5 and 18 in cell 7, which eliminates option b of the boss item 24B-A-Q35 ("16 -> 8") under the
same function; 24B-B-Q21 uses that function with keys that share nothing with 24B-A-Q35's options (8, 16, 21, 12).
22S-B-Q4b (the keys of 24B-A-Q35) is skipped for the same reason. The counterexample for 21B-A-Q1e is new
(m=7, h1=k mod 7, h2=1+(k mod 5), keys 3 and 10), not the official m=13 one.
Not touched: the six boss ids (24B-A-Q35, 24S-A-Q9, 21B-B-Q1e, 24B-B-Q25, 19B-A-Q6c, 24B-A-Q42) and their variants.
"""
from itertools import permutations
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_hashing as w
from hashing import sim

# ---------------------------------------------------------------- 24B-B-Q21
QA = BANK["24B-B-Q21"]
KA = [11, 5, 6, 22, 7, 13]
pa = sim.double(lambda x: x % 11, lambda x: x % 7 + 1, 11)
TA, STA = w.open_trace(11, pa, KA)
OA, _ = sim.build(11, pa, KA)
assert OA.t == TA and OA.show() == {0: 11, 2: 22, 5: 5, 6: 6, 7: 7, 9: 13}
assert (22 % 7 + 1, 13 % 7 + 1) == (2, 7) and (0 + 2) % 11 == 2 and (2 + 7) % 11 == 9
assert QA["correctId"] == "d"
claims = {"a": (13, 2), "b": (5, 0), "c": (7, 0), "d": (22, 2)}
for o in QA["options"]:
    k, c = claims[o["id"]]
    assert f"${k}$" in o["value"] and f"${c}$" in o["value"]
    assert (OA.show().get(c) == k) == (o["id"] == "d")

# ---------------------------------------------------------------- 22B-A-Q4b
pb = lambda x, i: ((x % 5) + i * (1 + x % 3)) % 5
best = max(sum(c for _, c in sim.build(5, pb, ks)[1]) for ks in permutations(range(60), 3))
assert best == 3                                            # 0 + 1 + 2: the most three keys can collide
OB, RB = sim.build(5, pb, [15, 30, 45])
assert RB == [(0, 0), (1, 1), (2, 2)] and [pb(15, i) for i in range(3)] == [0, 1, 2]
assert all(x % 5 == 0 and x % 3 == 0 for x in (15, 30, 45))
TB, STB = w.open_trace(5, pb, [15, 30, 45])

# ---------------------------------------------------------------- 21B-A-Q1e (false), own counterexample
QC = BANK["21B-A-Q1e"]
assert QC["verdict"] is False
pc = sim.double(lambda k: k % 7, lambda k: 1 + k % 5, 7)
OC = sim.Open(7, pc)
OC.insert(3)
OC.insert(10)
OC.delete(3)
BEFORE = list(OC.t)
assert BEFORE == [None, None, None, sim.DELETED, 10, None, None]
OC.delete(10)
OC.insert(10)
assert OC.t == [None, None, None, 10, sim.DELETED, None, None] and OC.t != BEFORE

# ---------------------------------------------------------------- stage parts


def cells_of(steps):
    out = {}
    for k, _, fin in steps:
        out.setdefault(fin, []).append(k)
    return out


TBA = w.table("ta", 11, cells=cells_of(STA), tags=w.probe_tags(STA), cw=80)
SA = w.keys_strip("ka", KA)
OPTS = [(o["id"], o["value"].replace("המפתח ", "").replace(" ייכנס לתא באינדקס ", " בתא ").replace(" במערך.", ""))
        for o in QA["options"]]
MC = st.options("q", OPTS)
TBB = w.table("tb", 5, cells=cells_of(STB), tags=w.probe_tags(STB), cw=100)
TBC = w.table("tc", 7, cells={3: [3, w.DEL, 10], 4: [10, w.DEL]}, cw=100)


def step(pfx, steps, n, strip=None, prev=True):
    on, _ = w.probe_do(pfx, steps[n], n)
    acts = []
    if n and prev:
        acts += w.probe_do(pfx, steps[n - 1], n - 1)[1]
        if strip:
            acts += hide(f"{strip}-k-{n - 1}") + show(f"{strip}-d-{n - 1}")
    return acts + on + (show(f"{strip}-k-{n}") if strip else [])


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה מבחן הגמר של טבלאות הגיבוב. נפתור יחד שלוש שאלות אמיתיות ממבחנים."),
    P("גיבוב כפול עם טבלה לבנות, שאלה על מקסימום התנגשויות, ונכון או לא נכון על מחיקה.", hold=0.4),
], stage='<div class="kicker">H08 · טבלאות גיבוב</div><h1>מבחן גמר: טבלאות גיבוב</h1>'
         '<p>שלוש שאלות אמיתיות: הכנסה בגיבוב כפול, מקסימום התנגשויות, ומחיקה והכנסה מחדש.</p>',
   layout="title")

STEM_A = ('<div class="qstem hs-q"><span class="qid">24B-B-Q21</span>מכניסים $11,5,6,22,7,13$ למערך ריק בגודל $11$ '
          'עם $h(x,i)=\\bigl(x \\bmod 11+i((x \\bmod 7)+1)\\bigr) \\bmod 11$. איזו טענה נכונה?</div>')
qa = Scene("qa", "שאלה 1: גיבוב כפול", [
    P("שאלה ראשונה: גיבוב כפול בטבלה בגודל אחת עשרה. הבית הוא מודולו אחת עשרה, והצעד הוא מודולו שבע ועוד אחת.",
      say="שאלה ראשונה: גיבוב כפול בטבלה בגודל אחת עשרה. הבית הוא מוֹד אחת עשרה, והצעד הוא מוֹד שבע ועוד אחת.",
      do=show("ta", "ka")),
    P("לא מנחשים. בונים את הטבלה מפתח אחרי מפתח. $11$ נכנס לתא אפס.", do=step("ta", STA, 0, "ka")),
    P("$5$, $6$: לתאי הבית שלהם, חמש ושש.",
      do=step("ta", STA, 1, "ka") + step("ta", STA, 2, "ka", prev=False)),
    P("$22$ מתחלק באחת עשרה, ותא אפס תפוס. הצעד שלו: $22$ מודולו שבע זה אחת, ועוד אחת, שתיים. הוא נכנס לתא שתיים.",
      say="22 מתחלק באחת עשרה, ותא אפס תפוס. הצעד שלו: 22 מוֹד שבע זה אחת, ועוד אחת, שתיים. הוא נכנס לתא שתיים.",
      do=w.probe_do("ta", STA[1], 1)[1] + hide("ka-k-1") + show("ka-d-1") + step("ta", STA, 3, "ka")),
    P("$7$ נכנס לתא שבע. ו-$13$ נותן שתיים, שתפוס עכשיו בידי $22$.", do=step("ta", STA, 4, "ka")),
    P("הצעד של $13$: שש ועוד אחת, שבע. שתיים ועוד שבע, תא תשע.", do=step("ta", STA, 5, "ka")),
    P("עכשיו הטענות. $13$ בתא שתיים? לא, הוא בתשע. $5$ בתא אפס? לא, בבית שלו.",
      do=show("q-opts", "q-x-a", "q-x-b")),
    P("$7$ בתא אפס? לא, גם הוא בבית שלו. ו-$22$ בתא שתיים: כן. זו התשובה.", do=show("q-x-c", "q-ok-d")),
    P("המלכודת: לחשב את הצעד של $13$ לפי $22$ שיושב בתא. הצעד תמיד של המפתח שמכניסים.", hold=0.5),
], stage=f'<div class="hs-stack">{SA}{TBA}{MC}</div>', panel=STEM_A)

STEM_B = ('<div class="qstem hs-q"><span class="qid">22B-A-Q4b</span>$h(x,i)=\\bigl((x \\bmod 5)+i(1+x \\bmod 3)\\bigr) '
          '\\bmod 5$. הראו הכנסה של $3$ איברים למערך בגודל $5$ שגורמת למקסימום התנגשויות.</div>')
qb = Scene("qb", "שאלה 2: מקסימום התנגשויות", [
    P("שאלה שנייה: שלושה מפתחות, טבלה בגודל חמש. מה הכי הרבה התנגשויות שאפשר לקבל, ואיך?"),
    P("קודם חסם: הראשון נכנס לטבלה ריקה, אפס התנגשויות. השני פוגש לכל היותר מפתח אחד, והשלישי לכל היותר שניים.",
      do=show("b-1")),
    P("כלומר לכל היותר אפס ועוד אחת ועוד שתיים, שלוש. עכשיו צריך דוגמה שמגיעה לזה.", do=show("b-2")),
    P("הרעיון: שלושה מפתחות עם אותו בית **ואותו צעד**. אז סדרת הבדיקות שלהם זהה לגמרי.", do=show("b-3")),
    P("אותו בית: אותה שארית בחלוקה בחמש. אותו צעד: אותה שארית בחלוקה בשלוש. למשל $15$, $30$ ו-$45$.",
      do=show("b-4", "tb")),
    P("$15$ נכנס לתא אפס.", do=step("tb", STB, 0)),
    P("$30$: תא אפס תפוס, והצעד אחת, אז תא אחת. התנגשות אחת.", do=step("tb", STB, 1)),
    P("$45$: אפס תפוס, אחת תפוס, ובניסיון שתיים תא שתיים. שתי התנגשויות. סך הכול שלוש, המקסימום.",
      do=step("tb", STB, 2) + show("b-5")),
    P("המלכודת: לספור את ההכנסה הראשונה כהתנגשות, ולענות ארבע או שש. סופרים רק תאים תפוסים.", hold=0.5),
], stage=f'<div class="hs-stack">{TBB}</div>',
   panel=STEM_B
         + st.card("b-1", "plain", "חסם: $0+1+2$")
         + st.card("b-2", "rule", "🔑 לכל היותר $3$ התנגשויות")
         + st.card("b-3", "ex", "אותו בית ואותו צעד: אותה סדרה")
         + st.card("b-4", "ex", "$15,30,45$: שארית $0$ בחמש ובשלוש")
         + st.card("b-5", "rule", "🔑 $0+1+2=3$ ✓"))

STEM_C = ('<div class="qstem hs-q"><span class="qid">21B-A-Q1e</span>נכון או לא נכון: בגיבוב כפול עם מחיקה, '
          'הוצאת אלמנט והכנסתו מחדש מיד אחריה תמיד מחזירות את המבנה בדיוק למצב שלפני שתי הפעולות.</div>')
qc = Scene("qc", "שאלה 3: מחיקה והכנסה", [
    P("שאלה שלישית, נכון או לא נכון: אם מוציאים מפתח ומיד מכניסים אותו שוב, האם המבנה חוזר בדיוק למה שהיה?"),
    P("זה נשמע נכון. אבל זכרו: מחיקה משאירה סימון, והכנסה רשאית להשתמש בסימון **הראשון** שהיא פוגשת.",
      do=show("c-1")),
    P("ניקח טבלה בגודל שבע, עם בית מודולו שבע וצעד אחת ועוד השארית בחלוקה בחמש. מכניסים $3$ לתא שלוש.",
      do=show("tc", "tc-v-3-3")),
    P("$10$ גם מגיע לשלוש. הצעד שלו אחת, אז הוא נכנס לתא ארבע. ואז מוחקים את $3$: בתא שלוש נשאר סימון.",
      do=show("tc-v-4-10") + hide("tc-v-3-3") + show("tc-v-3-DEL")),
    P("זה המצב שלנו, לפני השאלה. עכשיו מוציאים את $10$: גם תא ארבע מקבל סימון.",
      do=show("c-2") + hide("tc-v-4-10") + show("tc-v-4-DEL")),
    P("ומכניסים את $10$ מחדש. תא הבית שלו, שלוש, מסומן, כלומר פנוי להכנסה. הוא נכנס לשם.",
      do=hide("tc-v-3-DEL") + show("tc-v-3-10", "tc-hl-3")),
    P("לפני: סימון בשלוש, ו-$10$ בארבע. אחרי: $10$ בשלוש, וסימון בארבע. המבנה השתנה.", do=show("c-3")),
    P("לכן הטענה **לא נכונה**. ודוגמה נגדית אחת מספיקה כדי להפריך טענה עם המילה תמיד.", do=show("c-4"),
      hold=0.5),
], stage=f'<div class="hs-stack">{TBC}</div>',
   panel=STEM_C
         + st.card("c-1", "rule", "🔑 הכנסה משתמשת בסימון הראשון בסדרה")
         + st.card("c-2", "plain", "לפני: $3$ נמחק, $10$ בתא $4$")
         + st.card("c-3", "ex", "אחרי: $10$ בתא $3$, סימון בתא $4$")
         + st.card("c-4", "trap", "⚠️ לא נכון: דוגמה נגדית אחת מספיקה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום המבחן: בגיבוב כפול בונים את הטבלה צעד אחרי צעד, והצעד תמיד של המפתח המוכנס.", do=show("r-1")),
    P("בשאלות מקסימום: קודם חסם, ואז דוגמה שמגיעה אליו. אותו בית ואותו צעד נותנים אותה סדרה.", do=show("r-2")),
    P("ובנכון או לא נכון: חפשו דוגמה נגדית קטנה, ובדקו אותה עד הסוף. בהצלחה במבחן!", do=show("r-3"), hold=0.6),
], stage='<div class="stack"><div class="bigmath">$h(k,i)=\\bigl(h_1(k)+i\\cdot h_2(k)\\bigr) \\bmod m$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בונים צעד צעד; הצעד של המוכנס")
         + st.card("r-2", "rule", "🔑 מקסימום: חסם, ואז דוגמה")
         + st.card("r-3", "trap", "⚠️ \"תמיד\": מספיקה דוגמה נגדית אחת"))

VIDEO = Video("H08", "hashing", "מבחן גמר: טבלאות גיבוב", [title, qa, qb, qc, recap],
              bank={"24B-B-Q21": "d", "22B-A-Q4b": None, "21B-A-Q1e": None})
