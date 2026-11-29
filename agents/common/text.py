"""Small text helpers shared by agents: dash scan and fix, docx text reader."""
import re

EM = "—"
EN = "–"
ARROW = "→"
DASHES = (EM, EN)


def find_dashes(text):
    """Return (line_number, char) for every em or en dash."""
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        for ch in DASHES:
            if ch in line:
                hits.append((i, "em dash" if ch == EM else "en dash"))
    return hits


def fix_dashes(text):
    """Digit ranges become 'to'; other dashes become a comma."""
    text = re.sub(r"(\d)\s*[–—]\s*(\d)", r"\1 to \2", text)
    text = re.sub(r"\s*[–—]\s*", ", ", text)
    return text


def read_text(path):
    """Read .txt, .md or .docx as plain text, one paragraph per line."""
    path = str(path)
    if path.lower().endswith(".docx"):
        import docx  # python-docx

        d = docx.Document(path)
        lines = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                lines.append(" | ".join(c.text for c in row.cells))
        return "\n".join(lines)
    with open(path, encoding="utf8") as f:
        return f.read()
