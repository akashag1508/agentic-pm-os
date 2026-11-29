"""Delivery adapters. Every adapter checks the review gate before it sends.

- FileAdapter: archives the HTML to out/archive/YYYY-MM-DD.html (no approval needed)
- SmtpAdapter: sends through any SMTP server; settings come from environment variables
  named in .env.example. Approval needed.
State (last window end, sent URLs) updates only after a send succeeds.
"""
import json
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

from agents.common.review_gate import require_approval


class FileAdapter:
    def __init__(self, archive_dir):
        self.dir = Path(archive_dir)

    def send(self, subject, html_body, text_body, date_str):
        self.dir.mkdir(parents=True, exist_ok=True)
        p = self.dir / f"{date_str}.html"
        p.write_text(html_body, encoding="utf8", newline="\n")
        return str(p)


class SmtpAdapter:
    def __init__(self, smtp_factory=smtplib.SMTP):
        self.factory = smtp_factory

    def send(self, subject, html_body, text_body, run_dir):
        require_approval(run_dir, "Sending the brief")
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = os.environ["SMTP_USER"]
        msg["To"] = os.environ["BRIEF_TO"]
        msg.attach(MIMEText(text_body, "plain", "utf8"))
        msg.attach(MIMEText(html_body, "html", "utf8"))
        with self.factory(os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "587"))) as s:
            s.starttls()
            s.login(os.environ["SMTP_USER"], os.environ["SMTP_APP_SECRET"])
            s.send_message(msg)
        return True


def update_state(state_dir, window_end, urls):
    d = Path(state_dir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "state.json").write_text(json.dumps({"last_end": window_end.isoformat()}), encoding="utf8", newline="\n")
    seen_path = d / "seen_urls.json"
    seen = json.loads(seen_path.read_text(encoding="utf8")) if seen_path.exists() else []
    seen_path.write_text(json.dumps(sorted(set(seen) | set(urls)), indent=1), encoding="utf8", newline="\n")
