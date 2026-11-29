"""Resume builder: build a house style Word resume from JSON, lint it, and score it against a JD keyword set.

    python -m agents.resume_builder build examples/inputs/resume_content.json --out out/resume
    python -m agents.resume_builder lint out/resume/Sample_Candidate_Senior_AI_PM.docx
    python -m agents.resume_builder score out/resume/Sample_Candidate_Senior_AI_PM.docx examples/inputs/keywords_ai_pm.json --original examples/inputs/resume_before.txt

The candidate supplies every fact. This agent never invents a number, title or outcome.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from agents.common.review_gate import open_review
from agents.common.text import read_text

WEAK_OPENERS = ["worked on", "responsible for", "helped", "supported", "handled", "participated", "wrote",
                "sent", "reviewed"]
SUMMARY_FILLER = ["strategic and outcomes-oriented", "passionate", "results-driven", "results driven"]


def score_text(text, kws):
    """Same method as the skill's score.py: weighted share of keyword regexes found."""
    t = re.sub(r"\s+", " ", text.lower())
    total = sum(w for _, _, w in kws)
    got, missing = 0, []
    for label, rx, w in kws:
        if re.search(rx, t):
            got += w
        else:
            missing.append(label)
    return round(100 * got / total), missing


def lint_text(text):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        s = line.strip().lstrip("•-* ").lower()
        if re.search("[–—→]", line):
            hits.append((n, "dash or arrow", "use 'to' or a comma"))
        for w in WEAK_OPENERS:
            if s.startswith(w + " ") or s == w:
                hits.append((n, f"weak opener '{w}'", "lead with the outcome verb (Launched, Cut, Improved, Scaled)"))
        for f in SUMMARY_FILLER:
            if f in s:
                hits.append((n, f"filler '{f}'", "replace the adjective with proof"))
        if re.search(r"^\s*[-*•]?\s*\[[ xX]\]\s|☐|☑", line):
            hits.append((n, "checkbox", "use a plain bullet"))
    return hits


def build_docx(v, path):
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt

    d = docx.Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(0.7))
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(10.5)
    st.paragraph_format.space_after = Pt(0)
    width = sec.page_width - sec.left_margin - sec.right_margin

    def para(text="", bold=False, italic=False, size=None, center=False):
        p = d.add_paragraph()
        if text:
            r = p.add_run(text)
            r.bold, r.italic = bold, italic
            if size:
                r.font.size = Pt(size)
        if center:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return p

    def heading(t):
        p = para(t.upper(), bold=True, size=11)
        p.paragraph_format.space_before = Pt(8)
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        for k, val in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "000000")):
            bottom.set(qn(k), val)
        pbdr.append(bottom)
        p._p.get_or_add_pPr().append(pbdr)

    def left_right(left, right, bold=False, italic=False):
        p = d.add_paragraph()
        p.paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)
        r = p.add_run(f"{left}\t{right}")
        r.bold, r.italic = bold, italic

    def bullet(t):
        d.add_paragraph(t, style="List Bullet")

    para(v["name"].upper(), bold=True, size=18, center=True)
    para(v["headline"], center=True)
    para("   •   ".join(v["contact"]), center=True)
    heading("Professional Summary")
    para(v["summary"])
    heading("Key Achievements")
    for h, items in v["key_achievements"]:
        para(h, bold=True)
        for t in items:
            bullet(t)
    heading("Skills")
    for label, line in v["skills"]:
        p = d.add_paragraph()
        p.add_run(f"{label}: ").bold = True
        p.add_run(line)
    heading("Professional Experience")
    for j in v["jobs"]:
        left_right(j["company"], j["dates"], bold=True)
        for role in j.get("roles", [j]):
            left_right(role["title"], role.get("place", ""), italic=True)
            if role.get("context"):
                para(role["context"])
            for b in role["bullets"]:
                bullet(b)
    heading("Projects")
    for pr in v.get("projects", []):
        para(pr["title"], bold=True)
        para(pr["description"])
        for b in pr["bullets"]:
            bullet(b)
    heading("Education")
    for e in v["education"]:
        left_right(e["school"], e["dates"], bold=True)
        para(e["detail"])
    if v.get("certifications"):
        heading("Certifications")
        para(v["certifications"])
    d.save(path)


def main(argv=None):
    p = argparse.ArgumentParser(description="Resume builder")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("content")
    b.add_argument("--out", default="out/resume")
    li = sub.add_parser("lint")
    li.add_argument("file")
    s = sub.add_parser("score")
    s.add_argument("file")
    s.add_argument("keywords")
    s.add_argument("--original")
    a = p.parse_args(argv)

    if a.cmd == "build":
        v = json.loads(Path(a.content).read_text(encoding="utf8"))
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        path = out / f"{v['file_name']}.docx"
        build_docx(v, path)
        hits = lint_text(read_text(path))
        open_review(out, "resume_builder", [path.name], [
            {"name": "Style lint", "result": f"{len(hits)} issues"},
        ], notes=["Render to PDF and confirm exactly 2 pages.", "Check every number traces to a source you supplied.",
                  "Clear customer names and internal figures for confidentiality before sending."])
        print(f"Built {path}. Lint issues: {len(hits)}. Pending human review.")
        return
    if a.cmd == "lint":
        hits = lint_text(read_text(a.file))
        for n, msg, fix in hits:
            print(f"{a.file}:{n}: {msg}. Suggest: {fix}")
        print(f"{len(hits)} issues")
        sys.exit(1 if hits else 0)
    kws = json.loads(Path(a.keywords).read_text(encoding="utf8"))
    new, miss = score_text(read_text(a.file), kws)
    print(f"Coverage: {new}%")
    print("Missing:", ", ".join(miss) or "none")
    if a.original:
        old, omiss = score_text(read_text(a.original), kws)
        print(f"Original: {old}%  (lift {new - old} points)")
        print("Original missing:", ", ".join(omiss) or "none")


if __name__ == "__main__":
    main()
