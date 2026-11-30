# -*- coding: utf-8 -*-
"""Stage widgets for the recurrences course (videos/recurrences/R0x): code with line highlights, and a recurrence
built piece by piece. CSS: w_recurrences.css (class prefix rc-)."""
import html as _html


def esc(s):
    return _html.escape(s, quote=True)


def code(pfx, lines, size=30, tags=None, warn=(), hidden=False):
    """pseudo code / Python, LTR. Ids: {pfx}-hl-<k> highlight behind line k (0-based), {pfx}-tg-<k> the tag of line k.
    tags: {k: html} short note shown at the right end of line k (hidden until shown); warn: line numbers whose highlight
    and tag are amber (a trap) instead of teal."""
    tags = tags or {}
    rows = []
    for k, t in enumerate(lines):
        w = " warn" if k in warn else ""
        tg = f'<span id="{pfx}-tg-{k}" class="rc-tag{w} h">{tags[k]}</span>' if k in tags else ""
        rows.append(f'<div class="rc-cl"><i id="{pfx}-hl-{k}" class="rc-clhl{w} h"></i><span>{esc(t)}</span>{tg}</div>')
    h = " h" if hidden else ""
    return f'<div id="{pfx}" class="rc-code{h}" style="font-size:{size}px">{"".join(rows)}</div>'


def eq(pfx, parts, size=50):
    """a formula in pieces, each revealed on its own: parts = [(key, tex, cls)], cls in '', 'p-a', 'p-b', 'p-f'.
    Ids: {pfx}-<key>. Every piece starts hidden."""
    spans = "".join(f'<span id="{pfx}-{k}" class="{c} h">${t}$</span>' for k, t, c in parts)
    return f'<div class="rc-eq" id="{pfx}" style="font-size:{size}px">{spans}</div>'


def lines_hl(pfx, ks):
    """ids of the highlights of lines ks"""
    return [f"{pfx}-hl-{k}" for k in ks]


def steps(pfx, lines, size=40, gap=14):
    """math lines revealed one by one (an unrolling, a chain of equalities). lines: [tex] -> ids {pfx}-<k>, all hidden.
    A line may be ('cls', tex) to tint it: cls in 'p-a', 'p-b', 'p-f' (same tints as eq)."""
    rows = []
    for k, t in enumerate(lines):
        cls, tex = t if isinstance(t, tuple) else ("", t)
        rows.append(f'<div id="{pfx}-{k}" class="rc-st {cls} h">${tex}$</div>')
    return f'<div class="rc-steps" id="{pfx}" style="font-size:{size}px;gap:{gap}px">{"".join(rows)}</div>'


def tree(pfx, rows, sums=None, w=640, sumw=330, rowh=104, font=27, boxh=50):
    r"""a recursion tree, level by level. rows[i] is either [(tex, parent_index)] (nodes of level i, parent = index of a
    node in row i-1, or None for no edge) or a string (a whole row written as one line of TeX, e.g. '\vdots').
    sums[i]: TeX of the level sum, drawn right of the tree. Ids: {pfx}-L<i> level i (nodes + edges up), {pfx}-s<i> its
    sum, {pfx}-n<i>-<j> a node (for a highlight class). Everything starts hidden."""
    sums = sums or {}
    W, H = w + sumw, rowh * len(rows)
    xs = []
    out = [f'<div class="rc-tree" id="{pfx}" style="width:{W}px;height:{H}px;font-size:{font}px">']
    for i, row in enumerate(rows):
        y = rowh * i + rowh / 2
        lay = [f'<div id="{pfx}-L{i}" class="rc-lv h">']
        if isinstance(row, str):
            xs.append([w / 2])
            lay.append(f'<div class="rc-row" style="left:0;width:{w}px;top:{y - boxh / 2:.0f}px;height:{boxh}px">${row}$</div>')
        else:
            n = len(row)
            px = [w * (j + 0.5) / n for j in range(n)]
            xs.append(px)
            edges = []
            for j, (tex, par) in enumerate(row):
                if par is not None and i > 0:
                    x0, y0 = xs[i - 1][par], y - rowh + boxh / 2
                    edges.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{px[j]:.0f}" y2="{y - boxh / 2:.0f}"/>')
            if edges:
                lay.append(f'<svg class="rc-edges" width="{w}" height="{H}" viewBox="0 0 {w} {H}">{"".join(edges)}</svg>')
            for j, (tex, par) in enumerate(row):
                cls = "rc-nd" if tex not in (r"\cdots", r"\ldots") else "rc-nd rc-dots"
                lay.append(f'<div id="{pfx}-n{i}-{j}" class="{cls}" style="left:{px[j]:.0f}px;top:{y - boxh / 2:.0f}px;'
                           f'height:{boxh}px">${tex}$</div>')
        lay.append("</div>")
        out += lay
        if i in sums:
            out.append(f'<div id="{pfx}-s{i}" class="rc-sum h" style="left:{w + 24}px;top:{y - boxh / 2:.0f}px;'
                       f'height:{boxh}px">${sums[i]}$</div>')
    out.append("</div>")
    return "".join(out)


def cases(pfx, rows, size=30, width=1000):
    """the master-theorem table (or any small table of cases): rows = [(head, cond, result)] in HTML ($TeX$ allowed),
    RTL. Ids: {pfx}-r<k> highlight behind row k (hidden), {pfx}-x<k> row k dimmed (hidden overlay)."""
    trs = []
    for k, (hd, cond, res) in enumerate(rows):
        trs.append(f'<tr><td class="rc-ch"><i id="{pfx}-r{k}" class="rc-rowhl h"></i><i id="{pfx}-x{k}" class="rc-rowx h"></i>'
                   f'<span>{hd}</span></td><td><span>{cond}</span></td><td><span>{res}</span></td></tr>')
    return f'<table class="rc-cases" id="{pfx}" style="font-size:{size}px;width:{width}px;--rcw:{width}px"><tbody>{"".join(trs)}</tbody></table>'
