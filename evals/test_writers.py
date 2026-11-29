"""Evals for the Jira writer, the PRD writer and the resume builder."""
import json
from pathlib import Path

import pytest

from agents.jira_writer.__main__ import MissingInput, draft, render
from agents.prd_writer.__main__ import GapsFound, build
from agents.resume_builder.__main__ import lint_text as resume_lint
from agents.resume_builder.__main__ import score_text

ROOT = Path(__file__).resolve().parents[1]


SPEC = json.loads((ROOT / "examples/inputs/jira_feature_epic.json").read_text(encoding="utf8"))


def test_jira_missing_scope_stops_with_a_question():
    s = dict(SPEC)
    s.pop("scope")
    with pytest.raises(MissingInput, match="Scope"):
        render(s)


def test_jira_thin_input_falls_back_to_placeholder():
    mode, title, body = render({"mode": "feature_epic", "area": "Area", "title": "Future idea",
                                "scope": "All customers", "description": "Home for future work."})
    assert mode == "placeholder" and "Acceptance Criteria" not in body


def test_jira_feature_epic_draft_passes_checks(tmp_path):
    out, mode, title = draft(ROOT / "examples/inputs/jira_feature_epic.json", tmp_path)
    body = (out / "ticket.md").read_text(encoding="utf8")
    assert mode == "feature_epic" and "**Customer Scope:**" in body and "—" not in body


def test_jira_dash_in_spec_fails_checks(tmp_path):
    s = dict(SPEC)
    s["description"] = SPEC["description"] + " Fast — and simple."
    p = tmp_path / "s.json"
    p.write_text(json.dumps(s))
    with pytest.raises(ValueError, match="dash"):
        draft(p, tmp_path / "o")


PRD = ROOT / "examples/inputs/prd_content.json"


def test_prd_builds_with_all_sections(tmp_path):
    out, stem, gaps = build(PRD, tmp_path)
    md = (out / f"{stem}.md").read_text(encoding="utf8")
    assert gaps == [] and "## 9. Open Questions" in md and (out / f"{stem}.docx").exists()
    assert "Delivery dates will be added" in md


def test_prd_missing_input_asks_then_logs_gap(tmp_path):
    c = json.loads(PRD.read_text())
    del c["geography"]
    p = tmp_path / "c.json"
    p.write_text(json.dumps(c))
    with pytest.raises(GapsFound, match="geographies"):
        build(p, tmp_path / "a")
    out, stem, gaps = build(p, tmp_path / "b", proceed=True)
    md = (out / f"{stem}.md").read_text(encoding="utf8")
    assert gaps == ["geography"] and "| Geography | To be confirmed |" in md


def test_prd_lint_catches_noun_first_requirement_and_bad_owner(tmp_path):
    c = json.loads(PRD.read_text())
    c["requirements"][0]["requirement"] = "Detection of duplicates"
    c["open_questions"][0]["open_with"] = "Someone"
    p = tmp_path / "c.json"
    p.write_text(json.dumps(c))
    with pytest.raises(ValueError) as e:
        build(p, tmp_path / "o")
    assert "verb" in str(e.value) and "owner" in str(e.value)


def test_resume_score_matches_skill_method():
    kws = [["LLMs", "llm", 2], ["roadmap", "roadmap", 1], ["SQL", "\\bsql\\b", 1]]
    pct, missing = score_text("Built an LLM roadmap", kws)
    assert pct == 75 and missing == ["SQL"]


def test_resume_lint_flags_weak_openers_and_filler():
    hits = resume_lint("- Responsible for roadmaps\nResults-driven leader\nLaunched X to 3 markets")
    assert [h[0] for h in hits] == [1, 2]
