# -*- coding: utf-8 -*-
"""Render the validation sheet (.docx) into a faithful HTML preview."""

import base64
import html
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "Fiche-Validation-JemaaNadine.docx"
OUT = ROOT / "docs" / "fiche-preview.html"

doc = Document(DOC)

CALLOUT_FILLS = {"DEEAF6": "#eaf3fb", "E2EFDA": "#e9f5e1"}


def emu_to_px(emu):
    return float(emu) / 914400.0 * 96.0


def image_data(run):
    blip = run._element.find(".//" + qn("a:blip"))
    if blip is None:
        return None
    rid = blip.get(qn("r:embed"))
    if not rid:
        return None
    part = doc.part.related_parts[rid]
    b64 = base64.b64encode(part.blob).decode("ascii")
    width = None
    ext = run._element.find(".//" + qn("wp:extent"))
    if ext is not None:
        width = emu_to_px(ext.get("cx"))
    return part.content_type, b64, width


def render_runs(paragraph):
    out = []
    for run in paragraph.runs:
        img = image_data(run)
        if img:
            ctype, b64, width = img
            wattr = f' style="width:{width:.0f}px"' if width else ""
            out.append(f'<img src="data:{ctype};base64,{b64}"{wattr} alt="">')
            continue
        text = html.escape(run.text).replace("\n", "<br>")
        if not text:
            continue
        styles = []
        color = getattr(run.font.color, "rgb", None)
        if color is not None:
            styles.append(f"color:#{color}")
        if run.bold:
            styles.append("font-weight:700")
        if run.italic:
            styles.append("font-style:italic")
        if run.font.size is not None:
            styles.append(f"font-size:{run.font.size.pt * 96 / 72:.1f}px")
        style = f' style="{";".join(styles)}"' if styles else ""
        out.append(f"<span{style}>{text}</span>")
    return "".join(out)


def cell_fill(cell):
    tc_pr = cell._tc.tcPr
    if tc_pr is None:
        return None
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        return None
    return (shd.get(qn("w:fill")) or "").upper() or None


def render_table(table):
    fills = {cell_fill(c) for row in table.rows for c in row.cells}
    if len(fills) == 1:
        fill = fills.pop()
        if fill in CALLOUT_FILLS:
            inner = "".join(render_block(p) for p in table.rows[0].cells[0].paragraphs)
            return f'<div class="callout" style="background:{CALLOUT_FILLS[fill]}">{inner}</div>'

    rows_html = []
    for r_index, row in enumerate(table.rows):
        tag = "th" if r_index == 0 else "td"
        cells = []
        for cell in row.cells:
            content = "".join(render_block(p) for p in cell.paragraphs)
            fill = cell_fill(cell)
            cls = ""
            if r_index == 0:
                cls = ' class="head"'
            elif fill == "DEEAF6":
                cls = ' class="soft"'
            cells.append(f"<{tag}{cls}>{content}</{tag}>")
        rows_html.append("<tr>" + "".join(cells) + "</tr>")
    return '<table class="grid">' + "".join(rows_html) + "</table>"


def render_block(paragraph):
    txt = render_runs(paragraph)
    if not txt:
        return ""
    style_name = paragraph.style.name if paragraph.style is not None else ""
    align = paragraph.alignment
    cls = []
    if style_name == "List Bullet":
        cls.append("li")
    if align == WD_ALIGN_PARAGRAPH.CENTER:
        cls.append("center")
    klass = f' class="{" ".join(cls)}"' if cls else ""
    if "li" in cls:
        return f"<div{klass}><span class='dot'>•</span>{txt}</div>"
    return f"<p{klass}>{txt}</p>"


def render_body():
    parts = []
    for child in doc.element.body.iterchildren():
        if child.tag == qn("w:p"):
            from docx.text.paragraph import Paragraph

            parts.append(render_block(Paragraph(child, doc)))
        elif child.tag == qn("w:tbl"):
            from docx.table import Table

            parts.append(render_table(Table(child, doc)))
    return "".join(parts)


CSS = """
* { box-sizing: border-box; }
body { margin:0; background:#eef1f5; font-family: Calibri, "Segoe UI", sans-serif; color:#1a1a1a; }
.topbar { position: sticky; top:0; z-index:5; display:flex; align-items:center; justify-content:space-between;
          gap:16px; padding: 10px 26px; background:#1f4e79; color:#fff;
          box-shadow: 0 2px 8px rgba(0,0,0,.18); }
.topbar strong { font-size: 14px; letter-spacing:.3px; }
.topbar a { display:inline-block; background:#fff; color:#1f4e79; text-decoration:none; font-weight:700;
            font-size: 13px; padding: 7px 14px; border-radius: 5px; white-space: nowrap; }
.topbar a:hover { background:#dbe9f6; }
.sheet { width: 21cm; min-height: 29.7cm; margin: 26px auto; background:#fff;
         padding: 1.6cm 1.8cm; box-shadow: 0 2px 18px rgba(0,0,0,.16); }
p, div.li { margin: 0 0 4px; line-height: 1.38; font-size: 14px; }
p.center { text-align:center; }
div.li { padding-left: 20px; text-indent: -14px; }
div.li .dot { color:#1f4e79; font-weight:700; margin-right:6px; }
img { max-width: 100%; display:inline-block; vertical-align:middle; }
table.grid { width:100%; border-collapse: collapse; margin: 6px 0 10px; }
table.grid th, table.grid td { border:1px solid #b9c4d0; padding: 5px 7px; vertical-align: top; }
table.grid th.head { background:#1f4e79; color:#fff; font-weight:700; text-align:left; }
table.grid th.head span { color:#fff !important; }
table.grid td.soft { background:#eaf3fb; }
table.grid p, table.grid div.li { font-size: 12.6px; margin-bottom:2px; }
.callout { border-radius:6px; padding: 9px 12px; margin: 8px 0 12px; border:1px solid rgba(31,78,121,.15); }
.callout p { font-size: 13.4px; line-height:1.45; }
@media print { .topbar { display:none; } body { background:#fff; } .sheet { box-shadow:none; margin:0; } }
"""

HTML = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<title>Fiche de validation — Jemaa Nadine</title>
<style>{CSS}</style></head>
<body>
<div class="topbar">
  <strong>Fiche de validation — Jemaa Nadine</strong>
  <a href="Fiche-Validation-JemaaNadine.docx" download>Télécharger le fichier Word (.docx)</a>
</div>
<div class="sheet">{render_body()}</div></body></html>"""

OUT.write_text(HTML, encoding="utf-8")
print(f"Preview written: {OUT} ({OUT.stat().st_size} bytes)")
