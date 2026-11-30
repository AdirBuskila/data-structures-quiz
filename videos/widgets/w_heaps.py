# -*- coding: utf-8 -*-
"""Stage widgets for the heaps course (videos/heaps/P0x): a heap drawn as a tree AND as an array, together, one
frame per step. Every step comes from the course checker (tools/verify/needhelp/heaps/heap.py): the recorder below
subclasses its Heap and logs every swap the checker makes, and each helper asserts that its last frame equals the
checker's own result and is a valid heap. CSS: w_heaps.css (class prefix hp-).

Frames: frames(pfx, steps) draws every step at the same spot; ids {pfx}-f-<k}. go(pfx, k) hides frame k-1 and shows
frame k (a do= list). A step is a dict: a (array), hl {index: kind}, size (heap part, heapsort), cap (html caption),
blank (indices drawn as "?"). Kinds: cmp (blue, compared), swap (teal, just swapped), bad (red, violation),
new (amber, the element being placed), ok (green), done (dimmed, outside the heap).
"""
import html as _html
import math
from heaps import heap as H


def esc(s):
    return _html.escape(str(s), quote=True)


# ----------------------------------------------------------------------------- the checker, with a swap log
class Rec(H.Heap):
    """heap.Heap that logs (array after the swap, (i, j)) for every swap the checker performs"""
    def __init__(self, a=None, mx=False, build=False):
        self.log = []
        super().__init__(a, mx, build=False)
        if build:
            self.build()

    def _swap(self, i, j):
        super()._swap(i, j)
        self.log.append((list(self.a), (i, j)))


def S(a, hl=None, cap="", size=None, blank=()):
    return {"a": list(a), "hl": dict(hl or {}), "cap": cap, "size": size, "blank": tuple(blank)}


def _swaps_to_steps(r, start, mark, caps=None):
    """one step per logged swap from index `start` of r.log; `mark` = kind for the swapped pair"""
    out = []
    for k, (arr, (i, j)) in enumerate(r.log[start:]):
        cap = caps(k, arr, i, j) if caps else ""
        out.append(S(arr, {i: mark, j: mark}, cap))
    return out


def steps_insert(a, x, mx=False, caps=None):
    """insert x: the new leaf, then one frame per heapify-up swap. Returns (steps, Rec after)."""
    r = Rec(a, mx)
    assert r.is_heap()
    r.a.append(x)
    steps = [S(r.a, {len(r.a) - 1: "new"})]
    r.up(len(r.a) - 1)
    steps += _swaps_to_steps(r, 0, "swap", caps)
    ref = H.Heap(a, mx)
    ref.insert(x)
    assert ref.a == r.a == steps[-1]["a"] and r.is_heap() and ref.swaps == len(r.log)
    return steps, r


def steps_extract(a, mx=False, caps=None):
    """extract the top: [the heap, top marked] -> [last moved to the root] -> one frame per heapify-down swap"""
    r = Rec(a, mx)
    assert r.is_heap()
    top = r.a[0]
    steps = [S(r.a, {0: "bad", len(r.a) - 1: "new"})]
    last = r.a.pop()
    if r.a:
        r.a[0] = last
        steps.append(S(r.a, {0: "new"}))
        r.down(0)
    steps += _swaps_to_steps(r, 0, "swap", caps)
    ref = H.Heap(a, mx)
    assert ref.extract() == top and ref.a == r.a == steps[-1]["a"] and r.is_heap() and ref.swaps == len(r.log)
    return steps, r, top


def steps_build(a, mx=False):
    """build-heap: for i = n//2-1 .. 0 a frame 'heapify-down from i' and one frame per swap.
    Returns (steps, Rec, [(i, swaps at i)])."""
    r = Rec(a, mx)
    n = len(a)
    steps, per = [S(a)], []
    for i in range(n // 2 - 1, -1, -1):
        steps.append(S(r.a, {i: "new"}))
        k0 = len(r.log)
        r.down(i, n)
        steps += _swaps_to_steps(r, k0, "swap")
        per.append((i, len(r.log) - k0))
    ref = H.build_heap(a, mx)
    assert ref.a == r.a and r.is_heap() and ref.swaps == len(r.log)
    return steps, r, per


def steps_change(a, i, v, mx=False):
    """A[i] = v, then the checker's change_key (up or down). Returns (steps, Rec)."""
    r = Rec(a, mx)
    assert r.is_heap()
    r.a[i] = v
    steps = [S(r.a, {i: "new"})]
    old = a[i]
    (r.up if r.before(v, old) else r.down)(i)
    steps += _swaps_to_steps(r, 0, "swap")
    ref = H.Heap(a, mx)
    ref.change_key(i, v)
    assert ref.a == r.a and r.is_heap()
    return steps, r


def steps_delete(a, i, mx=False):
    """Delete(i): the last element takes index i, then up, and down only if up did not move it"""
    r = Rec(a, mx)
    assert r.is_heap()
    steps = [S(r.a, {i: "bad", len(r.a) - 1: "new"})]
    last = r.a.pop()
    if i < len(r.a):
        r.a[i] = last
        steps.append(S(r.a, {i: "new"}))
        j = r.up(i)
        if j == i:
            r.down(i)
    steps += _swaps_to_steps(r, 0, "swap")
    ref = H.Heap(a, mx)
    ref.delete_at(i)
    assert ref.a == r.a and r.is_heap()
    return steps, r


def heapsort_rounds(a):
    """ascending heapsort with a max-heap, recorded: returns (built array, [(array after the round, size after)])"""
    r = Rec(a, mx=True, build=True)
    built = list(r.a)
    rounds = []
    for end in range(len(a) - 1, 0, -1):
        r.a[0], r.a[end] = r.a[end], r.a[0]
        r.down(0, end)
        rounds.append((list(r.a), end))
    trace = H.heapsort_trace(a)
    assert trace[0] == built and [x for x, _ in rounds] == trace[1:] and trace[-1] == sorted(a)
    return built, rounds


# ----------------------------------------------------------------------------- drawing
def _level(i, d=2):
    """(level, position in the level) of index i in a d-ary almost complete tree"""
    lvl, first, width = 0, 0, 1
    while i >= first + width:
        first += width
        width *= d
        lvl += 1
    return lvl, i - first


def tree_svg(a, hl=None, size=None, blank=(), d=2, w=900, r=30, gap=100, idx=False, base=0, fs=30):
    """the heap as a tree; node of index i at its level slot. size: nodes >= size are dimmed (outside the heap)."""
    hl = hl or {}
    n = len(a)
    size = n if size is None else size
    levels = _level(n - 1, d)[0] + 1 if n else 1
    pos = {}
    for i in range(n):
        L, p = _level(i, d)
        slots = d ** L
        pos[i] = ((p + 0.5) * w / slots, r + 8 + L * gap + (16 if idx else 0))
    h = r * 2 + 16 + (levels - 1) * gap + (16 if idx else 0)
    o = [f'<svg class="hp-tree" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    for i in range(1, n):
        p = (i - 1) // d
        x1, y1 = pos[p]
        x2, y2 = pos[i]
        cls = "e"
        if i >= size:
            cls += " done"
        elif hl.get(i) == "swap" and hl.get(p) == "swap":
            cls += " swap"
        elif hl.get(i) in ("cmp", "bad") and hl.get(p) in ("cmp", "bad", "new"):
            cls += " " + hl[i]
        o.append(f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    for i in range(n):
        x, y = pos[i]
        k = hl.get(i, "")
        if i >= size:
            k = (k + " done").strip()
        q = i in blank
        o.append(f'<circle class="n {k}{" q" if q else ""}" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>'
                 f'<text class="v" x="{x:.1f}" y="{y + fs * 0.35:.1f}" style="font-size:{fs}px">{"?" if q else esc(a[i])}</text>')
        if idx:
            o.append(f'<text class="ix" x="{x + r + 5:.1f}" y="{y + 7:.1f}">{i + base}</text>')
    o.append("</svg>")
    return "".join(o)


def arr_html(a, hl=None, size=None, blank=(), cell=64, base=0, fs=30):
    """the array, LTR, index under each cell; cells >= size dimmed after a divider"""
    hl = hl or {}
    size = len(a) if size is None else size
    o = []
    for i, v in enumerate(a):
        k = hl.get(i, "")
        if i >= size:
            k += " done"
        if i == size and i > 0:
            o.append('<span class="hp-cut"></span>')
        q = i in blank
        o.append(f'<span class="hp-cw"><span class="hp-c {k}{" q" if q else ""}" style="width:{cell}px;height:{cell}px;'
                 f'font-size:{fs}px">{"?" if q else esc(v)}</span><i>{i + base}</i></span>')
    return f'<div class="hp-arr">{"".join(o)}</div>'


def frame(st, tree=True, arr=True, **kw):
    tkw = {k: v for k, v in kw.items() if k in ("d", "w", "r", "gap", "idx", "base", "fs")}
    akw = {k: v for k, v in kw.items() if k in ("cell", "base")}
    parts = []
    if tree:
        parts.append(tree_svg(st["a"], st["hl"], st["size"], st["blank"], **tkw))
    if arr:
        parts.append(arr_html(st["a"], st["hl"], st["size"], st["blank"], **akw))
    if kw.get("caps", True):
        parts.append(f'<div class="hp-cap">{st["cap"]}</div>')
    return "".join(parts)


def frames(pfx, steps, height, first=False, **kw):
    """all steps stacked at one spot (height px); ids {pfx}-f-<k>. first=True: frame 0 visible from the start."""
    o = [f'<div class="hp-frames" id="{pfx}" style="height:{height}px">']
    for k, st in enumerate(steps):
        h = "" if (first and k == 0) else " h"
        o.append(f'<div id="{pfx}-f-{k}" class="hp-frame{h}">{frame(st, **kw)}</div>')
    o.append("</div>")
    return "".join(o)


def go(pfx, k):
    """do= actions: frame k replaces frame k-1"""
    acts = [("show", f"{pfx}-f-{k}")]
    if k > 0:
        acts.insert(0, ("hide", f"{pfx}-f-{k - 1}"))
    return acts


def jump(pfx, old, new):
    return [("hide", f"{pfx}-f-{old}"), ("show", f"{pfx}-f-{new}")]


def seq(values, pfx=None, hidden_from=None, cls=""):
    """a row of value chips, LTR (an input or output sequence). With pfx: chip k has id {pfx}-<k>, hidden when
    k >= hidden_from."""
    o = []
    for k, v in enumerate(values):
        idattr = f' id="{pfx}-{k}"' if pfx else ""
        h = " h" if hidden_from is not None and k >= hidden_from else ""
        o.append(f'<span{idattr} class="hp-chip{h}">{esc(v)}</span>')
    return f'<div class="hp-seq {cls}">{"".join(o)}</div>'
