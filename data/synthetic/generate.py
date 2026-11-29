"""Seeded synthetic data for the mock connectors in this repo.

Run:  python data/synthetic/generate.py
Same seed, same files, every time. Nothing here comes from a real company,
customer or person. The product is a made up help desk app, and plan and team
names are placeholders.

Outputs (next to this file):
  weekly_tickets.csv     week x plan ticket counts for the mock warehouse connector
  jira_issues.json       work items for the mock Jira connector
  confluence_pages.json  design and research pages for the mock Confluence connector
  m365_messages.json     mail for the mock Microsoft 365 connector
"""
import csv
import json
import random
from pathlib import Path

SEED = 42
HERE = Path(__file__).parent

PLANS = ["Free", "Pro", "Business"]
WEEKS = ["2026-W40", "2026-W41", "2026-W42", "2026-W43"]


def build_weekly(rng):
    rows = []
    for plan in PLANS:
        for week in WEEKS:
            created = rng.randint(200, 900)
            resolved = created - rng.randint(0, 60)
            rows.append({"week": week, "plan": plan, "created": created, "resolved": resolved})
    return rows


JIRA = [
    {"key": "DEMO-101", "summary": "Bulk assign tickets to a team", "type": "Epic",
     "component": "Inbox", "segments": ["Pro", "Business"], "labels": ["handover"],
     "status": "In Progress", "due": "2026-12-01", "updated": "2026-11-20", "fix_version": "Release R1",
     "comments": ["Design review done. Limit of 200 tickets per action agreed."]},
    {"key": "DEMO-102", "summary": "Flag likely duplicate tickets", "type": "Story",
     "component": "Inbox", "segments": ["Pro"], "labels": ["duplicates"],
     "status": "Blocked", "due": "2026-11-15", "updated": "2026-11-02", "fix_version": "Release R1",
     "comments": ["Blocked: waiting on the labelled sample from the support operations team."]},
    {"key": "DEMO-103", "summary": "Saved replies search", "type": "Story",
     "component": "Composer", "segments": ["Free", "Pro", "Business"], "labels": ["search"],
     "status": "Done", "due": "2026-10-20", "updated": "2026-10-21", "fix_version": "Release R0",
     "comments": ["Shipped to all plans on 21 Oct."]},
    {"key": "DEMO-104", "summary": "Replace free text resolution reason with a dropdown", "type": "Story",
     "component": "Ticket Detail", "segments": ["Business"], "labels": ["reporting"],
     "status": "To Do", "due": "2027-02-15", "updated": "2026-11-18", "fix_version": "Release R2",
     "comments": []},
]

CONFLUENCE = [
    {"id": "PAGE-1", "title": "Bulk assignment design notes",
     "body": "Support leads move tickets in batches during shift handovers. Closed tickets must be skipped."},
    {"id": "PAGE-2", "title": "Duplicate ticket research summary",
     "body": "Follow up emails that open a new ticket are the main source of duplicates."},
]

M365 = [
    {"id": "MAIL-1", "subject": "Release R1 scope check",
     "body": "Bulk assignment and duplicate flags are both planned for Release R1. Please confirm the order."},
]


def main():
    rng = random.Random(SEED)
    weekly = build_weekly(rng)
    HERE.mkdir(parents=True, exist_ok=True)
    with open(HERE / "weekly_tickets.csv", "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(weekly[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(weekly)
    (HERE / "jira_issues.json").write_text(json.dumps(JIRA, indent=2), encoding="utf8", newline="\n")
    (HERE / "confluence_pages.json").write_text(json.dumps(CONFLUENCE, indent=2), encoding="utf8", newline="\n")
    (HERE / "m365_messages.json").write_text(json.dumps(M365, indent=2), encoding="utf8", newline="\n")
    print(f"Wrote {len(weekly)} weekly ticket rows and {len(JIRA)} work items (seed {SEED}).")


if __name__ == "__main__":
    main()
