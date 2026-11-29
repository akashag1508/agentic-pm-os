"""Markdown to Word renderer shared by the writer agents. Real tables, bold cells, bullets."""
import re


def to_docx(markdown_text, path):
    """Render simple Markdown (headings, tables, bullets, bold) to a Word file."""
    import docx
    from docx.shared import Pt

    d = docx.Document()
    d.styles["Normal"].font.name = "Calibri"
    d.styles["Normal"].font.size = Pt(10)
    lines = markdown_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("# "):
            d.add_heading(line[2:], level=0)
        elif line.startswith("## "):
            d.add_heading(line[3:], level=1)
        elif line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            rows = [r for r in block if not all(set(c) <= {"-"} for c in r)]
            t = d.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = "Table Grid"
            for r, row in enumerate(rows):
                for c, val in enumerate(row):
                    _rich(t.cell(r, c).paragraphs[0], val, bold_all=(r == 0))
            continue
        elif line.startswith("- "):
            _rich(d.add_paragraph(style="List Bullet"), line[2:])
        elif line.strip():
            _rich(d.add_paragraph(), line)
        i += 1
    d.save(path)


def _rich(par, text, bold_all=False):
    text = text.replace("\\*", "*")
    for k, part in enumerate(re.split(r"\*\*", text)):
        if part:
            run = par.add_run(part)
            run.bold = bold_all or (k % 2 == 1)
