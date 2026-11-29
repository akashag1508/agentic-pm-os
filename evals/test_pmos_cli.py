"""Evals for the pmos command: private overlay, idea flow, feedback logging, sync script gate."""
import importlib.util
import json
from pathlib import Path

import pytest

import pmos.__main__ as cli

ROOT = Path(__file__).resolve().parents[1]


def test_list_and_unknown_agent(capsys):
    assert cli.main(["list"]) == 0
    out = capsys.readouterr().out
    assert "idea_advisor" in out and "idea-discovery-advisor" in out
    assert cli.main(["run", "nope"]) == 2


def test_idea_flow_uses_the_private_dir(tmp_path, monkeypatch):
    local = tmp_path / "pmos.local.json"
    local.write_text(json.dumps({"private_dir": str(tmp_path / "lab")}))
    monkeypatch.setattr(cli, "LOCAL", local)
    assert cli.main(["idea", "new", "My Test Idea"]) == 0
    card = tmp_path / "lab" / "ideas" / "my_test_idea.json"
    assert card.exists() and json.loads(card.read_text())["idea"] == "My Test Idea"
    assert cli.main(["idea", "new", "My Test Idea"]) == 1  # never overwrites a card
    # a filled card from the demo goes through eval and approve into the private ledger
    demo = ROOT / "examples" / "inputs" / "ideas" / "notes_to_tickets.json"
    assert cli.main(["idea", "eval", str(demo)]) == 0
    run_dir = next((tmp_path / "lab" / "runs").iterdir())
    assert (run_dir / "verdict_card.md").exists()
    assert cli.main(["idea", "approve", str(run_dir)]) == 0
    ledger = json.loads((tmp_path / "lab" / "ledger.json").read_text())
    assert ledger["entries"][-1]["verdict"] == "Go, gated"


def test_blank_card_fails_with_questions(tmp_path, capsys, monkeypatch):
    local = tmp_path / "pmos.local.json"
    local.write_text(json.dumps({"private_dir": str(tmp_path / "lab")}))
    monkeypatch.setattr(cli, "LOCAL", local)
    cli.main(["idea", "new", "Thin idea"])
    code = cli.main(["idea", "eval", str(tmp_path / "lab" / "ideas" / "thin_idea.json")])
    assert code == 1


def test_feedback_is_logged_in_the_skill(tmp_path, monkeypatch):
    skill = tmp_path / "skills" / "demo-skill"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("x")
    (skill / "feedback.md").write_text("| Date | Feedback | Status | Change | Files |\n|---|---|---|---|---|\n")
    monkeypatch.setattr(cli, "ROOT", tmp_path)
    assert cli.main(["feedback", "demo-skill", "Make verdicts shorter"]) == 0
    assert "| Make verdicts shorter | open |" in (skill / "feedback.md").read_text()
    assert cli.main(["feedback", "missing-skill", "x"]) == 1


def test_every_skill_has_a_feedback_log():
    for s in (ROOT / "skills").glob("*/SKILL.md"):
        assert (s.parent / "feedback.md").exists(), s.parent.name


def test_sync_gate_blocks_without_private_terms(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("sync", ROOT / ".claude" / "hooks" / "sync.py")
    sync = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sync)
    (tmp_path / "evals").mkdir()
    (tmp_path / "evals" / "sanitization_scan.py").write_text("")
    monkeypatch.setattr(sync, "ROOT", tmp_path)
    assert "private term list" in sync.public_gate()
