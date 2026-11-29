"""Run every agent once on synthetic data. Same output on every machine.

    python demo.py
"""
import subprocess
import sys

PY = sys.executable
STEPS = [
    ("Generate synthetic data", ["data/synthetic/generate.py"]),
    ("Generate market fixtures", ["data/synthetic/market_fixtures.py"]),
    ("Market brief", ["-m", "agents.market_brief", "--now", "2026-11-23T10:00+05:30", "--out", "out/market_brief",
                      "--state", "out/market_state"]),
    ("Jira ticket", ["-m", "agents.jira_writer", "draft", "examples/inputs/jira_feature_epic.json", "--out", "out/jira"]),
    ("PRD", ["-m", "agents.prd_writer", "build", "examples/inputs/prd_content.json", "--out", "out/prd"]),
    ("Resume build", ["-m", "agents.resume_builder", "build", "examples/inputs/resume_content.json", "--out", "out/resume"]),
    ("Resume score", ["-m", "agents.resume_builder", "score", "out/resume/Sample_Candidate_Senior_AI_PM.docx",
                      "examples/inputs/keywords_ai_pm.json", "--original", "examples/inputs/resume_before.txt"]),
    ("Idea advisor: Go, gated", ["-m", "agents.idea_advisor", "evaluate", "examples/inputs/ideas/notes_to_tickets.json",
                                 "--ledger", "examples/inputs/ideas/ledger.json", "--out", "out/idea_advisor/notes_to_tickets"]),
    ("Idea advisor: No-go", ["-m", "agents.idea_advisor", "evaluate", "examples/inputs/ideas/caption_writer.json",
                             "--ledger", "examples/inputs/ideas/ledger.json", "--out", "out/idea_advisor/caption_writer"]),
    ("Idea advisor: Park", ["-m", "agents.idea_advisor", "evaluate", "examples/inputs/ideas/board_deck.json",
                            "--ledger", "examples/inputs/ideas/ledger.json", "--out", "out/idea_advisor/board_deck"]),
    ("Sample model workbook", ["-m", "agents.model_check.sample_workbook", "out/sample_model.xlsx"]),
    ("Model check: errors", ["-m", "agents.model_check", "errors", "out/sample_model.xlsx"]),
    ("Model check: buried constants", ["-m", "agents.model_check", "literals", "out/sample_model.xlsx", "0.1"]),
    ("Writing linter: before text", ["-m", "agents.writing_linter", "examples/lint_before.md"]),
    ("Writing linter: after text", ["-m", "agents.writing_linter", "examples/lint_after.md"]),
]
EXPECTED_NONZERO = {"Writing linter: before text"}  # the before text is meant to fail


def main():
    failed = []
    for name, args in STEPS:
        print(f"\n=== {name} ===", flush=True)
        code = subprocess.run([PY, *args]).returncode
        if code and name not in EXPECTED_NONZERO:
            failed.append(name)
    print("\nAll outputs are in out/. Every agent stopped at its review gate (see REVIEW.md in each folder).")
    if failed:
        print("Failed steps: " + ", ".join(failed))
        sys.exit(1)


if __name__ == "__main__":
    main()
