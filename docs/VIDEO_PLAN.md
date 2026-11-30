# Video plan: מבני נתונים

One narrated video per guided level (presenter Shosh, Hebrew TTS), 4–6 minutes: title → idea → 1–2 worked examples
animated step by step → one exam question (or part) solved, with its trap → ~20 s recap. Boss levels become 2–3
question exam walkthroughs. Rules: `course-factory/docs/video-agent-brief.md`. Engine: `tools/video/` (synced, do not
edit). Config: `videos/app_config.py`.

Video id = course letter + level number: **R** recurrences, **A** avl, **H** hashing, **P** heaps
(`R03` = `courses/recurrences/C03.js`). Scripts: `videos/<course>/<ID>/<ID>.py`.

Exam anchors: a bank id NOT in `app_config.quiz_ids()` (only the boss levels reference the bank: 24 ids) and not a
content twin of any quiz item. The level quizzes are inline (no bankId), so the twin check is by content: many bank
items are numeric variants of one another or of a boss item (same keys in another order, same table, same stem with
other numbers). Those are marked "avoid" below. "verify" = the anchor's exact wording/answer was not re-solved for this
plan; the course agent checks it (and swaps it for an original "בסגנון מבחן" question if it does not fit).
Worked examples must be new data, never a quiz case of ANY level of the course (listed in each level file).

Checkers / simulators (on `sys.path` via `SIM_PATHS = ["tools/verify/needhelp"]`): `recurrences/check.py` (sympy/mpmath),
`avl/ref_avl.py` (course conventions: leaf height 0, B = h(L) − h(R), successor on two-child delete, fix every
unbalanced node on the way up on delete; tree text `20(10,30(.,40))`; import as `from avl import ref_avl`, likewise
`from hashing import sim`, `from heaps import heap`), `hashing/sim.py` (linear/quadratic/double probe lists, reach, build, cuckoo,
insertion-order check), `heaps/heap.py` (heapify, build_heap, heapsort_trace, d-ary helpers).

## recurrences (R) — 8 levels, R08 boss

| Video | Level | Title | Goal (short) | Boss | Planned worked examples | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| R01 | C01 | מקוד לנוסחת נסיגה | code → recurrence: calls, size, work | | f: two calls on n//3 after a loop over n → 2T(n/3)+O(n); g: one call inside a 4-round loop → 4T(n/2)+O(1) | **25B-A-Q1b** (MASHU on a queue: T(n−1)+O(1)) — DONE |
| R02 | C02 | פיתוח הנוסחה (איטרציה) | unroll, pattern at step k, stop at base | | T(n)=T(n−1)+n² → Θ(n³); T(n)=T(n/3)+1 → Θ(log n); 3T(n−1)+1 → Θ(3ⁿ) | 19B-A-Q1a (What(A,k,m): T(n)=T(n−2)+3, unroll → Θ(n)). Avoid 25B-B-Q1b (= quiz T(n−1)+5) |
| R03 | C03 | עץ הרקורסיה | draw the tree, level sums, dominant level | | 2T(n/4)+n (root dominates, Θ(n)); 8T(n/2)+n² (leaves, Θ(n³)) | 23S-A-Q4b (WHAT: 3T(n/3)+n+1, draw 3 levels → Θ(n log n)); 22S-B-Q4a is its twin — use one only |
| R04 | C04 | משפט האב: שלושת המקרים | n^{log_b a} vs f, pick the case | | 5T(n/2)+n² (case 1), 27T(n/3)+n³ (case 2), 2T(n/4)+n (case 3) | 25A-A-Q2b (3T(n/2)+n², case 3, with regularity); alt 24B-B-Q10 (T(n/3)+n²) |
| R05 | C05 | משפט האב: פרטים ומלכודות | constants, small terms, roots, a=1, lowest a | | 4T(n/16)+√n (case 2 with a root → √n log n); 2T(n/2)+n+log n (drop the small term) | 24B-A-Q23 (lowest a for aT(n/4)+n). Avoid 24B-A-Q24 (= quiz aT(n/3)+n²), 24B-B-Q11, 24S-A-Q10, 25S-B-Q5c (= quiz items) |
| R06 | C06 | מתי משפט האב לא חל | wrong form / f between the cases → tree | | 2T(n/2)+n log n (gap → n log² n by tree); T(n)=T(n−2)+n (no b) | original בסגנון מבחן (e.g. 8T(n/2)+n³ log n → Θ(n³ log² n)); 24B-B-Q12 (3T(3n/2)+…) only if not judged a twin of quiz T(3n/2)+n |
| R07 | C07 | עצים לא מאוזנים | q = c₁ᵖ + c₂ᵖ decides | | T(n/5)+T(n/2)+n (q=7/10 → Θ(n)); T(n/3)+T(2n/3)+n (q=1 → Θ(n log n)) | 19B-B-Q1b (2T(2n/5)+T(n/5)+n, q=1, multi-select). Avoid 24S-A-Q50/25S-A-Q5c (= quiz T(n/3)+T(n/2)+n) |
| R08 | C08 | מבחן מסכם | real exam items | ✓ | walkthrough of 3 items | 24B-A-Q19 (T(3n/5)+T(2n/5)+n), 24B-A-Q22 (lowest a, aT(n/2)+n), 24B-B-Q10 if not used in R04 (else 24S-A-Q6). None of the 6 boss ids |

## avl (A) — 8 levels, A08 boss

| Video | Level | Title | Goal (short) | Boss | Planned worked examples | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| A01 | C01 | גובה וגורם איזון | heights, B(v), is it AVL | | own trees, e.g. 30(20(10,25),40(.,50(45,.))) — compute h and B bottom-up | original בסגנון מבחן; alt 21S-A-Q3a (find the one node whose stored balance factor is wrong: postorder returning heights) — verify |
| A02 | C02 | ארבעת הגלגולים | which rotation, perform it | | LL and RL cases on new 5–7 node trees | 21S-A-Q3b (fix the unbalanced node: choose the rotation by the child's balance) — verify |
| A03 | C03 | הכנסה של מפתח אחד | insert, find the lowest unbalanced node, rotate | | insert into 7-node trees: one single, one double rotation | 22S-B-Q2a part א1 (insert 15 into the pictured tree; raster figure) — verify; part א2 belongs to A05 only if A05 does not take 22B-B-Q1b |
| A04 | C04 | הכנסת רצף מפתחות | insert a sequence into an empty tree | | a new 7-key sequence with 2 rotations | 21B-A-Q3a (build from 3,1,7,0,6,9,5,8,10,11). Avoid 24B-A-Q27–30, 24B-B-Q17–19 (same keys as boss 24B-A-Q26 / 24B-B-Q20) |
| A05 | C05 | מחיקה מעץ AVL | delete (successor), rotation incl. B(y)=0 | | delete a two-child node; delete a leaf that triggers the B(y)=0 single rotation | 22B-B-Q1b (delete the root of the pictured tree, successor rule) — verify figure |
| A06 | C06 | מספר צמתים מינימלי וגובה | N(h), leaf depth vs height | | N(h)=N(h−1)+N(h−2)+1 table; min nodes for height 6 | 22B-A-Q1a (draw an 11-node AVL where no insertion raises the height…) — verify. Avoid 24S-A-Q47 (= quiz leaf depth 6), 24B-A-Q2–Q6 and 24S-A-Q4 (variants of boss 24B-A-Q1 / 24S-A-Q21) |
| A07 | C07 | מחיקה עם הרבה גלגולים, ו-preorder | cascading rotations; is it a preorder | | a new tree where deleting one key rotates at two levels; a preorder check | 22S-C-Q2a (height-4 AVL where one deletion causes two rotations); alt 19B-A-Q3c (postorder: AVL / BST / not BST) |
| A08 | C08 | מבחן גמר | real exam items | ✓ | walkthrough of 2–3 items | 25A-A-Q1a (missing first preorder key X), 21B-B-Q3a (delete-min rotations in Fibonacci tree F₁₀), 25S-B-Q2a (insert 80,30,70,90,75,2,100 into the given tree) — verify. None of the 6 boss ids |

## hashing (H) — 8 levels, H08 boss

| Video | Level | Title | Goal (short) | Boss | Planned worked examples | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| H01 | C01 | פונקציית גיבוב, התנגשות ושרשור | h(k), collisions, α, chaining cost | | m=9, h(k)=k mod 9 with a short key list; α for a new n, m | original בסגנון מבחן. Avoid SAMP-1-Q1c and 22S-A-Q1c (= quiz items: 3 cells; random h) |
| H02 | C02 | גיבוב לינארי: הכנסה | linear insertion with wrap-around | | m=13 with a wrap-around cluster | original בסגנון מבחן (the linear-table bank items share the boss table) |
| H03 | C03 | חיפוש ומחיקה עם סימון "נמחק" | successful/failed search counts; tombstone | | new m=11 table: search hit, search miss, delete with and without the marker | 19B-B-Q6c (delete 15 then search 22: how many cells) — verify |
| H04 | C04 | גיבוב ריבועי | probe sequence, reachable cells | | m=7 and m=8 with i², count reachable cells | 19B-B-Q6a (find F(i) that yields the given table; F(i)=i² works) — verify |
| H05 | C05 | גיבוב כפול ופונקציית צעד תקינה | double-hash insert; step valid iff ≠0 and coprime to m | | m=13 insertion; which h₂ is valid for m=12 | 23B-B-Q3a (H(k,i)=(k+i·k²) mod 7: insert 9,2,5,4,3,8,1 if possible); alt 25B-A-Q4a/Q4b (m=10, h₂=1+k mod 7). Avoid 24S-A-Q30/Q52 (same stem as boss 24S-A-Q9) |
| H06 | C06 | האם הסדרה יכולה לבנות את הטבלה? | "must come before" constraints | | a new m=10 table with two clusters | original בסגנון מבחן. Avoid 24B-B-Q24/Q26/Q27, 25A-A-Q1d (same table as boss 24B-B-Q25); alt 19B-B-Q6b if H04 does not use that context |
| H07 | C07 | גיבוב קוקייה | evictions, cycle → rehash | | m=5 tables with a 3-step eviction chain; a cycle | 24S-A-Q11 (which keys end in T₂ for 13,17,20,24,39,88,28); alt 22S-A-Q4b (build 4+ collisions for one insert). Avoid 24B-A-Q37–41 (keys of boss 24B-A-Q42) |
| H08 | C08 | מבחן גמר | real exam items | ✓ | walkthrough of 2–3 items | 24B-A-Q31 (double hashing 1,6,18,16,5,22), 22B-A-Q4b (max collisions with a double hash), 22S-B-Q4b (step ⌊x/7⌋ can be 0) — verify. Avoid 24B-A-Q36 (keys of boss 24B-A-Q35) |

## heaps (P) — 9 levels, P09 boss

| Video | Level | Title | Goal (short) | Boss | Planned worked examples | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| P01 | C01 | ערימה במערך | parent/children indices, heap property, height/leaves | | n=11: indices of a node's family; one array that is a heap and one that is not | 23S-A-Q3a (Dana: fill a smudged root-to-leaf path of a 1..n min-heap) — verify figure |
| P02 | C02 | הכנסה ו-heapify-up | insert, swaps, worst case | | insert into a new 9-element heap (2 swaps), worst case for n=31 | 22S-B-Q1c (insert is Θ(1) in the best case? T/F) |
| P03 | C03 | הוצאת מינימום ו-heapify-down | swap with the smaller child, stop rule | | extract-min on a new 10-element heap | 21S-A-Q5a (extract-max on the pictured max-heap; draw) — verify figure |
| P04 | C04 | build-heap ב-O(n) | bottom-up heapify-down, why linear | | build-heap on a new 10-element array, step by step; sum of heights | original בסגנון מבחן. Avoid SAMP-1-Q1a (= quiz: comparisons on a sorted array) |
| P05 | C05 | שינוי מפתח ומחיקה מאינדקס | decrease/increase key; Delete(i) up or down | | decrease a leaf, increase the root, Delete(i) that goes up | 19B-B-Q4a (changing A[2^r] needs max{r, m−r} swaps? T/F); alt 23B-A-Q3b (increase(A,i,x) pseudocode) |
| P06 | C06 | Heapsort ויישומי תור עדיפויות | in-place heapsort; heap for selection | | heapsort rounds on a new 7-element array | 22S-C-Q4a (report all keys > x in a max-heap in O(k)). Avoid 22B-A-Q3 (= quiz: merge k sorted arrays) |
| P07 | C07 | ערימה d-ארית ועובדות מבנה | d-ary indices/costs; where min/max can sit | | ternary heap indices; where the 2nd largest can sit | 22B-B-Q2a (where can 62 sit in a 1..63 min-heap); alt 25B-A-Q2a (d-heap in an array) |
| P08 | C08 | מיזוג, חסמים תחתונים ותכנון | reduction to sorting; design with Delete(x) | | why Insert O(1) + Extract O(1) would sort in O(n) | 25S-B-Q4b (Dana: Insert and deleteMin both O(1)? reduction). Avoid 21B-B-Q4a, 19B-B-Q4c, 22S-A-Q1a, 25A-A-Q1b (= quiz items) |
| P09 | C09 | מבחן גמר | real exam items | ✓ | walkthrough of 2–3 items | 21B-B-Q1b (Delete_Max needs Ω(log n) for some heap?), 22S-C-Q1d (find max of a min-heap in O(log n)?), 25B-A-Q5a (leaves determine the height?) — verify. None of the 6 boss ids |

## Status
- R01 written (`videos/recurrences/R01/R01.py`), layout lint clean, not rendered.
- Every other row: to be written by the course agents (one agent per course).
