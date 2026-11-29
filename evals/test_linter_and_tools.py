"""Evals for the writing linter, model_check, the review gate and the connector guardrails."""
import json

import pytest

from agents.common import review_gate
from agents.common.text import fix_dashes
from agents.model_check import model_check
from agents.model_check.sample_workbook import build
from agents.writing_linter.lint import lint_text
from connectors.mocks import JiraMock, M365Mock, WarehouseMock


def rules(text):
    return [(n, r) for n, r, _, _ in lint_text(text)]


def test_linter_flags_each_rule_with_line_numbers():
    text = "\n".join([
        "Clean opening line.",
        "We shipped it — fast.",
        "Ranges like 2 – 4 weeks.",
        "This is a game-changer for the team.",
        "There is no way to export data.",
        "- [ ] write tests",
        "Pick one option - the other is slower.",
    ])
    got = rules(text)
    assert (2, "dash") in got and (3, "dash") in got
    assert (4, "phrase") in got
    assert (5, "opening") in got
    assert (6, "checkbox") in got
    assert (7, "hyphen") in got
    assert not [g for g in got if g[0] == 1]


def test_linter_flags_repeated_words_in_a_short_block():
    got = rules("The report covers the report window and the report owner.")
    assert (1, "repeat") in got


def test_linter_allows_compound_words_lists_and_code():
    text = "- real-time updates and follow-up items\n\n```\na --> b — code is skipped\n```\n| a | b |\n|---|---|"
    assert rules(text) == []


def test_linter_does_not_flag_placeholders_like_x_percent():
    assert rules("Improved accuracy to [X]% on the set.") == []


def test_fix_dashes_turns_ranges_into_to():
    assert fix_dashes("Weeks 2–4") == "Weeks 2 to 4"
    assert fix_dashes("Fast — and safe") == "Fast, and safe"


def test_model_check_finds_errors_literals_and_diffs(tmp_path, capsys):
    book = build(tmp_path / "m.xlsx")
    model_check.errors(str(book))
    assert "1 formula errors" in capsys.readouterr().out
    model_check.literals(str(book), 0.1)
    assert "Results!B4" in capsys.readouterr().out
    model_check.snapshot(str(book), str(tmp_path / "a.json"))
    snap = json.loads((tmp_path / "a.json").read_text())
    snap["Inputs!B2"] = 13.0
    (tmp_path / "b.json").write_text(json.dumps(snap))
    model_check.diff(str(tmp_path / "a.json"), str(tmp_path / "b.json"))
    out = capsys.readouterr().out
    assert "Inputs!B2: 12 -> 13.0" in out and "1 cells differ" in out


def test_write_actions_need_approval(tmp_path):
    review_gate.open_review(tmp_path, "test", [], [])
    with pytest.raises(review_gate.NotApprovedError):
        JiraMock().create_issue({"summary": "x"}, tmp_path)
    with pytest.raises(review_gate.NotApprovedError):
        M365Mock().send_mail("a", "b", "c", tmp_path)
    review_gate.approve(tmp_path, "Reviewer")
    assert JiraMock().create_issue({"summary": "x"}, tmp_path).startswith("DEMO-")


def test_warehouse_connector_is_read_only():
    wh = WarehouseMock()
    assert wh.query("SELECT COUNT(*) AS n FROM weekly_tickets")[0]["n"] > 0
    with pytest.raises(PermissionError):
        wh.query("DELETE FROM weekly_tickets")
