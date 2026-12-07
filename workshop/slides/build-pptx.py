#!/usr/bin/env python3
"""Build PowerPoint versions of the three session decks.

The HTML decks in this folder are the design authority; this script re-lays the same
copy into native, editable 16:9 PPTX slides (Arial + Consolas for portability), keeps
the speaker notes, and reports any overflow so the two stay in sync.

Usage:
    python3 build-pptx.py            # write export/pptx/session-{1,2,3}.pptx
    python3 build-pptx.py --check    # build in memory, report overflow only

Requires: python-pptx, lxml, Pillow (all optional dev deps; the decks themselves
need nothing). Edit copy in session-N.html, then re-run this script.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from lxml import html as LH
    from PIL import ImageFont
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.util import Inches, Pt
except ImportError as exc:  # dev-time only; the decks themselves need nothing
    raise SystemExit(
        "build-pptx.py needs python-pptx, lxml and Pillow:\n"
        "  python3 -m pip install python-pptx lxml Pillow\n"
        f"missing: {exc.name}"
    )

HERE = Path(__file__).resolve().parent
OUT = HERE / "export" / "pptx"

# ---------------------------------------------------------------- design tokens

PAPER = "F2EEE4"
PAPER2 = "FAF7EF"
INK = "131417"
INK2 = "26272C"
MUTED = "5B5C62"
LINE = "D5CDBC"
RULE = "B9AE98"
STRONG = "A89F8D"
DANGER = "B02A1D"

SESSIONS = {
    "s1": {"accent": "1746C7", "wash": "E3E8FA", "soft": "9FB0FF"},
    "s2": {"accent": "0B6A4F", "wash": "E0F0E9", "soft": "8FE0C2"},
    "s3": {"accent": "96420F", "wash": "F7E6D5", "soft": "FFC39A"},
}

FONT = "Arial"
MONO = "Consolas"

W, H = 13.333, 7.5
MX = 0.6
CW = W - 2 * MX
TAG_Y = 0.40
TOP_RULE_Y = 0.72
FOOT_RULE_Y = 6.90
CONTENT_Y = 1.52
CONTENT_MAX = 6.78

# type scale (pt) — mirrors the px scale of the HTML deck at 1600x900
S = {
    "h1": 56, "h2": 33, "lead": 16.5, "body": 15, "small": 12.5,
    "table": 13, "table_head": 9.5, "code": 12, "tag": 10.5, "foot": 9.5,
    "pull": 17, "opt_title": 14, "opt_sub": 12, "num": 10,
    "epigraph": 12, "agenda": 13,
}

LINE_SPACING = {"body": 1.26, "display": 1.0, "code": 1.32, "tight": 1.16}

_FONT_CACHE = {}


def _font(bold: bool, mono: bool):
    key = (bold, mono)
    if key not in _FONT_CACHE:
        if mono:
            names = ["Courier New Bold.ttf", "Courier New.ttf", "Menlo.ttc"]
        else:
            names = ["Arial Bold.ttf", "Arial.ttf", "Helvetica.ttc"]
        loaded = None
        for name in names:
            for base in ("/System/Library/Fonts/Supplemental/", "/System/Library/Fonts/", "/Library/Fonts/"):
                p = Path(base + name)
                if p.exists():
                    try:
                        loaded = ImageFont.truetype(str(p), 100)
                        break
                    except OSError:
                        continue
            if loaded:
                break
        if loaded is None:
            loaded = ImageFont.load_default()
        _FONT_CACHE[key] = loaded
    return _FONT_CACHE[key]


def text_width(text: str, size_pt: float, bold=False, mono=False) -> float:
    """Width in inches of a string at a given point size."""
    return _font(bold, mono).getlength(text) * size_pt / 100.0 / 72.0


def wrap_tokens(tokens, width_in: float, size_pt: float, ls: float):
    """Greedy wrap of (text, style) tokens; returns number of lines."""
    if not tokens:
        return 1
    limit = width_in - 0.06
    lines, cur = 1, 0.0
    for text, style in tokens:
        for word in re.split(r"(\s+)", text):
            if not word:
                continue
            w = text_width(word, size_pt, style.get("bold", False), style.get("mono", False))
            if word.isspace():
                cur += w
                continue
            if cur + w > limit and cur > 0:
                lines += 1
                cur = w
            else:
                cur += w
            while cur > limit and w > limit * 0.75:
                # a single unbreakable token longer than the line
                lines += 1
                cur = 0.0
    return lines


def block_height(tokens, width_in, size_pt, ls, pad_top=0.0, pad_bottom=0.0):
    n = wrap_tokens(tokens, width_in, size_pt, ls) if tokens else 1
    return n * size_pt * 1.22 * ls / 72.0 + pad_top + pad_bottom


# ---------------------------------------------------------------- DOM helpers

def cls(el) -> str:
    return " ".join((el.get("class") or "").split())


def has(el, name: str) -> bool:
    return name in cls(el).split()


def clean(text: str) -> str:
    if not text:
        return ""
    text = text.replace("\u00a0", " ")
    return re.sub(r"[ \t\r\n]+", " ", text)


def runs_of(el, base=None, muted_tags=()):
    """Flatten an element into [(text, style)] runs, keeping bold/mono/muted."""
    base = dict(base or {})
    out = []

    def walk(node, style):
        if node.text:
            out.append((clean_keep(node.text), style))
        for child in node:
            if not isinstance(child.tag, str):
                if child.tail:
                    out.append((clean_keep(child.tail), style))
                continue
            st = dict(style)
            c = cls(child)
            if child.tag in ("b", "strong"):
                st["bold"] = True
            elif child.tag == "code":
                st["mono"] = True
            elif child.tag in muted_tags:
                st["muted"] = True
            elif child.tag == "span" and ("muted" in c or "do" in c):
                st["muted"] = True
            if child.tag == "br":
                out.append(("\n", st))
            walk(child, st)
            if child.tail:
                out.append((clean_keep(child.tail), style))

    def clean_keep(t):
        t = t.replace("\u00a0", " ")
        return re.sub(r"[ \t\r\n]+", " ", t)

    walk(el, base)
    merged = []
    for text, style in out:
        if not text:
            continue
        if merged and merged[-1][1] == style:
            merged[-1] = (merged[-1][0] + text, style)
        else:
            merged.append((text, style))
    return merged


def tokens_of(runs):
    """Split runs into word/space tokens with style."""
    toks = []
    for text, style in runs:
        for part in re.split(r"(\s+)", text):
            if part:
                toks.append((part, style))
    return toks


def plain(runs) -> str:
    return clean("".join(t for t, _ in runs))


# ---------------------------------------------------------------- chrome

def add_rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75, shape=MSO_SHAPE.RECTANGLE):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.shadow.inherit = False
    if fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = RGBColor.from_string(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = RGBColor.from_string(line)
        shp.line.width = Pt(line_w)
    else:
        shp.line.fill.background()
    if shp.has_text_frame:
        shp.text_frame.text = ""
    return shp


def hairline(slide, x, y, w, color, weight=0.75):
    return add_rect(slide, x, y, w, 0.008, fill=color, line_w=weight)


def add_text(slide, x, y, w, h, tokens, size, color, *, bold=False, mono=False,
             align=PP_ALIGN.LEFT, ls=1.18, caps=False, spacing=0, anchor=MSO_ANCHOR.TOP,
             muted_color=MUTED, bold_color=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = ls
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    # merge adjacent runs with the same style so the .pptx stays editable
    merged = []
    for text, style in tokens:
        key = (style.get("bold", False), style.get("mono", False), style.get("muted", False))
        if merged and merged[-1][0] == key:
            merged[-1] = (key, merged[-1][1] + text)
        else:
            merged.append((key, text))
    for key, text in merged:
        for part in text.split("\n"):
            if part == "":
                continue
            r = p.add_run()
            r.text = part.upper() if caps else part
            f = r.font
            f.name = MONO if (mono or key[1]) else FONT
            f.size = Pt(size)
            f.bold = bold or key[0]
            if key[0] and bold_color:
                ink = bold_color
            elif key[2]:
                ink = muted_color
            else:
                ink = color
            f.color.rgb = RGBColor.from_string(ink)
            if spacing:
                f._rPr.set("spc", str(int(spacing)))
    return box


def chrome(slide, tag, folio, foot_left, foot_right, theme, rail_on=0):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor.from_string(theme["bg"])

    # crop marks
    cl = theme["strong"]
    hairline(slide, 0.17, 0.17, 0.18, cl)
    add_rect(slide, 0.17, 0.17, 0.008, 0.18, fill=cl)
    hairline(slide, W - 0.17 - 0.18, H - 0.17, 0.18, cl)
    add_rect(slide, W - 0.17 - 0.008, H - 0.17 - 0.18, 0.008, 0.18, fill=cl)

    add_text(slide, MX, TAG_Y, 8.6, 0.22, [(tag, {})], S["tag"], theme["tag"],
             bold=True, caps=True, spacing=110, ls=1.0)
    if rail_on:
        for i in range(3):
            x = 10.18 + i * 0.29
            add_rect(slide, x, 0.52, 0.22, 0.035,
                     fill=theme["accent_soft"] if i < rail_on else theme["rail_off"])
    add_text(slide, W - MX - 0.95, TAG_Y, 0.95, 0.22, [(folio, {})], S["tag"],
             theme["muted"], mono=True, align=PP_ALIGN.RIGHT, ls=1.0)

    hairline(slide, MX, TOP_RULE_Y, CW, theme["line"])
    hairline(slide, MX, FOOT_RULE_Y, CW, theme["line"])
    add_text(slide, MX, FOOT_RULE_Y + 0.06, CW * 0.55, 0.2, [(foot_left, {})], S["foot"],
             theme["muted"], caps=True, spacing=80, ls=1.0)
    add_text(slide, MX + CW * 0.55, FOOT_RULE_Y + 0.06, CW * 0.45, 0.2, [(foot_right, {})], S["foot"],
             theme["muted"], caps=True, spacing=80, ls=1.0, align=PP_ALIGN.RIGHT)


# ---------------------------------------------------------------- block renderers
# Each returns the height it consumed (inches). Drawing happens when slide is not None.

def block_h2(slide, blk, x, y, w, th):
    tokens = tokens_of(runs_of(blk))
    h = block_height(tokens, w, S["h2"], LINE_SPACING["display"])
    if slide is not None:
        add_text(slide, x, y, w, h, tokens, S["h2"], th["text"], bold=True,
                 ls=LINE_SPACING["display"])
    return h + 0.16


def block_lead(slide, blk, x, y, w, th):
    tokens = tokens_of(runs_of(blk))
    h = block_height(tokens, w, S["lead"], LINE_SPACING["body"])
    if slide is not None:
        add_text(slide, x, y, w, h, tokens, S["lead"], th["text2"], ls=LINE_SPACING["body"])
    return h + 0.16


def block_small(slide, blk, x, y, w, th):
    tokens = tokens_of(runs_of(blk))
    h = block_height(tokens, w, S["small"], LINE_SPACING["body"])
    if slide is not None:
        add_text(slide, x, y, w, h, tokens, S["small"], th["muted"], ls=LINE_SPACING["body"])
    return h + 0.10


def block_steps(slide, blk, x, y, w, th):
    rows = blk.xpath("./li")
    total = 0.0
    for i, li in enumerate(rows):
        num = plain(runs_of(li.xpath("./span")[0])) if li.xpath("./span") else f"{i+1:02d}"
        div = li.xpath("./div")[0] if li.xpath("./div") else li
        tokens = tokens_of(runs_of(div, muted_tags=("span",)))
        h = block_height(tokens, w - 0.52, S["body"], LINE_SPACING["body"], 0.10, 0.10)
        if slide is not None:
            hairline(slide, x, y + total, w, th["rule"])
            add_text(slide, x, y + total + 0.12, 0.42, 0.2, [(num, {})], S["num"],
                     th["accent"], mono=True, ls=1.0)
            add_text(slide, x + 0.52, y + total + 0.10, w - 0.52, h - 0.20, tokens,
                     S["body"], th["text"], ls=LINE_SPACING["body"], muted_color=th["muted"])
        total += h
    if slide is not None:
        hairline(slide, x, y + total, w, th["rule"])
    return total + 0.12


def block_bullets(slide, blk, x, y, w, th):
    rows = blk.xpath("./li")
    total = 0.0
    for li in rows:
        tokens = tokens_of(runs_of(li))
        h = block_height(tokens, w - 0.30, S["body"], LINE_SPACING["body"], 0.10, 0.10)
        if slide is not None:
            hairline(slide, x, y + total, w, th["rule"])
            add_rect(slide, x, y + total + 0.26, 0.09, 0.018, fill=th["accent"])
            add_text(slide, x + 0.30, y + total + 0.10, w - 0.30, h - 0.20, tokens,
                     S["body"], th["text"], ls=LINE_SPACING["body"])
        total += h
    if slide is not None:
        hairline(slide, x, y + total, w, th["rule"])
    return total + 0.14


def block_checklist(slide, blk, x, y, w, th):
    bare = "bare" in cls(blk)
    rows = blk.xpath("./li")
    total = 0.0
    for i, li in enumerate(rows):
        indent = 0.0 if bare else 0.46
        tokens = tokens_of(runs_of(li))
        h = block_height(tokens, w - indent, S["body"], LINE_SPACING["body"], 0.10, 0.10)
        if slide is not None:
            hairline(slide, x, y + total, w, th["rule"])
            if not bare:
                add_text(slide, x, y + total + 0.12, 0.4, 0.2, [(f"{i+1:02d}", {})], S["num"],
                         th["accent"], mono=True, ls=1.0)
            add_text(slide, x + indent, y + total + 0.10, w - indent, h - 0.20, tokens,
                     S["body"], th["text"], ls=LINE_SPACING["body"])
        total += h
    if slide is not None:
        hairline(slide, x, y + total, w, th["rule"])
    return total + 0.14


def block_table(slide, blk, x, y, w, th):
    heads = [runs_of(c) for c in blk.xpath(".//thead/tr/th")]
    rows = [[runs_of(c) for c in tr.xpath("./td")] for tr in blk.xpath(".//tbody/tr")]
    ncol = max([len(heads)] + [len(r) for r in rows])
    if ncol == 0:
        return 0
    if ncol == 3:
        fracs = [0.30, 0.36, 0.34]
    elif ncol == 4:
        fracs = [0.24, 0.26, 0.26, 0.24]
    else:
        fracs = [1.0 / ncol] * ncol
    widths = [w * f for f in fracs]
    xs = [x + sum(widths[:i]) for i in range(ncol)]

    total = 0.0
    if heads:
        hh = 0.0
        for i, hd in enumerate(heads):
            t = tokens_of(hd)
            hh = max(hh, block_height(t, widths[i] - 0.16, S["table_head"], 1.2, 0.0, 0.10))
        if slide is not None:
            for i, hd in enumerate(heads):
                add_text(slide, xs[i], y, widths[i] - 0.16, hh, tokens_of(hd), S["table_head"],
                         th["muted"], caps=True, spacing=80, ls=1.2)
        total += hh
    if slide is not None:
        hairline(slide, x, y + total, w, th["strong"])
    total += 0.06

    for row in rows:
        rh = 0.0
        for i, cell in enumerate(row[:ncol]):
            t = tokens_of(cell)
            rh = max(rh, block_height(t, widths[i] - 0.16, S["table"], LINE_SPACING["tight"], 0.10, 0.10))
        if slide is not None:
            for i, cell in enumerate(row[:ncol]):
                add_text(slide, xs[i], y + total + 0.10, widths[i] - 0.16, rh - 0.20,
                         tokens_of(cell), S["table"], th["text"], bold=(i == 0),
                         ls=LINE_SPACING["tight"])
        total += rh
        if slide is not None:
            hairline(slide, x, y + total, w, th["rule"])
    return total + 0.14


def code_lines(blk):
    text = blk.text_content()
    text = text.replace("\u00a0", " ")
    lines = [ln.rstrip() for ln in text.split("\n")]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def block_code(slide, blk, x, y, w, th):
    lines = code_lines(blk)
    size = S["code"]
    h = len(lines) * size * 1.38 / 72.0 + 0.34
    if slide is not None:
        add_rect(slide, x, y, w, h, fill=th["paper2"], line=th["line"])
        box = slide.shapes.add_textbox(Inches(x + 0.20), Inches(y + 0.16), Inches(w - 0.40), Inches(h - 0.30))
        tf = box.text_frame
        tf.word_wrap = False
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.line_spacing = 1.18
            p.space_before = Pt(0)
            p.space_after = Pt(0)
            r = p.add_run()
            r.text = line if line else " "
            r.font.name = MONO
            r.font.size = Pt(size)
            r.font.color.rgb = RGBColor.from_string(th["text"])
    return h + 0.18


def block_pull(slide, blk, x, y, w, th):
    tokens = tokens_of(runs_of(blk))
    inner_w = w - 0.44
    h = block_height(tokens, inner_w, S["pull"], 1.25) + 0.40
    if slide is not None:
        add_rect(slide, x, y, w, h, fill=th["pull_fill"], line=th["pull_line"])
        add_text(slide, x + 0.22, y + 0.18, inner_w, h - 0.34, tokens, S["pull"],
                 th["pull_text"], ls=1.25)
    return h + 0.16


def block_options(slide, blk, x, y, w, th):
    cards = blk.xpath("./div[contains(@class,'option')]")
    if not cards:
        return 0
    per_row = 3 if len(cards) == 3 else (2 if len(cards) == 4 else len(cards))
    gap = 0.14
    card_w = (w - gap * (per_row - 1)) / per_row
    letter_size, title_size, sub_size = S["num"], S["opt_title"], S["opt_sub"]

    measured = []
    for card in cards:
        letter = plain(runs_of(card.xpath("./span[@class='letter']")[0])) if card.xpath("./span[@class='letter']") else ""
        title_el = card.xpath("./b")
        title = plain(runs_of(title_el[0])) if title_el else ""
        sub_el = card.xpath("./span")
        sub = plain(runs_of(sub_el[-1])) if sub_el else ""
        th_ = block_height([(title, {})], card_w - 0.28, title_size, 1.2)
        sh_ = block_height([(sub, {})], card_w - 0.28, sub_size, 1.22) if sub else 0.0
        measured.append((letter, title, sub, th_, sh_))

    row_h = max(0.86, max(m[3] + m[4] + 0.58 for m in measured))
    total = 0.0
    for i, (letter, title, sub, th_, sh_) in enumerate(measured):
        cx = x + (i % per_row) * (card_w + gap)
        cy = y + (i // per_row) * (row_h + gap)
        if slide is not None:
            add_rect(slide, cx, cy, card_w, row_h, fill=th["card_fill"], line=th["card_line"])
            add_text(slide, cx + 0.14, cy + 0.12, card_w - 0.28, 0.18, [(letter, {})],
                     letter_size, th["accent_soft"], mono=True, spacing=80, ls=1.0)
            add_text(slide, cx + 0.14, cy + 0.34, card_w - 0.28, th_, [(title, {})],
                     title_size, th["text"], bold=True, ls=1.2)
            if sub:
                add_text(slide, cx + 0.14, cy + 0.34 + th_ + 0.04, card_w - 0.28, sh_,
                         [(sub, {})], sub_size, th["text2"], ls=1.22)
    rows = (len(cards) + per_row - 1) // per_row
    total = rows * row_h + (rows - 1) * gap
    return total + 0.16


def block_timer(slide, blk, x, y, w, th):
    secs = blk.get("data-seconds") or "60"
    label = f"Start {secs}s timer"
    pill_w = 1.95
    if slide is not None:
        add_rect(slide, x, y + 0.16, pill_w, 0.42, fill=th["accent_soft"], line=th["accent_soft"])
        add_text(slide, x + 0.16, y + 0.27, pill_w - 0.32, 0.22, [(label, {})], 10.5,
                 INK, bold=True, caps=True, spacing=90, ls=1.0)
    return 0.42 + 0.34


def block_thumbs(slide, blk, x, y, w, th):
    rows = blk.xpath("./div[contains(@class,'thumb-row')]")
    total = 0.0
    for row in rows:
        q = row.xpath("./span[contains(@class,'q')]")
        d = row.xpath("./span[contains(@class,'do')]")
        qt = tokens_of(runs_of(q[0])) if q else []
        label = plain(runs_of(d[0])) if d else ""
        h = block_height(qt, w - 1.35, S["body"], LINE_SPACING["body"], 0.12, 0.12)
        if slide is not None:
            hairline(slide, x, y + total, w, th["rule"])
            add_text(slide, x, y + total + 0.12, w - 1.35, h - 0.24, qt, S["body"],
                     th["text"], ls=LINE_SPACING["body"])
            add_text(slide, x + w - 1.20, y + total + 0.14, 1.20, 0.2, [(label, {})], S["num"],
                     th["muted"], mono=True, align=PP_ALIGN.RIGHT, ls=1.0)
        total += h
    if slide is not None:
        hairline(slide, x, y + total, w, th["rule"])
    return total + 0.14


def container_blocks(el):
    """A split/cols child is either a single block or a plain container of blocks."""
    if el.tag == "div" and not any(k in cls(el) for k in
                                   ("options", "split", "cols", "pull", "epigraph", "agenda", "thumb-rows")):
        return sub_blocks(el)
    if dispatch(el) in RENDERERS:
        return [el]
    return sub_blocks(el)


def block_arc(slide, blk, x, y, w, th):
    stages = blk.xpath("./div[contains(@class,'arc-stage')]")
    if not stages:
        return 0
    gap = 0.42
    cw = (w - gap * (len(stages) - 1)) / len(stages)
    ends = []
    for i, st in enumerate(stages):
        cx = x + i * (cw + gap)
        cy = y
        if slide is not None:
            hairline(slide, cx, cy, cw, th["strong"])
        cy += 0.16
        h3 = st.xpath("./h3")
        if h3:
            t = tokens_of(runs_of(h3[0]))
            h = block_height(t, cw, 19, 1.1)
            if slide is not None:
                add_text(slide, cx, cy, cw, h, t, 19, th["text"], bold=True, ls=1.1)
            cy += h + 0.04
        when = st.xpath("./span[contains(@class,'when')]")
        if when:
            t = tokens_of(runs_of(when[0]))
            if slide is not None:
                add_text(slide, cx, cy, cw, 0.18, t, 8.5, th["muted"], mono=True,
                         caps=True, spacing=90, ls=1.0)
            cy += 0.24
        q = st.xpath("./p[contains(@class,'q')]")
        if q:
            t = tokens_of(runs_of(q[0]))
            h = max(block_height(t, cw, 11.5, 1.35), 0.53)
            if slide is not None:
                add_text(slide, cx, cy, cw, h, t, 11.5, th["text2"], ls=1.35)
            cy += h + 0.12
        lst = st.xpath("./ol[contains(@class,'arc-concepts')]")
        if lst:
            for li in lst[0].xpath("./li"):
                num_el = li.xpath("./span[contains(@class,'c')]")
                num = plain(runs_of(num_el[0])) if num_el else ""
                name = clean("".join(li.itertext()))
                if num and name.startswith(num):
                    name = name[len(num):].strip()
                rh_raw = block_height([(name, {})], cw - 0.34, 11.5, 1.25)
                rh = rh_raw + 0.10
                if slide is not None:
                    hairline(slide, cx, cy, cw, th["rule"])
                    add_text(slide, cx, cy + 0.08, 0.28, 0.16, [(num, {})], 7.5,
                             th["muted"], mono=True, spacing=60, ls=1.0)
                    add_text(slide, cx + 0.30, cy + 0.07, cw - 0.32, rh - 0.14,
                             [(name, {})], 11.5, th["text"], ls=1.25)
                cy += rh
            if slide is not None:
                hairline(slide, cx, cy, cw, th["rule"])
            cy += 0.06
        buys = st.xpath("./p[contains(@class,'buys')]")
        if buys:
            t = tokens_of(runs_of(buys[0]))
            h = block_height(t, cw, 10.2, 1.35, 0.10, 0.0)
            if slide is not None:
                add_text(slide, cx, cy + 0.10, cw, h - 0.10, t, 10.2, th["muted"],
                         ls=1.35, bold_color=th["text"])
            cy += h
        ends.append(cy)
    return max(ends) - y + 0.08


def block_spine(slide, blk, x, y, w, th):
    t = tokens_of(runs_of(blk))
    h = block_height(t, w - 0.02, 15.6, 1.4)
    if slide is not None:
        hairline(slide, x, y, w, th["strong"])
        add_text(slide, x, y + 0.14, w, h, t, 15.6, th["text2"], ls=1.4)
    return h + 0.22


def block_split(slide, blk, x, y, w, th):
    left_el, right_el = blk[0], blk[1]
    gap = 0.42
    left_w = w * 0.55
    right_w = w - left_w - gap
    left_blocks = container_blocks(left_el)
    right_blocks = container_blocks(right_el)
    end_left = flow(None, left_blocks, x, y, left_w, th)
    end_right = flow(None, right_blocks, x + left_w + gap, y, right_w, th)
    if slide is not None:
        flow(slide, left_blocks, x, y, left_w, th)
        flow(slide, right_blocks, x + left_w + gap, y, right_w, th)
    return max(end_left, end_right) - y + 0.10


def block_cols(slide, blk, x, y, w, th):
    cols = [c for c in blk if isinstance(c.tag, str)]
    if not cols:
        return 0
    gap = 0.44
    cw = (w - gap * (len(cols) - 1)) / len(cols)
    ends = []
    for i, col in enumerate(cols):
        ends.append(flow(slide, container_blocks(col), x + i * (cw + gap), y, cw, th))
    return max(ends) - y + 0.10


def block_h3(slide, blk, x, y, w, th):
    tokens = tokens_of(runs_of(blk))
    h = block_height(tokens, w, 15, 1.2)
    if slide is not None:
        add_text(slide, x, y, w, h, tokens, 15, th["text"], bold=True, ls=1.2)
    return h + 0.10


def block_rule(slide, blk, x, y, w, th):
    if slide is not None:
        hairline(slide, x, y + 0.1, w, th["line"])
    return 0.24


def sub_blocks(el):
    """Children of a container become blocks; bare text becomes a 'small' block."""
    out = []
    for child in el:
        if isinstance(child.tag, str):
            out.append(child)
        elif clean(child.tail or ""):
            out.append(PseudoParagraph(clean(child.tail)))
    if not out and clean(el.text or ""):
        out.append(PseudoParagraph(clean(el.text)))
    return out


class PseudoParagraph:
    def __init__(self, text):
        self.text = text
        self.tag = "p"

    def xpath(self, *_a, **_k):
        return []


def dispatch(el):
    c = cls(el)
    if el.tag == "h1":
        return "h1"
    if el.tag == "h2":
        return "h2"
    if el.tag == "h3":
        return "h3"
    if el.tag == "table":
        return "table"
    if el.tag == "pre":
        return "code"
    if el.tag == "ul" and "bullets" in c:
        return "bullets"
    if el.tag == "ol" and "steps" in c:
        return "steps"
    if el.tag == "ol" and "checklist" in c:
        return "checklist"
    if el.tag == "ul" and "checklist" in c:
        return "checklist"
    if "thumb-rows" in c:
        return "thumbs"
    if "options" in c:
        return "options"
    if "arc" in c:
        return "arc"
    if "split" in c:
        return "split"
    if "cols" in c:
        return "cols"
    if "pull" in c:
        return "pull"
    if "epigraph" in c:
        return "epigraph"
    if "agenda" in c:
        return "agenda"
    if el.tag == "button" and "timer" in c:
        return "timer"
    if el.tag == "p":
        if "spine" in c:
            return "spine"
        if "ask" in c or "lead" in c:
            return "lead"
        return "small"
    if isinstance(el, PseudoParagraph):
        return "small"
    return "small"


RENDERERS = {
    "h2": block_h2, "h3": block_h3, "lead": block_lead, "small": block_small,
    "steps": block_steps, "bullets": block_bullets, "checklist": block_checklist,
    "table": block_table, "code": block_code, "pull": block_pull, "options": block_options,
    "timer": block_timer, "thumbs": block_thumbs, "split": block_split, "cols": block_cols,
    "arc": block_arc, "spine": block_spine, "rule": block_rule,
}


def flow(slide, blocks, x, y, w, th):
    for el in blocks:
        kind = dispatch(el)
        fn = RENDERERS.get(kind)
        if fn is None:
            continue
        y += fn(slide, el, x, y, w, th)
    return y


# ---------------------------------------------------------------- title slide

def title_slide(slide, content, th):
    kids = [c for c in content if isinstance(c.tag, str)]
    h1 = kids[0]
    lead = next((c for c in kids if has(c, "lead")), None)
    epi = next((c for c in kids if has(c, "epigraph")), None)
    agenda = next((c for c in kids if has(c, "agenda")), None)

    tokens = tokens_of(runs_of(h1))
    add_text(slide, MX, 1.86, CW, 0.95, tokens, S["h1"], th["text"], bold=True,
             ls=0.98)

    y = 2.92
    if lead is not None:
        lt = tokens_of(runs_of(lead))
        h = block_height(lt, CW * 0.82, S["lead"], LINE_SPACING["body"])
        add_text(slide, MX, y, CW * 0.82, h, lt, S["lead"], th["text2"], ls=LINE_SPACING["body"])
        y += h + 0.30

    if epi is not None:
        hairline(slide, MX, y, CW * 0.58, th["strong"])
        y += 0.10
        et = tokens_of(runs_of(epi))
        h = block_height(et, CW * 0.78, S["epigraph"], 1.2)
        add_text(slide, MX, y, CW * 0.78, h, et, S["epigraph"], th["muted"], ls=1.2)
        y += h + 0.34

    if agenda is not None:
        cols = agenda.xpath("./div")
        gap = 0.34
        cw = (CW - gap * (len(cols) - 1)) / max(len(cols), 1)
        for i, col in enumerate(cols):
            cx = MX + i * (cw + gap)
            hairline(slide, cx, y, cw, th["strong"])
            n_el = col.xpath("./span[@class='n']")
            num = plain(runs_of(n_el[0])) if n_el else f"{i+1:02d}"
            add_text(slide, cx, y + 0.12, 0.5, 0.2, [(num, {})], S["num"], th["accent"],
                     mono=True, spacing=80, ls=1.0)
            label = clean("".join(t for t, _ in runs_of(col)))
            label = clean(label[len(num):]) if label.startswith(num) else label
            add_text(slide, cx, y + 0.36, cw, 0.55, [(label, {})], S["agenda"], th["text"], ls=1.2)


# ---------------------------------------------------------------- per-slide build

def theme_for(kind, sess):
    dark = kind == "turn"
    accent = SESSIONS[sess]["accent"]
    soft = SESSIONS[sess]["soft"]
    if dark:
        return {
            "bg": INK, "text": PAPER, "text2": "D7D9DF", "muted": "A6A8B0",
            "line": "363942", "rule": "565B66", "strong": "6A6F7A",
            "accent": soft, "accent_soft": soft, "tag": soft,
            "rail_off": "363942", "paper2": "1D2027", "pull_fill": None,
            "pull_line": "565B66", "pull_text": "D7D9DF",
            "card_fill": "1D2027", "card_line": "646A78",
        }
    return {
        "bg": PAPER, "text": INK, "text2": INK2, "muted": MUTED,
        "line": LINE, "rule": RULE, "strong": STRONG,
        "accent": accent, "accent_soft": soft, "tag": accent,
        "rail_off": LINE, "paper2": PAPER2, "pull_fill": PAPER2,
        "pull_line": LINE, "pull_text": INK2,
        "card_fill": "FFFFFF", "card_line": LINE,
    }


def build_deck(path: Path, sess: str, check_only=False):
    doc = LH.parse(str(path)).getroot()
    secs = doc.xpath('//section[contains(concat(" ", normalize-space(@class), " "), " slide ")]')
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = path.stem.replace("-", " ").title()
    prs.core_properties.author = "AI-Ready Developers workshop kit"

    warnings = []
    for i, sec in enumerate(secs, 1):
        classes = cls(sec)
        kind = "title" if "slide--title" in classes else ("turn" if "slide--turn" in classes else "content")
        theme = theme_for("turn" if kind == "turn" else "content", sess)
        content = sec.xpath('.//div[contains(concat(" ", normalize-space(@class), " "), " content ")]')[0]
        tag_el = sec.xpath('.//header[contains(@class,"top")]//span[contains(@class,"tag")]')
        tag = plain(runs_of(tag_el[0])) if tag_el else ""
        rail = len(sec.xpath('.//header//span[contains(@class,"rail")]//i[contains(@class,"on")]'))
        foot_spans = [plain(runs_of(s)) for s in sec.xpath('.//footer[contains(@class,"foot")]//span')]
        foot_left = foot_spans[0] if foot_spans else ""
        foot_right = foot_spans[1] if len(foot_spans) > 1 else ""
        notes_el = sec.xpath('.//aside[contains(@class,"notes")]')
        notes = plain(runs_of(notes_el[0])) if notes_el else ""

        slide = prs.slides.add_slide(prs.slide_layouts[6])
        chrome(slide, tag, f"{i:02d} / {len(secs):02d}", foot_left, foot_right, theme, rail)

        if kind == "title":
            first = len(slide.shapes)
            title_slide(slide, content, theme)
            shapes = [slide.shapes[i] for i in range(first, len(slide.shapes))]
            if shapes:
                top = min(sh.top for sh in shapes)
                bottom = max(sh.top + sh.height for sh in shapes)
                dy = ((CONTENT_Y + CONTENT_MAX) / 2.0 - (top + bottom) / 2.0 / 914400) * 914400
                for sh in shapes:
                    sh.top = sh.top + int(dy)
        else:
            blocks = [c for c in content if isinstance(c.tag, str)]
            chrome_shapes = len(slide.shapes)
            end_y = flow(slide, blocks, MX, CONTENT_Y, CW, theme)
            if end_y > CONTENT_MAX:
                warnings.append(f"{path.name} slide {i:02d} ({tag or 'untitled'}): content ends at {end_y:.2f}in "
                                f"(limit {CONTENT_MAX:.2f})")
            # centre the vertical block for dark stops, like the HTML deck
            if kind == "turn" and end_y < CONTENT_MAX - 0.2:
                shift = ((CONTENT_MAX - CONTENT_Y) - (end_y - CONTENT_Y)) / 2.0
                for idx in range(chrome_shapes, len(slide.shapes)):
                    shp = slide.shapes[idx]
                    shp.top = shp.top + Inches(shift)

        if notes:
            slide.notes_slide.notes_text_frame.text = notes

    if not check_only:
        OUT.mkdir(parents=True, exist_ok=True)
        target = OUT / f"{path.stem}.pptx"
        prs.save(str(target))
        print(f"wrote {target.relative_to(HERE)}  ({len(secs)} slides)")
    return warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    warnings = []
    files = [("overture", "overture.html")] + [(f"session-{n}", f"session-{n}.html") for n in (1, 2, 3)]
    for stem, name in files:
        sess = "s1" if stem == "overture" else f"s{stem[-1]}"
        warnings += build_deck(HERE / name, sess, check_only=args.check)
    if warnings:
        print("\nOVERFLOW WARNINGS", file=sys.stderr)
        for w in warnings:
            print(" -", w, file=sys.stderr)
        raise SystemExit(1)
    print("layout ok: no overflow")


if __name__ == "__main__":
    main()
