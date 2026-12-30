"""Pure-Python exporter converting the HCL Career Shaper P_170 report into HTML & editable DOCX."""

from __future__ import annotations

import html
import re
import shutil
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

BASE_DIR = Path(__file__).resolve().parent.parent
HCL_MD = BASE_DIR / "HCL_Career_Shaper_P170_Project_Report.md"
PROJECT_MD = BASE_DIR / "PROJECT_REPORT.md"
HCL_HTML = BASE_DIR / "HCL_Career_Shaper_P170_Project_Report.html"
HCL_DOCX = BASE_DIR / "HCL_Career_Shaper_P170_Project_Report.docx"
LEGACY_HTML = BASE_DIR / "P170_Detailed_Project_Report.html"
LEGACY_DOCX = BASE_DIR / "P170_Detailed_Project_Report.docx"

Block = tuple[str, object]


def _parse_blocks(md_text: str) -> list[Block]:
    lines = md_text.splitlines()
    blocks: list[Block] = []
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if re.match(r"^-{3,}$", s):
            blocks.append(("hr", None))
            i += 1
            continue
        if s.startswith("```"):
            lang = s[3:].strip()
            code_lns: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lns.append(lines[i])
                i += 1
            i += 1
            blocks.append(("code", (lang, "\n".join(code_lns))))
            continue
        if s.startswith("$$"):
            if s.endswith("$$") and len(s) > 4:
                blocks.append(("math", s[2:-2].strip()))
                i += 1
            else:
                m_lns = [s[2:]]
                i += 1
                while i < n and not lines[i].strip().endswith("$$"):
                    m_lns.append(lines[i])
                    i += 1
                if i < n:
                    m_lns.append(lines[i].strip()[:-2])
                    i += 1
                blocks.append(("math", " ".join(m_lns).strip()))
            continue
        if s.startswith(">"):
            q_lns = []
            while i < n and lines[i].strip().startswith(">"):
                q_lns.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            blocks.append(("quote", " ".join(q_lns)))
            continue
        mh = re.match(r"^(#{1,4})\s+(.*)$", s)
        if mh:
            blocks.append(("heading", (len(mh.group(1)), mh.group(2).strip())))
            i += 1
            continue
        if "|" in s and i + 1 < n and re.match(r"^\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1].strip()):
            rows = [[c.strip() for c in s.strip("|").split("|")]]
            i += 2
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            blocks.append(("table", rows))
            continue
        if re.match(r"^[-*]\s+", s):
            items: list[str] = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]).strip())
                i += 1
            blocks.append(("ul", items))
            continue
        if re.match(r"^\d+\.\s+", s):
            items = []
            while i < n:
                cur = lines[i].strip()
                if re.match(r"^\d+\.\s+", cur):
                    items.append(re.sub(r"^\d+\.\s+", "", cur).strip())
                    i += 1
                elif cur and items and not re.match(r"^(#{1,4}\s|```|\||-{3,}|>)", cur):
                    items[-1] += " " + cur
                    i += 1
                else:
                    break
            blocks.append(("ol", items))
            continue
        p_lns = [s]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if not nxt or nxt.startswith(("#", "```", "$$", "|", ">")) or re.match(r"^(-{3,}|[-*]\s|\d+\.\s)", nxt):
                break
            p_lns.append(nxt)
            i += 1
        blocks.append(("p", " ".join(p_lns)))
    return blocks


def _inline_html(text: str) -> str:
    ph: dict[str, str] = {}

    def stash(v: str) -> str:
        k = f"\x00P{len(ph)}\x00"
        ph[k] = v
        return k

    # Protect inline code first so $ inside code (e.g. `$45,000`) stays literal.
    text = re.sub(r"`([^`]+)`", lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"), text)
    # Protect currency amounts like $908,961.00 or $5,000 before math parsing.
    text = re.sub(r"\$\d[\d,]*(?:\.\d+)?", lambda m: stash(html.escape(m.group(0))), text)
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"\$([^$]+)\$", r'<span class="mi">\1</span>', text)
    text = re.sub(r"(https?://[^\s<)]+)", r'<a href="\1" target="_blank">\1</a>', text)
    for k, v in ph.items():
        text = text.replace(k, v)
    return text


def export_html_report(md_path: Path = HCL_MD, out_path: Path = HCL_HTML) -> Path:
    blocks = _parse_blocks(md_path.read_text(encoding="utf-8"))
    parts: list[str] = []
    chap_starts = ("Chapter ", "Appendix ", "Executive Abstract", "Certificate ", "Learner Declaration", "Acknowledgement", "Table of Contents", "List of Tables")
    for kind, payload in blocks:
        if kind == "hr":
            parts.append('<hr class="brk"/>')
        elif kind == "heading":
            lvl, txt = payload  # type: ignore[misc]
            cls = ' class="chap"' if lvl == 2 and any(txt.startswith(pref) for pref in chap_starts) else ""
            parts.append(f"<h{lvl}{cls}>{_inline_html(txt)}</h{lvl}>")
        elif kind == "quote":
            parts.append(f'<blockquote>{_inline_html(str(payload))}</blockquote>')
        elif kind == "p":
            parts.append(f"<p>{_inline_html(str(payload))}</p>")
        elif kind == "ul":
            parts.append("<ul>" + "".join(f"<li>{_inline_html(x)}</li>" for x in payload) + "</ul>")  # type: ignore[union-attr]
        elif kind == "ol":
            parts.append("<ol>" + "".join(f"<li>{_inline_html(x)}</li>" for x in payload) + "</ol>")  # type: ignore[union-attr]
        elif kind == "math":
            parts.append(f'<div class="math">{html.escape(str(payload))}</div>')
        elif kind == "code":
            lang, code = payload  # type: ignore[misc]
            parts.append(
                f'<div class="code"><div class="cl">{html.escape((lang or "code").upper())}</div>'
                f'<pre><code>{html.escape(code)}</code></pre></div>'
            )
        elif kind == "table":
            rows: list[list[str]] = payload  # type: ignore[assignment]
            th = "".join(f"<th>{_inline_html(c)}</th>" for c in rows[0])
            trs = "".join("<tr>" + "".join(f"<td>{_inline_html(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            parts.append(f"<table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>")

    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<title>HCLTech Career Shaper™ — P_170 Capstone Project Report</title>
<style>
  @page {{ size: A4; margin: 16mm 15mm 16mm 15mm; }}
  body {{ font-family: Georgia, "Times New Roman", serif; color: #1e293b; background: #f1f5f9; margin: 0; padding: 24px; line-height: 1.56; font-size: 10.5pt; }}
  .page {{ max-width: 920px; margin: 0 auto; background: #fff; padding: 42px 52px; border-radius: 10px; box-shadow: 0 4px 20px rgba(15,23,42,0.08); }}
  .banner {{ background: linear-gradient(120deg, #0f172a 0%, #1e3a8a 60%, #4f46e5 100%); color: #fff; padding: 12px 18px; border-radius: 8px; margin-bottom: 18px; font-family: -apple-system, Segoe UI, sans-serif; font-size: 9pt; display: flex; justify-content: space-between; align-items: center; }}
  h1 {{ font-family: -apple-system, Segoe UI, sans-serif; color: #0f172a; font-size: 21pt; border-bottom: 3px solid #1e3a8a; padding-bottom: 8px; margin-top: 0; }}
  h2 {{ font-family: -apple-system, Segoe UI, sans-serif; color: #1e3a8a; font-size: 14.5pt; border-bottom: 1.5px solid #cbd5e1; padding-bottom: 4px; margin-top: 26px; }}
  h3 {{ font-family: -apple-system, Segoe UI, sans-serif; color: #0f172a; font-size: 11.2pt; margin-top: 16px; margin-bottom: 5px; }}
  h4 {{ font-family: -apple-system, Segoe UI, sans-serif; color: #334155; font-size: 10pt; margin-top: 12px; }}
  p {{ margin: 7px 0; text-align: justify; }}
  ul, ol {{ margin: 5px 0 9px 22px; padding: 0; }}
  li {{ margin-bottom: 4px; }}
  blockquote {{ background: #eff6ff; border-left: 4px solid #1e3a8a; margin: 12px 0; padding: 10px 14px; color: #1e3a8a; font-style: italic; }}
  code {{ font-family: Menlo, Consolas, monospace; background: #f1f5f9; color: #0f172a; padding: 1px 4px; border-radius: 4px; font-size: 8.8pt; }}
  .code {{ margin: 11px 0; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; background: #0f172a; color: #e2e8f0; page-break-inside: avoid; }}
  .cl {{ background: #1e3a8a; color: #dbeafe; font-family: sans-serif; font-size: 7.2pt; font-weight: 700; padding: 3px 10px; letter-spacing: 0.06em; }}
  pre {{ margin: 0; padding: 10px 14px; overflow-x: auto; font-size: 8.2pt; line-height: 1.42; }}
  pre code {{ background: transparent; color: #e2e8f0; padding: 0; font-size: 8.2pt; }}
  .math {{ background: #f8fafc; border-left: 3.5px solid #4f46e5; padding: 8px 12px; font-style: italic; margin: 10px 0; font-size: 9.8pt; }}
  .mi {{ font-style: italic; font-family: "Cambria Math", Georgia, serif; }}
  table {{ width: 100%; border-collapse: collapse; margin: 11px 0 16px 0; font-family: -apple-system, Segoe UI, sans-serif; font-size: 8.5pt; page-break-inside: avoid; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 5.5px 7.5px; text-align: left; vertical-align: top; }}
  th {{ background: #1e3a8a; color: #fff; font-weight: 600; }}
  tr:nth-child(even) {{ background: #f8fafc; }}
  hr.brk {{ border: none; border-top: 1px solid #e2e8f0; margin: 18px 0; }}
  .print-tip {{ font-family: -apple-system, Segoe UI, sans-serif; font-size: 8.8pt; color: #1e40af; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 7px 12px; margin-bottom: 16px; text-align: center; }}
  @media print {{
    body {{ background: #fff; padding: 0; font-size: 9.6pt; }}
    .page {{ max-width: none; box-shadow: none; padding: 0; }}
    .print-tip, .banner {{ display: none; }}
    h2.chap {{ page-break-before: always; margin-top: 0; }}
    hr.brk {{ display: none; }}
  }}
</style></head><body><div class="page">
<div class="banner"><span><strong>HCLTech Career Shaper™</strong> &middot; Capstone Project Report</span><span>Project ID: <strong>P_170</strong> (Agentic AI)</span></div>
<div class="print-tip"><strong>Print / Save as PDF:</strong> Press <strong>Cmd + P</strong> (or Ctrl + P) &rarr; <strong>Save as PDF</strong> for a clean A4 submission PDF with automatic chapter page breaks.</div>
{"".join(parts)}
</div></body></html>"""
    out_path.write_text(doc, encoding="utf-8")
    return out_path


def _clean_math_preserve_currency(text: str) -> str:
    """Keep currency amounts like $908,961.00 intact while unwrapping short inline math $...$."""
    ph: dict[str, str] = {}

    def stash(m: re.Match[str]) -> str:
        k = f"\x00CUR{len(ph)}\x00"
        ph[k] = m.group(0)
        return k

    t = re.sub(r"\$\d[\d,]*(?:\.\d+)?", stash, text)
    t = t.replace("$$", "").replace("$", "")
    for k, v in ph.items():
        t = t.replace(k, v)
    return t


def _docx_runs(text: str, sz: int = 20, bold: bool = False, color: str = "1E293B") -> str:
    cleaned = _clean_math_preserve_currency(text)
    parts = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)").split(cleaned)
    out: list[str] = []
    for p in parts:
        if not p:
            continue
        b, it, font, c, txt = bold, False, "Calibri", color, p
        if p.startswith("**") and p.endswith("**") and len(p) > 4:
            b, txt = True, p[2:-2]
        elif p.startswith("`") and p.endswith("`") and len(p) > 2:
            font, c, txt = "Courier New", "0F172A", p[1:-1]
        elif p.startswith("*") and p.endswith("*") and len(p) > 2:
            it, txt = True, p[1:-1]
        rpr = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/><w:color w:val="{c}"/>'
        if b:
            rpr += "<w:b/>"
        if it:
            rpr += "<w:i/>"
        out.append(f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{xml_escape(txt)}</w:t></w:r>')
    return "".join(out)


def _docx_p(
    text: str,
    style: str = "Normal",
    sz: int = 20,
    bold: bool = False,
    color: str = "1E293B",
    indent: int = 0,
    shade: str | None = None,
    brk: bool = False,
    after: int = 85,
    before: int = 0,
) -> str:
    ppr = f'<w:pStyle w:val="{style}"/><w:spacing w:before="{before}" w:after="{after}"/>'
    if indent:
        ppr += f'<w:ind w:left="{indent}"/>'
    if shade:
        ppr += f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>'
    if brk:
        ppr += "<w:pageBreakBefore/>"
    return f"<w:p><w:pPr>{ppr}</w:pPr>{_docx_runs(text, sz=sz, bold=bold, color=color)}</w:p>"


def _docx_tbl(rows: list[list[str]]) -> str:
    cols = max(len(r) for r in rows)
    xml = [
        '<w:tbl><w:tblPr><w:tblW w:w="5000" w:type="pct"/><w:tblBorders>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders>'
        '<w:tblCellMar><w:top w:w="65" w:type="dxa"/><w:left w:w="90" w:type="dxa"/>'
        '<w:bottom w:w="65" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar></w:tblPr>'
    ]
    for r_i, row in enumerate(rows):
        padded = row + [""] * (cols - len(row))
        hdr = r_i == 0
        fill = "1E3A8A" if hdr else ("F8FAFC" if r_i % 2 == 0 else "FFFFFF")
        col = "FFFFFF" if hdr else "1E293B"
        xml.append("<w:tr>")
        for cell in padded:
            xml.append(
                f'<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>'
                f'{_docx_p(cell, sz=17, bold=hdr, color=col, after=15, before=15)}</w:tc>'
            )
        xml.append("</w:tr>")
    xml.append('</w:tbl><w:p><w:pPr><w:spacing w:after="90"/></w:pPr></w:p>')
    return "".join(xml)


def export_docx_report(md_path: Path = HCL_MD, out_path: Path = HCL_DOCX) -> Path:
    blocks = _parse_blocks(md_path.read_text(encoding="utf-8"))
    chap_starts = ("Chapter ", "Appendix ", "Executive Abstract", "Certificate ", "Learner Declaration", "Acknowledgement", "Table of Contents", "List of Tables")
    body: list[str] = []
    for kind, payload in blocks:
        if kind == "hr":
            continue
        elif kind == "heading":
            lvl, txt = payload  # type: ignore[misc]
            if lvl == 1:
                body.append(_docx_p(txt, "Heading1", sz=36, bold=True, color="0F172A", after=130))
            elif lvl == 2:
                brk = any(txt.startswith(pref) for pref in chap_starts)
                body.append(_docx_p(txt, "Heading2", sz=27, bold=True, color="1E3A8A", brk=brk, before=180, after=100))
            elif lvl == 3:
                body.append(_docx_p(txt, "Heading3", sz=22, bold=True, color="0F172A", before=120, after=65))
            else:
                body.append(_docx_p(txt, "Normal", sz=20, bold=True, color="334155", before=80, after=45))
        elif kind == "quote":
            body.append(_docx_p(str(payload), sz=19, indent=280, shade="EFF6FF", color="1E3A8A", after=90))
        elif kind == "p":
            body.append(_docx_p(str(payload), sz=19))
        elif kind == "ul":
            for x in payload:  # type: ignore[union-attr]
                body.append(_docx_p(f"•  {x}", sz=19, indent=320, after=50))
        elif kind == "ol":
            for idx, x in enumerate(payload, 1):  # type: ignore[arg-type]
                body.append(_docx_p(f"{idx}.  {x}", sz=19, indent=320, after=60))
        elif kind == "math":
            body.append(_docx_p(str(payload), sz=18, indent=300, shade="F1F5F9", after=70))
        elif kind == "code":
            lang, code = payload  # type: ignore[misc]
            body.append(_docx_p(f"[{(lang or 'code').upper()} BLOCK]", sz=15, bold=True, color="1E3A8A", shade="E0E7FF", after=20))
            for ln in str(code).splitlines():
                body.append(_docx_p(f"`{ln or ' '}`", sz=15, indent=160, shade="F8FAFC", after=0))
            body.append('<w:p><w:pPr><w:spacing w:after="80"/></w:pPr></w:p>')
        elif kind == "table":
            body.append(_docx_tbl(payload))  # type: ignore[arg-type]

    body.append('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080"/></w:sectPr>')

    ct = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""
    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""
    drels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""
    styles = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
  <w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:outlineLvl w:val="0"/></w:pPr></w:style>
  <w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:outlineLvl w:val="1"/></w:pPr></w:style>
  <w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:outlineLvl w:val="2"/></w:pPr></w:style>
</w:styles>"""
    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{''.join(body)}</w:body></w:document>"
    )

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", ct)
        zf.writestr("_rels/.rels", rels)
        zf.writestr("word/_rels/document.xml.rels", drels)
        zf.writestr("word/styles.xml", styles)
        zf.writestr("word/document.xml", doc_xml)
    return out_path


if __name__ == "__main__":
    if HCL_MD.exists():
        shutil.copyfile(HCL_MD, PROJECT_MD)
    h = export_html_report(HCL_MD, HCL_HTML)
    d = export_docx_report(HCL_MD, HCL_DOCX)
    shutil.copyfile(HCL_HTML, LEGACY_HTML)
    shutil.copyfile(HCL_DOCX, LEGACY_DOCX)
    print(f"Exported HCL HTML: {h} ({h.stat().st_size:,} bytes)")
    print(f"Exported HCL DOCX: {d} ({d.stat().st_size:,} bytes)")
    print(f"Synced PROJECT_REPORT.md, {LEGACY_HTML.name}, and {LEGACY_DOCX.name}")
