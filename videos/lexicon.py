# -*- coding: utf-8 -*-
"""Pronunciation lexicon for the מבני נתונים videos: the shared machinery (tools/video/lexicon_base.py) plus the
subject's own terms. TeX is spoken token by token (TEX_TOKENS, longest first); a span with any token outside the table
is refused, and the script must give P(..., say=...) — the usual case for real formulas (fractions, logs with a
fraction inside, sums). Per-course additions go in videos/lex_<course>.py (WORDS, HOMOPHONES, TEX_TOKENS), merged below.
Latin letters in say= text are misread by the voice: write them in Hebrew letters (אֶן, טִי, אוֹ גדול).
Numbers: unlike the automata apps, a numeral like $10$ is a number here (keys, indices), never a word over {0,1}.
English terms that appear in subtitles (AVL, heapify, preorder, …) are respelled in WORDS so the voice says them
in Hebrew letters; add course-specific ones in lex_<course>.py.
"""
import re
from lexicon_base import *          # noqa: F401,F403
from lexicon_base import WORDS, SYMBOL, base_tex_say

# English terms in subtitles -> spoken form (plain string replacement, longest first, so the hyphenated forms win)
WORDS.update({
    "AVL": "אֵיי וִי אֶל",
    "heapify-down": "הִיפִּיפַיי דַּאוּן", "heapify-up": "הִיפִּיפַיי אַפּ", "heapify": "הִיפִּיפַיי",
    "build-max-heap": "בִּילְד מַקְס הִיפּ", "build-heap": "בִּילְד הִיפּ", "heapsort": "הִיפּ סוֹרְט",
    "Extract-Min": "אֶקְסְטְרַקְט מִין", "Extract-Max": "אֶקְסְטְרַקְט מַקְס", "ExtractMin": "אֶקְסְטְרַקְט מִין",
    "preorder": "פְּרִי אוֹרְדֶר", "inorder": "אִין אוֹרְדֶר", "postorder": "פּוֹסְט אוֹרְדֶר",
    "rehash": "רִי הָאשׁ", "mod": "מוֹד",
    "Θ": "תטא", "log": "לוג",
})

# meaning-flipping mishearings to flag in the STT report: {what the recognizer wrote: what was said}
HOMOPHONES = {"שלא": "שלו", "הקלה": "הכלה", "לו": "לא"}

TEX_TOKENS = {
    r"\infty": "אינסוף", r"\to": "שואף ל", r"\rightarrow": "שואף ל", r"\Rightarrow": "גורר", r"\iff": "אם ורק אם",
    r"\in": "שייך ל", r"\notin": "לא שייך ל", r"\ne": "שונה מ", r"\neq": "שונה מ",
    r"=": "שווה", r"<": "קטן מ", r">": "גדול מ", r"\le": "קטן או שווה ל", r"\leq": "קטן או שווה ל",
    r"\ge": "גדול או שווה ל", r"\geq": "גדול או שווה ל", r"\cdot": "כפול", r"\times": "כפול", r"+": "ועוד", r"-": "פחות",
    r",": ",", r"/": "חלקי", r"^2": "בריבוע", r"^3": "בשלישית", r"^4": "בחזקת ארבע",
    r"\alpha": "אלפא", r"\varepsilon": "אפסילון", r"\epsilon": "אפסילון",
    # complexity
    r"\Theta": "תטא", r"\Omega": "אומגה", "O": "אוֹ", r"\log_2": "לוג בבסיס שתיים", r"\log_3": "לוג בבסיס שלוש",
    r"\log_b": "לוג בבסיס בִּי", r"\log": "לוג", r"\sqrt": "שורש", r"\bmod": "מוֹד", r"\mod": "מוֹד",
    r"\lfloor": "הערך השלם של", r"\rfloor": "",
    # names: T(n), f(n), h(k), B(v), T_1, …
    "T": "טִי", "B": "בִּי", "N": "אֶן", "H": "אֵייץ'", "A": "אֵיי",
    "x": "אִקְס", "y": "וַואי", "z": "זֶד", "n": "אֶן", "k": "קֵיי", "m": "אֶם", "i": "אַיי", "j": "גֵ'יי", "d": "דִּי",
    "a": "אֵיי", "b": "בִּי", "c": "סִי", "f": "אֶף", "g": "גִ'י", "h": "אֵייץ'", "q": "קְיוּ", "p": "פִּי", "r": "אָר",
    "s": "אֶס", "t": "טִי", "v": "וִי", "u": "יוּ",
}
import importlib, pathlib
for _f in sorted(pathlib.Path(__file__).parent.glob("lex_*.py")):   # per-course additions: lex_avl.py, lex_heaps.py, …
    _m = importlib.import_module(_f.stem)
    WORDS.update(getattr(_m, "WORDS", {}))
    HOMOPHONES.update(getattr(_m, "HOMOPHONES", {}))
    TEX_TOKENS.update(getattr(_m, "TEX_TOKENS", {}))
for d, s in DIGIT.items():                       # noqa: F405
    TEX_TOKENS[d] = s
_TOK = sorted(TEX_TOKENS, key=len, reverse=True)


def _spell(t):
    """speak a TeX span token by token; None if a token is unknown"""
    t = t.replace(r"\,", " ").replace(r"\ ", " ").replace(r"\mathrm", "").replace(r"\text", "").replace(r"\left", "")
    t = t.replace(r"\right", "")
    out, i = [], 0
    while i < len(t):
        c = t[i]
        if c in " {}":
            i += 1
            continue
        m = re.match(r"_\{?(\d+)\}?", t[i:])
        if m:                                    # T_1, x_2: the index as a number word
            out.append(" ".join(DIGIT[d] for d in m.group(1)))   # noqa: F405
            i += m.end()
            continue
        if c == "(" and out:                     # T(n), f(n): "של"
            out.append("של")
            i += 1
            continue
        if c == ")":
            i += 1
            continue
        m = re.match(r"\d+(?:\.\d+)?", t[i:])
        if m and len(m.group(0)) > 1:            # 12, 0.9: as a number (the voice reads numerals well), not digit by digit
            out.append(m.group(0))
            i += m.end()
            continue
        hit = next((k for k in _TOK if t.startswith(k, i)), None)
        if hit is None:
            return None
        if TEX_TOKENS[hit]:
            out.append(TEX_TOKENS[hit])
        i += len(hit)
    s = " ".join(out).replace(" ,", ",")
    s = re.sub(r"(^|\s)([לבמ])\s+", r"\1\2", s)      # "שייך ל" + "אֶן": one word, not the letter's name
    return re.sub(r"\s+", " ", s).strip() or None


def tex_say(tex):
    t = tex.strip()
    if re.fullmatch(r"\d+", t):
        return t                                 # a key or an index: the number itself
    return _spell(t)
