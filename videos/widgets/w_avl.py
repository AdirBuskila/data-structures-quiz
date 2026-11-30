# -*- coding: utf-8 -*-
"""Stage widgets for the avl course (videos/avl/A0x): a binary tree drawn from a verified ref_avl tree, with heights,
balance factors, z/y/x roles and highlight rings; a stack of tree frames (rotation steps shown one after the other);
a row of keys (an insertion sequence). Every number drawn is computed from the tree (ref_avl), never typed.
CSS: w_avl.css (class prefix av-).

Ids of tree_svg(pfx, ...), per key k:
  {pfx}-n-k   node group (circle + key)          {pfx}-e-k   edge from k up to its parent
  {pfx}-hl-k  teal ring                          {pfx}-bad-k red ring (a node with |B| >= 2)
  {pfx}-b-k   balance-factor badge (right top)   {pfx}-ht-k  height label (left top)
  {pfx}-t-k   free tag (left top; text from tags={k: text}) — do not use together with heights on one node
"""
import html as _html
from avl import ref_avl as A

R = 29


def esc(s):
    return _html.escape(str(s), quote=True)


def tree(text):
    """parse the course notation and check it is a BST"""
    t = A.parse(text)
    assert A.is_bst(t), text
    return t


def copy(n):
    return None if n is None else A.parse(A.fmt(n))


def nodes(n, d=0, par=None):
    """[(key, depth, parent key, node)] preorder"""
    if n is None:
        return []
    return [(n.k, d, par, n)] + nodes(n.l, d + 1, n.k) + nodes(n.r, d + 1, n.k)


def hb(n):
    """{key: (height, B)} recomputed from scratch (does not trust stored heights)"""
    return {k: (A.true_height(m), A.true_bal(m)) for k, _, _, m in nodes(n)}


def _num(b):
    return str(b).replace("-", "−")


def tree_svg(pfx, root, keys=None, step=None, dy=104, maxw=1000, bf="hidden", heights=None, tags=None,
             hidden=(), hl=(), bad=(), roles=None, rows=None, bf_vals=None):
    """root: ref_avl Node. keys: the x grid (sorted keys; default the tree's own) so that frames of one story keep
    every key at the same x (a rotation keeps the inorder, so nodes only move up and down).
    bf: 'hidden' (badges start hidden), 'shown', None (no badges). heights: None / 'hidden' / 'shown'.
    hidden: keys whose node+edge start hidden; hl/bad: rings shown from the start; roles: {k: 'z'} shown tags;
    tags: {k: text} hidden tags. rows: fixed number of depth rows (frame height), default the tree's own.
    bf_vals: {k: value} badges that show a STORED value instead of the computed one (an exam about a wrong field)."""
    ns = nodes(root)
    keys = sorted(keys or [k for k, *_ in ns])
    assert set(k for k, *_ in ns) <= set(keys)
    assert A.is_bst(root)
    n = len(keys)
    step = step or min(96, (maxw - 2 * (R + 30)) / max(1, n - 1))
    pad = R + 30
    X = {k: pad + i * step for i, k in enumerate(keys)}
    depth = max(d for _, d, _, _ in ns)
    rows = max(rows or 0, depth + 1)
    top = R + 34
    Y = lambda d: top + d * dy
    W = round(2 * pad + (n - 1) * step)
    H = round(Y(rows - 1) + R + 14)
    info = hb(root)
    tags = dict(tags or {})
    roles = dict(roles or {})
    o = [f'<svg class="av-tree" id="{pfx}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" direction="ltr">']
    edges, body = [], []
    for k, d, par, _ in ns:
        h = " h" if k in hidden else ""
        x, y = X[k], Y(d)
        if par is not None:
            px, py = X[par], Y(d - 1)
            edges.append(f'<line id="{pfx}-e-{k}" class="av-edge{h}" x1="{px:.1f}" y1="{py:.1f}" x2="{x:.1f}" y2="{y:.1f}"/>')
        hh, b = info[k]
        rings = (f'<circle id="{pfx}-hl-{k}" class="av-hl{"" if k in hl else " h"}" cx="{x:.1f}" cy="{y:.1f}" r="{R + 8}"/>'
                 f'<circle id="{pfx}-bad-{k}" class="av-badring{"" if k in bad else " h"}" cx="{x:.1f}" cy="{y:.1f}" r="{R + 8}"/>')
        node = (f'<g id="{pfx}-n-{k}" class="av-node{h}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{R}"/>'
                f'<text x="{x:.1f}" y="{y + 9:.1f}" class="av-key">{esc(k)}</text></g>')
        extra = ""
        if bf:
            b = (bf_vals or {}).get(k, b)
            cls = "bad" if abs(b) >= 2 else "ok"
            hid = " h" if bf == "hidden" else ""
            bx, by = x + R * 0.95, y - R * 0.95
            extra += (f'<g id="{pfx}-b-{k}" class="av-bf {cls}{hid}"><rect x="{bx - 19:.1f}" y="{by - 16:.1f}" width="38" '
                      f'height="30" rx="15"/><text x="{bx:.1f}" y="{by + 7:.1f}">{_num(b)}</text></g>')
        if heights:
            hid = " h" if heights == "hidden" else ""
            extra += (f'<text id="{pfx}-ht-{k}" class="av-ht{hid}" x="{x - R - 4:.1f}" y="{y - R + 4:.1f}">'
                      f'h={_num(hh)}</text>')
        if k in tags or k in roles:
            hid = "" if k in roles else " h"
            extra += (f'<text id="{pfx}-t-{k}" class="av-role{hid}" x="{x - R - 6:.1f}" y="{y - R + 6:.1f}">'
                      f'{esc(roles.get(k, tags.get(k)))}</text>')
        body.append(rings + node + extra)
    o += edges + body + ["</svg>"]
    return "".join(o)


def frames(pfx, items, cap_h=56):
    """items: [(svg html, caption html)] stacked in one box, the first visible: ids {pfx}-f0, {pfx}-f1, …
    (switch with hide(f'{pfx}-f{i}') + show(f'{pfx}-f{i+1}'))."""
    import re
    W = max(int(re.search(r'width="(\d+)"', s).group(1)) for s, _ in items)
    H = max(int(re.search(r'height="(\d+)"', s).group(1)) for s, _ in items) + (cap_h if any(c for _, c in items) else 0)
    out = [f'<div class="av-frames" id="{pfx}" style="width:{W}px;height:{H}px">']
    for i, (s, c) in enumerate(items):
        cap = f'<div class="av-cap">{c}</div>' if c else ""
        out.append(f'<div id="{pfx}-f{i}" class="av-fr{"" if i == 0 else " h"}">{cap}{s}</div>')
    out.append("</div>")
    return "".join(out)


def seq(pfx, keys, size=40):
    """a row of keys (an insertion order), LTR. Ids {pfx}-c-i (current: teal box), {pfx}-d-i (done: dimmed)."""
    cells = "".join(f'<span class="av-sq"><i id="{pfx}-d-{i}" class="av-sqd h"></i><i id="{pfx}-c-{i}" class="av-sqc h"></i>'
                    f'<b>{esc(k)}</b></span>' for i, k in enumerate(keys))
    return f'<div class="av-seq" id="{pfx}" style="font-size:{size}px">{cells}</div>'


# ----------------------------------------------------------------------------- traced operations
class Traced(A.AVL):
    """ref_avl.AVL that records the whole tree at every step of a fix: 'placed' (BST insert/delete done, before the
    first fix), 'before' (an unbalanced z found), 'mid' (after the first half of a double rotation), 'after' (after a
    rotation), 'final'. Each snap: dict(kind, tree, z, rot, y, x). The result is asserted equal to plain ref_avl."""

    def __init__(self, root=None, pred=False):
        super().__init__(root, pred)
        self.snaps, self._pending, self._placed = [], None, False

    def _snap(self, kind, **kw):
        self.snaps.append(dict(kind=kind, tree=copy(self.root), **kw))

    def _flush(self):
        if not self._placed:
            self._placed = True
            self._snap("placed")
        if self._pending:
            self._snap("after", **self._pending)
            self._pending = None

    def fix(self, n):
        self._flush()
        A.upd(n)
        b = A.bal(n)
        if abs(b) <= 1:
            return n
        if b > 1:
            y = n.l
            if A.bal(y) < 0:
                x = y.r
                kw = dict(z=n.k, y=y.k, x=x.k, rot="LR")
                self.log.append(("LR", n.k))
                self._snap("before", **kw)
                n.l = A.rot_left(y)
                self._snap("mid", **kw)
                r = A.rot_right(n)
            else:
                kw = dict(z=n.k, y=y.k, x=(y.l.k if y.l else None), rot="LL")
                self.log.append(("LL", n.k))
                self._snap("before", **kw)
                r = A.rot_right(n)
        else:
            y = n.r
            if A.bal(y) > 0:
                x = y.l
                kw = dict(z=n.k, y=y.k, x=x.k, rot="RL")
                self.log.append(("RL", n.k))
                self._snap("before", **kw)
                n.r = A.rot_right(y)
                self._snap("mid", **kw)
                r = A.rot_left(n)
            else:
                kw = dict(z=n.k, y=y.k, x=(y.r.k if y.r else None), rot="RR")
                self.log.append(("RR", n.k))
                self._snap("before", **kw)
                r = A.rot_left(n)
        self._pending = kw
        return r

    def _done(self, op, k, n0):
        self._flush()
        self._snap("final")
        plain = A.AVL(copy(self._start), pred=self.pred)
        getattr(plain, op)(k)
        assert A.fmt(plain.root) == A.fmt(self.root) and plain.log == self.log[n0:], (A.fmt(plain.root), plain.log)
        assert A.is_avl(self.root) and A.is_bst(self.root)

    def insert(self, k):
        self._start, self._placed, self._pending = copy(self.root), False, None
        n0 = len(self.log)
        super().insert(k)
        self._done("insert", k, n0)
        return self.log[n0:]

    def delete(self, k):
        self._start, self._placed, self._pending = copy(self.root), False, None
        n0 = len(self.log)
        super().delete(k)
        self._done("delete", k, n0)
        return self.log[n0:]


def op(text_or_root, kind, k, pred=False):
    """one traced insert/delete on a copy; returns (snaps, rotations [(kind, z)], final root)"""
    root = tree(text_or_root) if isinstance(text_or_root, str) else copy(text_or_root)
    t = Traced(root, pred=pred)
    rots = getattr(t, kind)(k)
    return t.snaps, rots, t.root


def bst_only(text_or_root, kind, k):
    """plain BST insert/delete (successor), no rebalancing: the 'placed' tree"""
    snaps, _, _ = op(text_or_root, kind, k)
    return snaps[0]["tree"]


def fix_all(text_or_root):
    """an already unbalanced tree (no insert/delete): fix every unbalanced node bottom up, with the same snapshots.
    Returns (snaps, rotations, final root)."""
    root = tree(text_or_root) if isinstance(text_or_root, str) else copy(text_or_root)
    keys = A.inorder(root)
    t = Traced(root)
    t._placed = True
    t._snap("placed")

    def walk(n):
        if n is None:
            return None
        n.l = walk(n.l)
        n.r = walk(n.r)
        return t.fix(n)
    t.root = walk(t.root)
    t._flush()
    t._snap("final")
    assert A.is_avl(t.root) and A.is_bst(t.root) and A.inorder(t.root) == keys
    return t.snaps, list(t.log), t.root
