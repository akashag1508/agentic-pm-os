"""Customer PRD writer. JSON content in, Word and Markdown out, with a lint that enforces the template.

    python -m agents.prd_writer build examples/inputs/prd_content.json --out out/prd
    python -m agents.prd_writer build spec.json --out out/prd --proceed-with-gaps

Rules (skills/prd-writer):
- Fixed section order; nothing added, dropped or renamed. Empty slots say "N/A".
- Mandatory inputs: originating ask, customer, geography, the problem with evidence.
  Missing ones stop the run with one list of questions, unless --proceed-with-gaps is set.
  Then each gap becomes "To be confirmed" plus an open question.
- Requirements are verb first, carry a milestone (M0, M1...) and at least one acceptance row.
- One placeholder wording: "To be confirmed". Never "TBD" or "Not specified".
- Timeline keeps the standard sentence unless engineering committed dates.
- Open questions have exactly one owner group; resolved rows carry an answer.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from agents.common.review_gate import open_review
from agents.writing_linter.lint import lint_text

SECTIONS = ["1. Overview", "1.1 Goals", "2. Requirements", "2.1 Key Requirements", "2.2 Configurations",
            "2.3 User Roles and Permissions", "3. Acceptance Criteria", "3.1 UX Mockups", "3.2 In Scope",
            "3.3 Out of Scope", "4. Legal and Data Privacy", "5. Known Risks",
            "6. Success Criteria and Key Metrics", "7. Timeline", "8. Change Management", "9. Open Questions",
            "10. Appendix"]
MANDATORY = {"originating_ask": "What customer ask or brief does this come from (name and date)?",
             "customer": "Which customer, plan or segment is in scope?",
             "geography": "Which geographies are in scope?",
             "problem_evidence": "What evidence shows the problem (a number, an audit, an escalation)?"}
VERBS = {"add", "enable", "create", "suppress", "expose", "show", "send", "allow", "support", "display", "log",
         "notify", "provide", "update", "remove", "block", "store", "let", "flag", "route", "detect",
         "generate", "export", "restrict", "require", "limit", "keep", "record", "prevent", "reduce", "improve"}
OWNERS = {"Customer", "Engineering", "Product"}
STANDARD_TIMELINE = ("Delivery dates will be added here once the customer has reviewed this PRD "
                     "and engineering has sized the work.")
TBC = "To be confirmed"


class GapsFound(ValueError):
    pass


def fill_gaps(c, proceed):
    missing = [k for k in MANDATORY if not c.get(k)]
    if missing and not proceed:
        raise GapsFound("Missing inputs. Please answer:\n" + "\n".join(f"- {MANDATORY[k]}" for k in missing))
    for k in missing:
        c[k] = TBC
        c.setdefault("open_questions", []).append(
            {"question": MANDATORY[k], "answer": "", "status": "Open", "open_with": "Product"})
    return missing


def acceptance_rows(c):
    if c.get("acceptance_tests"):
        return c["acceptance_tests"]
    rows = []
    for n, r in enumerate(c["requirements"], 1):
        rows += [{"req": str(n), "criterion": a, "result": "", "notes": ""}
                 for a in r["acceptance_criteria"] if not a.startswith("Note:")]
    return rows


def lint(c, md):
    issues = []
    for n, r in enumerate(c["requirements"], 1):
        first = r["requirement"].split()[0].lower()
        if first not in VERBS:
            issues.append(f"Requirement {n} should start with a verb (got '{first}')")
        if not re.fullmatch(r"M\d", r.get("milestone", "")):
            issues.append(f"Requirement {n} needs a milestone like M0")
    reqs_with_rows = {x for row in acceptance_rows(c) for x in re.split(r",\s*", row["req"])}
    for n in range(1, len(c["requirements"]) + 1):
        if str(n) not in reqs_with_rows:
            issues.append(f"Requirement {n} has no acceptance criteria row")
    for q in c.get("open_questions", []):
        if q.get("open_with") not in OWNERS:
            issues.append(f"Open question owner must be one of {sorted(OWNERS)}: {q['question'][:40]}")
        if q.get("status") == "Resolved" and not q.get("answer"):
            issues.append(f"Resolved question needs an answer: {q['question'][:40]}")
    if re.search(r"\bTBD\b|Not specified", md):
        issues.append("Use 'To be confirmed' as the only placeholder")
    for s in SECTIONS:
        if f"## {s}" not in md and f"### {s}" not in md:
            issues.append(f"Section missing: {s}")
    for n, rule, msg, _ in lint_text(md):
        if rule in ("dash", "checkbox", "phrase", "opening"):
            issues.append(f"line {n}: {rule}, {msg}")
    return issues


def _table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    return out


def _blocks(v):
    if not v:
        return ["N/A"]
    return v if isinstance(v, list) else [v]


def to_markdown(c):
    L = [f"# {c['title']}", "", f"Version {c.get('version', '1.0')}. Draft for human review.", "",
         "## 1. Overview", "", "### 1.1 Goals", ""]
    L += [f"**Background:** {c['background']} Originating ask: {c['originating_ask']}. Evidence: {c['problem_evidence']}", "",
          "**Goals:**"] + [f"- {g}" for g in c["goals"]] + ["", f"**Business impact:** {c['business_impact']}", ""]
    L += ["## 2. Requirements", "", "### 2.1 Key Requirements", ""]
    L += _table(["#", "Requirement", "Acceptance Criteria", "Milestone"],
                [[n, r["requirement"], "; ".join(r["acceptance_criteria"]), r["milestone"]]
                 for n, r in enumerate(c["requirements"], 1)])
    L += ["", "### 2.2 Configurations", ""]
    cfg = c.get("configurations")
    L += _table(["Name", "Type", "Default", "Who can change"], [[x["name"], x["type"], x["default"], x["who_can_change"]]
                                                                for x in cfg]) if isinstance(cfg, list) and cfg else _blocks(cfg)
    L += ["", "### 2.3 User Roles and Permissions", ""]
    perm = c.get("permissions")
    L += _table(["Role", "None", "View", "Manage", "Notes"],
                [[p["role"], "X" if p["access"] == "none" else "", "X" if p["access"] == "view" else "",
                  "X" if p["access"] == "manage" else "", p.get("notes", "")] for p in perm]) \
        if isinstance(perm, list) and perm else _blocks(perm)
    L += ["", "## 3. Acceptance Criteria", ""]
    L += _table(["#", "Req", "Acceptance Criterion", "Result", "Notes"],
                [[n, r["req"], r["criterion"], r["result"] or "Pass / Fail", r["notes"]]
                 for n, r in enumerate(acceptance_rows(c), 1)])
    L += ["", "### 3.1 UX Mockups", ""] + _blocks(c.get("ux_mockups"))
    L += ["", "### 3.2 In Scope", ""] + _table(["Area", "Scope"], [["Customer", c["customer"]],
                                                                    ["Geography", c["geography"]]] + c.get("in_scope", []))
    L += ["", "### 3.3 Out of Scope", ""] + (_table(["Area", "Scope"], c["out_of_scope"]) if c.get("out_of_scope") else ["N/A"])
    L += ["", "## 4. Legal and Data Privacy", ""] + _blocks(c.get("legal_privacy"))
    L += ["", "## 5. Known Risks", ""] + ([f"- {r}" for r in c.get("known_risks", [])] or ["N/A"])
    L += ["", "## 6. Success Criteria and Key Metrics", "", "**Success Criteria**"]
    L += [f"- {s}" for s in c.get("success_criteria", [])] + ["", "**Key Metrics**"]
    L += [f"- {m}" for m in c.get("key_metrics", [])]
    L += ["", "## 7. Timeline", ""] + (c["timeline"] if c.get("timeline") else [STANDARD_TIMELINE])
    L += ["", "## 8. Change Management", "", c.get("change_management", "N/A, initial PRD")]
    L += ["", "## 9. Open Questions", ""]
    oq = c.get("open_questions", [])
    L += _table(["#", "Question", "Answer", "Status", "Open With"],
                [[n, q["question"], q["answer"], q["status"], q["open_with"]] for n, q in enumerate(oq, 1)]) if oq else ["N/A"]
    L += ["", "## 10. Appendix", ""] + ([f"- {a}" for a in c.get("appendix", [])] or ["N/A"])
    return "\n".join(L) + "\n"


def build(content_path, out_dir, proceed=False):
    c = json.loads(Path(content_path).read_text(encoding="utf8"))
    gaps = fill_gaps(c, proceed)
    md = to_markdown(c)
    issues = lint(c, md)
    if issues:
        raise ValueError("PRD lint failed:\n- " + "\n- ".join(issues))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    stem = re.sub(r"\W+", "_", c["title"]).strip("_") + f"_PRD_v{c.get('version', '1.0')}"
    (out / f"{stem}.md").write_text(md, encoding="utf8", newline="\n")
    from agents.common.docx_render import to_docx

    to_docx(md, out / f"{stem}.docx")
    open_review(out, "prd_writer", [f"{stem}.md", f"{stem}.docx"], [
        {"name": "Template sections", "result": f"all {len(SECTIONS)} present, in order"},
        {"name": "Requirements", "result": f"{len(c['requirements'])} verb first, each with a milestone and acceptance rows"},
        {"name": "Gaps", "result": f"{len(gaps)} logged as open questions" if gaps else "none"},
    ], notes=["Run a source recheck: every source item lands in the PRD or in Open Questions, and every PRD claim traces to the source."])
    return out, stem, gaps


def main(argv=None):
    p = argparse.ArgumentParser(description="Customer PRD writer")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("content")
    b.add_argument("--out", default="out/prd")
    b.add_argument("--proceed-with-gaps", action="store_true")
    a = p.parse_args(argv)
    try:
        out, stem, gaps = build(a.content, a.out, a.proceed_with_gaps)
    except (GapsFound, ValueError) as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    print(f"Built {out / stem}.docx and .md. Gaps logged: {len(gaps)}. Pending human review.")


if __name__ == "__main__":
    main()
