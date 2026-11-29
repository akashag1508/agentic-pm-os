"""Evals for the market brief: window logic, date checks, dedupe, the QA gate and an end to end dry run."""
import datetime as dt
import json

import pytest

from agents.market_brief import collect as C
from agents.market_brief import qa
from agents.market_brief.__main__ import deliver, run
from agents.market_brief.window import IST, covers_line, edition_for, window
from agents.common.review_gate import NotApprovedError, approve


def t(s):
    return dt.datetime.fromisoformat(s)


def test_monday_window_starts_previous_wednesday_0945_ist():
    start, end = window(t("2026-11-23T10:00+05:30"))
    assert start == t("2026-11-18T09:45+05:30") and edition_for(end) == "mon"


def test_wednesday_window_starts_this_monday_0945_ist():
    start, _ = window(t("2026-11-25T09:45:30+05:30"))
    assert start == t("2026-11-23T09:45+05:30")


def test_off_day_window_starts_at_most_recent_slot():
    start, _ = window(t("2026-11-27T12:00+05:30"))  # Friday
    assert start == t("2026-11-25T09:45+05:30")


def test_failed_previous_run_uses_state_so_no_gap():
    last_end = t("2026-11-16T09:46+05:30")  # the Wednesday run failed, state still holds Monday
    start, _ = window(t("2026-11-23T10:00+05:30"), last_end)
    assert start == last_end


def test_window_is_stable_across_a_utc_side_dst_change():
    # A cron written in UTC still lands on IST, which has no daylight saving.
    now_utc = dt.datetime(2026, 11, 2, 4, 15, tzinfo=dt.timezone.utc)  # Monday after the US DST change
    start, end = window(now_utc)
    assert end.astimezone(IST).strftime("%H:%M") == "09:45"
    assert start == t("2026-10-28T09:45+05:30")
    assert covers_line(start, end) == "Covers: Wed 28 Oct to Mon 02 Nov"


def item(raw_date, url="https://example.com/x", cadence="core", title="Title"):
    return {"title": title, "url": url, "raw_date": raw_date, "text": "Body 5 units.", "cadence": cadence,
            "source": "s", "source_name": "S", "domain": "industry", "kind": "newsletter"}


CORE = (t("2026-11-18T09:45+05:30"), t("2026-11-23T10:00+05:30"))
ROT = (t("2026-11-16T10:00+05:30"), t("2026-11-23T10:00+05:30"))


def test_date_from_feed_meta_tag_and_json_ld():
    kept, dropped = C.verify_dates([item("Fri, 20 Nov 2026 10:00:00 +0530")], CORE, ROT)
    assert kept[0]["date_from"] == "feed"
    assert C.date_from_page('<meta property="article:published_time" content="2026-11-21T09:00:00+05:30">') == t("2026-11-21T09:00+05:30")
    assert C.date_from_page('<script>{"datePublished": "2026-11-21T08:00:00+05:30"}</script>') == t("2026-11-21T08:00+05:30")


def test_missing_and_out_of_window_dates_are_dropped():
    kept, dropped = C.verify_dates([item("", url="https://example.com/industry/undated"),
                                    item("Mon, 02 Nov 2026 09:00:00 +0530")], CORE, ROT)
    assert kept == []
    assert {d["why"] for d in dropped} == {"no machine readable date", "outside window"}


def test_dedupe_same_story_and_tracking_params():
    a = {**item(""), "title": "Competitor A adds an AI reply assistant", "url": "https://example.com/a?utm_source=x&id=3"}
    b = {**item(""), "title": "Competitor A adds AI reply assistant", "url": "https://other.example.org/b"}
    c = {**item(""), "title": "Different story", "url": "https://example.com/a?id=3"}
    out, dropped = C.dedupe([a, b, c], set(), 0.85)
    assert len(out) == 1 and out[0]["url"] == "https://example.com/a?id=3" and len(dropped) == 2


def test_qa_fixes_dashes_and_removes_numbers_not_in_source():
    items = [{"id": "I1", "title": "Lab cuts prices", "text": "Prices fell 50 percent."}]
    sections = {"ai": [{"cite": ["I1"], "text": "Prices fell 50 percent — big news."},
                       {"cite": ["I1"], "text": "Prices fell 70 percent."},
                       {"cite": ["I9"], "text": "Unknown item."}]}
    rep = qa.check_sections(sections, items, {"ai": [1, 5]})
    assert rep["dashes_fixed"] == 1
    assert sections["ai"][0]["text"] == "Prices fell 50 percent, big news."
    assert len(sections["ai"]) == 1
    assert rep["removed_blocks"][0]["numbers_not_in_source"] == ["70"]
    assert rep["unknown_ids"] == ["I9"]


def test_qa_html_allowlist():
    assert qa.check_html('<p>ok <a href="https://example.com">x</a></p>')
    for bad in ['<p style="x">a</p>', "<span>a</span>", '<img src="x">', "<!-- c --><p>a</p>",
                '<a href="http://example.com">x</a>']:
        with pytest.raises(qa.QAError):
            qa.check_html(bad)


def test_end_to_end_dry_run_has_all_sections_and_passes_qa(tmp_path):
    out, title, checks = run(t("2026-11-23T10:00+05:30"), tmp_path / "run", tmp_path / "state")
    html_body = (out / "brief.html").read_text(encoding="utf8")
    assert qa.check_html(html_body)
    assert html_body.count("<h2>") == 13  # 12 content sections plus Sources; the covers line is section 0
    assert "Covers: Wed 18 Nov to Mon 23 Nov" in html_body
    assert "Not reachable this run" in html_body
    assert "undated" not in html_body and "old-story" not in html_body
    assert "utm_source" not in html_body
    for stage in ("plan", "collect", "verify", "classify", "write", "qa"):
        assert (out / "stages" / f"{stage}.json").exists()


def test_delivery_needs_approval_and_updates_state_after(tmp_path):
    out, _, _ = run(t("2026-11-23T10:00+05:30"), tmp_path / "run", tmp_path / "state")
    with pytest.raises(NotApprovedError):
        deliver(out)
    assert not (tmp_path / "state" / "state.json").exists()
    approve(out, "Reviewer")
    deliver(out)
    state = json.loads((tmp_path / "state" / "state.json").read_text())
    assert state["last_end"].startswith("2026-11-23T10:00")


def test_smtp_adapter_with_a_mock_server(tmp_path, monkeypatch):
    from agents.market_brief.deliver import SmtpAdapter

    sent = []

    class FakeSMTP:
        def __init__(self, host, port):
            self.host = host

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def starttls(self):
            pass

        def login(self, u, p):
            pass

        def send_message(self, m):
            sent.append(m["Subject"])

    for k, v in {"SMTP_HOST": "smtp.example.com", "SMTP_USER": "sender", "SMTP_APP_SECRET": "x", "BRIEF_TO": "reader"}.items():
        monkeypatch.setenv(k, v)
    out, title, _ = run(t("2026-11-23T10:00+05:30"), tmp_path / "run", tmp_path / "state")
    approve(out, "Reviewer")
    SmtpAdapter(FakeSMTP).send(title, "<p>x</p>", "x", out)
    assert sent == [title]
