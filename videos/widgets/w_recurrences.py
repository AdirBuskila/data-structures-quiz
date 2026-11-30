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
