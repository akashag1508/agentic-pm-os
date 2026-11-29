"""pmos: one command for every agent, the feedback loop and GitHub sync.

    python -m pmos list                          # every skill and agent
    python -m pmos run <agent> [args...]         # run any agent, same args as python -m agents.<agent>
    python -m pmos idea new "Idea name"          # blank idea card in your private idea lab
    python -m pmos idea eval <card.json>         # score it against your private ledger
    python -m pmos idea approve <run_dir>        # approve the verdict and add it to your ledger
    python -m pmos feedback <skill> "what to change"   # log feedback so it is never lost
    python -m pmos sync                          # privacy scan, tests, commit, push

Private data (founder context, real ledger, idea cards) lives outside this public repo, in the
folder named by pmos.local.json (gitignored):  {"private_dir": "C:/path/to/your/idea-lab"}
"""
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / "pmos.local.json"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))

AGENTS = {
    "market_brief": "Twice weekly market intelligence brief",
    "jira_writer": "Jira tickets in four modes",
    "prd_writer": "Customer PRD on a fixed template",
    "resume_builder": "Resume build, lint and keyword score",
    "writing_linter": "Writing standard checks for any text or docx",
    "model_check": "Spreadsheet model checks",
    "idea_advisor": "Idea Discovery Advisor verdicts and ledger",
}


def today():
    return dt.datetime.now(IST).strftime("%Y-%m-%d")


def private_dir():
    if LOCAL.exists():
        p = Path(json.loads(LOCAL.read_text(encoding="utf8"))["private_dir"])
        p.mkdir(parents=True, exist_ok=True)
        return p
    return None


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")[:60]


def blank_card(name):
    from agents.idea_advisor.engine import WEIGHTS

    return {
        "idea": name, "date": today(), "mode": "Quick Kill", "goal": "build",
        "segment": "", "job_story": "When [situation], [who] wants to [motivation], so they can [outcome].",
        "kill_test": [{"answer": "Unknown", "why": "", "tag": ""} for _ in range(10)],
        "hard_stops": [],
        "scores": {k: {"score": None, "rationale": "", "tag": ""} for k in WEIGHTS},
        "upside_ceiling": "", "evidence": [],
        "critical_question": "", "kill_condition": "", "strongest_case_against": "",
        "next_test": {"what": "", "pass_if": "", "by": "", "cost": ""},
        "assumptions": [],
    }


def run_agent(agent, args):
    return subprocess.call([sys.executable, "-m", f"agents.{agent}", *args], cwd=ROOT)


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd = a[0]
    if cmd == "list":
        print("Agents (python -m pmos run <agent> ...):")
        for k, v in AGENTS.items():
            print(f"  {k:18} {v}")
        print("Skills (skills/<name>/SKILL.md):")
        for s in sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")):
            print(f"  {s}")
        return 0
    if cmd == "run":
        if len(a) < 2 or a[1] not in AGENTS:
            print("Usage: python -m pmos run <agent> [args]. Agents: " + ", ".join(AGENTS))
            return 2
        return run_agent(a[1], a[2:])
    if cmd == "idea":
        sub = a[1] if len(a) > 1 else ""
        pdir = private_dir()
        base = pdir or ROOT / "out" / "idea_lab"
        ledger = base / "ledger.json"
        if sub == "new" and len(a) > 2:
            path = base / "ideas" / f"{slug(a[2])}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists():
                print(f"Already exists: {path}")
                return 1
            path.write_text(json.dumps(blank_card(a[2]), indent=1) + "\n", encoding="utf8", newline="\n")
            print(f"Blank card: {path}\nFill it (or ask Claude to), then: python -m pmos idea eval \"{path}\"")
            return 0
        if sub == "eval" and len(a) > 2:
            card = Path(a[2])
            out = base / "runs" / f"{today()}_{card.stem}"
            extra = ["--ledger", str(ledger)] if ledger.exists() else []
            return run_agent("idea_advisor", ["evaluate", str(card), *extra, "--out", str(out)])
        if sub == "approve" and len(a) > 2:
            from agents.common.review_gate import approve

            approve(a[2], "Owner")
            return run_agent("idea_advisor", ["ledger-append", a[2], "--ledger", str(ledger)])
        print('Usage: python -m pmos idea new "Name" | eval <card.json> | approve <run_dir>')
        return 2
    if cmd == "feedback" and len(a) > 2:
        f = ROOT / "skills" / a[1] / "feedback.md"
        if not f.exists():
            print(f"No skill named {a[1]}. Run: python -m pmos list")
            return 1
        text = " ".join(a[2:]).replace("|", "/")
        with open(f, "a", encoding="utf8", newline="\n") as fh:
            fh.write(f"| {today()} | {text} | open | | |\n")
        print(f"Logged in {f.relative_to(ROOT)}. Ask Claude to apply it; the change and the log sync to GitHub.")
        return 0
    if cmd == "sync":
        return subprocess.call([sys.executable, str(ROOT / ".claude" / "hooks" / "sync.py")], cwd=ROOT)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
