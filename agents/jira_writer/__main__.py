"""Jira ticket writer. Turns a short spec into a ticket an engineer can start on, in one of four modes.

    python -m agents.jira_writer draft examples/inputs/jira_feature_epic.json --out out/jira
    python -m agents.common.review_gate approve out/jira --reviewer "Your Name"
    python -m agents.jira_writer create out/jira        # mock Jira; refuses without approval

Modes (skills/jira-tickets): feature_epic, change, story, placeholder. Thin input
(no requirements) falls back to placeholder. Missing scope stops the run with a
question, because scope is never assumed.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from agents.common.review_gate import NotApprovedError, open_review
from agents.writing_linter.lint import lint_text
from connectors.mocks import JiraMock

MODES = ("feature_epic", "change", "story", "placeholder")


class MissingInput(ValueError):
    pass


def pick_mode(spec):
    if spec.get("mode") in MODES and (spec.get("requirements") or spec.get("proposed_changes") or spec["mode"] == "placeholder"):
        return spec["mode"]
    return "placeholder"


def _reqs(groups, italic):
    out = []
    for n, g in enumerate(groups, 1):
        label = f"_{g['group']}_" if italic else f"**{g['group']}:**"
        out.append(f"{n}. {label}")
        out += [f"    * {i}" for i in g["items"]]
    return out


def render(spec):
    if not spec.get("scope"):
        raise MissingInput("Customer Scope is missing. Ask: all customers, one customer, or one plan or segment?")
    mode = pick_mode(spec)
    title = f"{spec['area']} - {spec['title']}"
    scope = f"**Customer Scope:** {spec['scope']}"
    L = []
    if mode == "feature_epic":
        L += ["**Description:**", spec["description"], "", scope, "", "---", "", "**Requirements:**", ""]
        L += _reqs(spec["requirements"], italic=True)
        if spec.get("out_of_scope"):
            L += ["", "_Out of Scope (Deferred)_"] + [f"* {x}" for x in spec["out_of_scope"]]
        L += ["", "---", "", "**Acceptance Criteria:**", ""] + [f"* {x}" for x in spec["acceptance_criteria"]]
    elif mode == "change":
        L += ["### Summary", spec["description"], "", scope, "", "---", "", "### Current Behavior",
              spec.get("current_behavior", ""), "", "---", "", "### Proposed Changes", ""]
        for n, c in enumerate(spec["proposed_changes"], 1):
            L.append(f"{n}. **{c['change']}**")
            L += [f"   * {d}" for d in c.get("details", [])]
        L += ["", "---", "", "### Acceptance Criteria"] + [f"* {x}" for x in spec["acceptance_criteria"]]
    elif mode == "story":
        L += ["### Background", spec["background"], "", scope, "", "---", "", "### Objective", spec["objective"],
              "", "---", "", "### Requirements"]
        L += _reqs(spec["requirements"], italic=False)
        L += ["", "---", "", "### Acceptance Criteria"] + [f"* {x}" for x in spec["acceptance_criteria"]]
    else:
        L += ["**Description:**", spec.get("description", ""), "", scope]
        if spec.get("known_requirements"):
            L += ["", "**Known Requirements:**"] + [f"* {x}" for x in spec["known_requirements"]]
        if spec.get("open_questions"):
            L += ["", "**Open Questions:**"] + [f"* {x}" for x in spec["open_questions"]]
    if spec.get("links"):
        L += ["", "---", ""] + [f"**{lk['label']}:** {lk['target']}" for lk in spec["links"]]
    return mode, title, "\n".join(L)


def checks(mode, title, body, spec):
    problems = []
    if not re.match(r"^[^-]+ - \S", title):
        problems.append("Title must read '<Product Area> - <Feature or Change>'")
    if mode in ("feature_epic", "story"):
        if len(spec.get("acceptance_criteria", [])) < len(spec.get("requirements", [])):
            problems.append("Every requirement group needs at least one acceptance criterion")
    if mode == "placeholder" and re.search(r"Acceptance Criteria|Out of Scope", body):
        problems.append("Placeholder carries sections nobody supplied")
    for n, rule, msg, _ in lint_text(body):
        if rule != "repeat":
            problems.append(f"line {n}: {rule}, {msg}")
    return problems


def draft(spec_path, out_dir):
    spec = json.loads(Path(spec_path).read_text(encoding="utf8"))
    mode, title, body = render(spec)
    problems = checks(mode, title, body, spec)
    if problems:
        raise ValueError("Ticket checks failed:\n- " + "\n- ".join(problems))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "ticket.md").write_text(f"# `{title}`\n\nIssue type: {spec.get('issue_type', 'Story')}\n\n{body}\n", encoding="utf8", newline="\n")
    (out / "ticket.json").write_text(json.dumps({"title": title, "issue_type": spec.get("issue_type", "Story"),
                                                 "body": body, "mode": mode}, indent=1), encoding="utf8", newline="\n")
    open_review(out, "jira_writer", ["ticket.md"], [
        {"name": "Mode", "result": mode},
        {"name": "Scope stated", "result": "yes"},
        {"name": "Style checks", "result": "no dashes, no checkboxes, no negative openings, title format ok"},
    ], notes=["The ticket is created only after you approve it."])
    return out, mode, title


def create(out_dir):
    t = json.loads((Path(out_dir) / "ticket.json").read_text(encoding="utf8"))
    return JiraMock().create_issue({"summary": t["title"], "type": t["issue_type"], "body": t["body"]}, out_dir)


def main(argv=None):
    p = argparse.ArgumentParser(description="Jira ticket writer")
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("draft")
    d.add_argument("spec")
    d.add_argument("--out", default="out/jira")
    c = sub.add_parser("create")
    c.add_argument("out_dir")
    a = p.parse_args(argv)
    try:
        if a.cmd == "draft":
            out, mode, title = draft(a.spec, a.out)
            print(f"Drafted '{title}' as {mode}. Pending human review: {out / 'REVIEW.md'}")
        else:
            print(f"Created {create(a.out_dir)} in the mock Jira.")
    except (MissingInput, ValueError, NotApprovedError) as e:
        print(e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
