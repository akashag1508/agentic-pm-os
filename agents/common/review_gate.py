"""Human review gate shared by every agent.

An agent never ships its own output. It writes a draft plus review.json with
status "pending_review" and the checks it ran. A person reads the draft and
approves it with:

    python -m agents.common.review_gate approve <run_dir> --reviewer "Your Name"

Only an approved run counts as final. Send, post or create steps check
is_approved() first and refuse to run otherwise.
"""
import argparse
import datetime as dt
import json
from pathlib import Path

PENDING = "pending_review"
APPROVED = "approved"


class NotApprovedError(RuntimeError):
    """Raised when a write action runs before a person approved the output."""


def open_review(run_dir, agent, outputs, checks, notes=None):
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "agent": agent,
        "status": PENDING,
        "created": dt.datetime.now().isoformat(timespec="seconds"),
        "outputs": [str(o) for o in outputs],
        "checks": checks,
        "notes": notes or [],
        "reviewer": None,
        "approved_at": None,
    }
    (run_dir / "review.json").write_text(json.dumps(record, indent=2), encoding="utf8", newline="\n")
    lines = [f"# Review needed: {agent}", "", "Status: pending review", "", "## Outputs", ""]
    lines += [f"- {o}" for o in record["outputs"]]
    lines += ["", "## Checks the agent ran", ""]
    lines += [f"- {c['name']}: {c['result']}" for c in checks]
    if record["notes"]:
        lines += ["", "## Notes for the reviewer", ""]
        lines += [f"- {n}" for n in record["notes"]]
    lines += ["", "## To approve", "", "Read every output, then run:", "",
              f"    python -m agents.common.review_gate approve {run_dir.as_posix()} --reviewer \"Your Name\"", ""]
    (run_dir / "REVIEW.md").write_text("\n".join(lines), encoding="utf8", newline="\n")
    return record


def approve(run_dir, reviewer, note=""):
    path = Path(run_dir) / "review.json"
    record = json.loads(path.read_text(encoding="utf8"))
    record["status"] = APPROVED
    record["reviewer"] = reviewer
    record["approved_at"] = dt.datetime.now().isoformat(timespec="seconds")
    if note:
        record["notes"].append(f"Reviewer note: {note}")
    path.write_text(json.dumps(record, indent=2), encoding="utf8", newline="\n")
    return record


def is_approved(run_dir):
    path = Path(run_dir) / "review.json"
    if not path.exists():
        return False
    return json.loads(path.read_text(encoding="utf8")).get("status") == APPROVED


def require_approval(run_dir, action):
    if not is_approved(run_dir):
        raise NotApprovedError(f"{action} needs a human approval first. See {Path(run_dir) / 'REVIEW.md'}")


def main(argv=None):
    p = argparse.ArgumentParser(description="Human review gate")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("approve")
    a.add_argument("run_dir")
    a.add_argument("--reviewer", required=True)
    a.add_argument("--note", default="")
    s = sub.add_parser("status")
    s.add_argument("run_dir")
    args = p.parse_args(argv)
    if args.cmd == "approve":
        rec = approve(args.run_dir, args.reviewer, args.note)
        print(f"Approved by {rec['reviewer']} at {rec['approved_at']}")
    else:
        print("approved" if is_approved(args.run_dir) else "pending review")


if __name__ == "__main__":
    main()
