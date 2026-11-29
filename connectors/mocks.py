"""Mock connector clients. Same method names as the live MCP tools they stand in for.

Each mock reads local synthetic fixtures from data/synthetic. No network calls,
no credentials. Read methods run freely. Write methods (create_issue,
send_mail) refuse to run unless the caller passes an approved review run.
See connectors/INTERFACES.md for the contract each live connector must meet.
"""
import csv
import json
import sqlite3
from pathlib import Path

from agents.common.review_gate import require_approval

DATA = Path(__file__).resolve().parent.parent / "data" / "synthetic"


def _load(name, data_dir):
    return json.loads((Path(data_dir) / name).read_text(encoding="utf8"))


class JiraMock:
    """Stands in for a Jira MCP connector (search issues, read issue, create issue)."""

    def __init__(self, data_dir=DATA):
        self.issues = _load("jira_issues.json", data_dir)
        self.created = []

    def search(self, component=None, segment=None, fix_version=None, text=None):
        out = []
        for i in self.issues:
            if component and i["component"] != component:
                continue
            if segment and segment not in i["segments"]:
                continue
            if fix_version and i["fix_version"] != fix_version:
                continue
            if text:
                blob = " ".join([i["summary"], *i["comments"], *i["labels"]]).lower()
                if text.lower() not in blob:
                    continue
            out.append(i)
        return out

    def get_issue(self, issue_key):
        return next((i for i in self.issues if i["key"] == issue_key), None)

    def create_issue(self, fields, review_run_dir):
        require_approval(review_run_dir, "Creating a Jira issue")
        new_key = f"DEMO-{900 + len(self.created)}"
        self.created.append({"key": new_key, **fields})
        return new_key


class ConfluenceMock:
    """Stands in for a Confluence MCP connector (search pages, read page)."""

    def __init__(self, data_dir=DATA):
        self.pages = _load("confluence_pages.json", data_dir)

    def search(self, text):
        t = text.lower()
        return [p for p in self.pages if t in p["title"].lower() or t in p["body"].lower()]


class M365Mock:
    """Stands in for a Microsoft 365 MCP connector (mail search, send mail)."""

    def __init__(self, data_dir=DATA):
        self.messages = _load("m365_messages.json", data_dir)
        self.outbox = []

    def search_mail(self, text):
        t = text.lower()
        return [m for m in self.messages if t in m["subject"].lower() or t in m["body"].lower()]

    def send_mail(self, to, subject, body, review_run_dir):
        require_approval(review_run_dir, "Sending mail")
        self.outbox.append({"to": to, "subject": subject, "body": body})
        return True


class WarehouseMock:
    """Stands in for a data warehouse MCP connector. Runs read-only SQL on an in-memory SQLite copy."""

    TABLES = {"weekly_tickets": "weekly_tickets.csv"}

    def __init__(self, data_dir=DATA):
        self.db = sqlite3.connect(":memory:")
        for table, fname in self.TABLES.items():
            with open(Path(data_dir) / fname, encoding="utf8") as f:
                rows = list(csv.DictReader(f))
            cols = list(rows[0].keys())
            self.db.execute(f"CREATE TABLE {table} ({', '.join(cols)})")
            marks = ", ".join("?" for _ in cols)
            self.db.executemany(f"INSERT INTO {table} VALUES ({marks})",
                                [tuple(_num(r[c]) for c in cols) for r in rows])

    def query(self, sql):
        if not sql.lstrip().lower().startswith("select"):
            raise PermissionError("The warehouse connector is read only. Only SELECT runs.")
        cur = self.db.execute(sql)
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]


def _num(v):
    try:
        return int(v)
    except ValueError:
        return v
