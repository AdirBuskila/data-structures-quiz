# -*- coding: utf-8 -*-
"""Stage widgets for the hashing course (videos/hashing/H0x): a hash table as a row of slots (probe highlights,
collision marks, keys that appear over time, "deleted" markers, probe-number tags), chained lists that grow one
insertion at a time, and a small probe-sequence table. CSS: w_hashing.css (class prefix hs-).

Every id is derived from a prefix, so one scene can hold several tables (cuckoo: T1 and T2)."""
import html as _html

DEL = "DEL"                     # the "deleted" marker as a cell value (same name as sim.DELETED)


def esc(s):
    return _html.escape(str(s), quote=True)


def table(pfx, m, cells=None, init=None, tags=None, cw=80, label=None, hidden=False, cls=""):
    """A row of m slots, LTR, index under each slot.
    cells: {i: [k, ...]} keys that will appear in slot i during the scene (each hidden until shown);
    init:  {i: k} the key shown in slot i from the start (DEL = a "deleted" marker);
    tags:  {(i, name): html} small hidden labels above slot i (all tags of a slot share one spot).
    Ids: {pfx}-hl-<i> probe ring, {pfx}-x-<i> collision tint, {pfx}-ok-<i> placed tint, {pfx}-dim-<i> greyed out
    (never reached), {pfx}-v-<i>-<k> key k in slot i, {pfx}-t-<i>-<name> a tag, {pfx}-lab the label."""
    cells = {i: list(v) for i, v in (cells or {}).items()}
    init = dict(init or {})
    tags = dict(tags or {})
    for i, k in init.items():
        cells.setdefault(i, [])
        if k not in cells[i]:
            cells[i].insert(0, k)
    fs = round(cw * 0.42)
    out = []
    for i in range(m):
        vals = []
        for k in cells.get(i, []):
            shown = init.get(i) == k
            h = "" if shown else " h"
            if k == DEL:
                vals.append(f'<b id="{pfx}-v-{i}-{k}" class="hs-v hs-del{h}">נמחק</b>')
            else:
                vals.append(f'<b id="{pfx}-v-{i}-{k}" class="hs-v{h}">{esc(k)}</b>')
        tg = "".join(f'<span id="{pfx}-t-{i}-{n}" class="hs-tag h">{t}</span>'
                     for (j, n), t in tags.items() if j == i)
        out.append(f'<div class="hs-cell" style="width:{cw}px;height:{round(cw * 0.92)}px;font-size:{fs}px">'
                   f'<i id="{pfx}-dim-{i}" class="hs-dim h"></i><i id="{pfx}-x-{i}" class="hs-x h"></i>'
                   f'<i id="{pfx}-ok-{i}" class="hs-ok h"></i>{"".join(vals)}'
                   f'<i id="{pfx}-hl-{i}" class="hs-hl h"></i>'
                   f'<span class="hs-idx">{i}</span>{tg}</div>')
    lab = f'<span class="hs-lab" id="{pfx}-lab">{label}</span>' if label else ""
    h = " h" if hidden else ""
    return f'<div id="{pfx}" class="hs-table{h} {cls}">{lab}<div class="hs-row">{"".join(out)}</div></div>'


def open_trace(m, probe, keys, init=None):
    """insert keys in order into an open-addressing table (probe(k, i) -> cell). Returns (table, steps) with
    steps = [(k, [(i, cell, was_occupied)], final_cell_or_None)]; a key that finds no free cell in m probes -> None."""
    t = [None] * m
    for c, k in (init or {}).items():
        t[c] = k
    steps = []
    for k in keys:
        probes, fin = [], None
        for i in range(m):
            c = probe(k, i)
            occ = t[c] is not None and t[c] != DEL
            probes.append((i, c, occ))
            if not occ:
                t[c] = k
                fin = c
                break
        steps.append((k, probes, fin))
    return t, steps


def probe_tags(steps, n_from=0, fmt="i={}"):
    """tags for table(): one tag per first visit of a cell in the probe list of every step: (cell, '<n>i<i>')"""
    tags = {}
    for n, (k, probes, fin) in enumerate(steps, n_from):
        seen = set()
        for i, c, occ in probes:
            if c not in seen:
                tags[(c, f"{n}i{i}")] = fmt.format(i)
                seen.add(c)
    return tags


def probe_do(pfx, step, n, upto=None):
    """(show, clear) actions for step n of open_trace: rings on the probed cells, red on the occupied ones, the key
    in its final cell (green). upto: only the first `upto` probes (the key is placed only if its last probe is in)."""
    k, probes, fin = step
    ps = probes if upto is None else probes[:upto]
    seen, on = set(), []
    for i, c, occ in ps:
        if c in seen:
            continue
        seen.add(c)
        on += [f"{pfx}-hl-{c}", f"{pfx}-t-{c}-{n}i{i}"] + ([f"{pfx}-x-{c}"] if occ else [])
    if fin is not None and len(ps) == len(probes):
        on += [f"{pfx}-v-{fin}-{k}", f"{pfx}-ok-{fin}"]
    clear = [x for x in on if f"-v-" not in x]
    return [("show", x) for x in on], [("hide", x) for x in clear]


def chains(pfx, m, history, cw=64, hidden=False):
    """Chaining: one row per slot (index box, then the list from head to tail).
    history: {i: [list after 1st insert into i, after 2nd, ...]} (head first). Each version of a row is a layer of
    its own; version 0 (empty list) is shown from the start. Ids: {pfx}-c-<i>-<j> version j of row i,
    {pfx}-c-<i>-<j>-h-<p> highlight of node p (0 = head) in that version, {pfx}-r-<i> row highlight."""
    rows = []
    for i in range(m):
        vers = [[]] + list(history.get(i, []))
        layers = []
        for j, lst in enumerate(vers):
            nodes = []
            for p, k in enumerate(lst):
                nodes.append(f'<span class="hs-arrow">→</span><span class="hs-node" style="min-width:{cw}px">'
                             f'<i id="{pfx}-c-{i}-{j}-h-{p}" class="hs-nhl h"></i><b>{esc(k)}</b></span>')
            body = "".join(nodes) if nodes else '<span class="hs-null">∅</span>'
            h = "" if j == 0 else " h"
            layers.append(f'<div id="{pfx}-c-{i}-{j}" class="hs-layer{h}">{body}</div>')
        rows.append(f'<div class="hs-crow"><i id="{pfx}-r-{i}" class="hs-rhl h"></i>'
                    f'<span class="hs-cidx">{i}</span><div class="hs-layers">{"".join(layers)}</div></div>')
    h = " h" if hidden else ""
    return f'<div id="{pfx}" class="hs-chains{h}">{"".join(rows)}</div>'


def chain_history(m, h, keys):
    """versions of every list when keys are inserted at the head, in order: {i: [[...], [...]]}"""
    cur = {i: [] for i in range(m)}
    hist = {}
    for k in keys:
        c = h(k)
        cur[c] = [k] + cur[c]
        hist.setdefault(c, []).append(list(cur[c]))
    return hist


def seq(pfx, heads, rows, hidden=False):
    """A small LTR table: a header column (TeX labels) and one column per probe.
    heads: [label of row 0, label of row 1, ...]; rows: [[cell, cell, ...], ...] (same length).
    Ids: {pfx}-<r>-<j> the cell of row r, column j (hidden), {pfx}-k-<j> highlight of column j."""
    n = len(rows[0])
    trs = []
    for r, (hd, row) in enumerate(zip(heads, rows)):
        tds = "".join(f'<td><i id="{pfx}-k-{j}" class="hs-colhl h"></i><span id="{pfx}-{r}-{j}" class="h">{c}</span></td>'
                      if r == 0 else f'<td><span id="{pfx}-{r}-{j}" class="h">{c}</span></td>'
                      for j, c in enumerate(row))
        trs.append(f"<tr><th>{hd}</th>{tds}</tr>")
    h = " h" if hidden else ""
    return f'<table id="{pfx}" class="hs-seq{h}" dir="ltr">{"".join(trs)}</table>'


def seq_col(pfx, j, nrows):
    return [f"{pfx}-{r}-{j}" for r in range(nrows)]


def keys_strip(pfx, keys, hidden=False, label=""):
    """the key list to insert, as chips: {pfx}-k-<n> highlight of the n-th key (current), {pfx}-d-<n> done"""
    chips = "".join(f'<span class="hs-chip"><i id="{pfx}-d-{n}" class="hs-done h"></i>'
                    f'<i id="{pfx}-k-{n}" class="hs-cur h"></i><b>{esc(k)}</b></span>' for n, k in enumerate(keys))
    lab = f'<span class="hs-slab">{label}</span>' if label else ""
    h = " h" if hidden else ""
    return f'<div id="{pfx}" class="hs-strip{h}">{lab}{chips}</div>'
