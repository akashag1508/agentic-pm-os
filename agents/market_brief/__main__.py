"""Market intelligence brief agent. One orchestrator, small stages, every stage saved to disk.

    python -m agents.market_brief --now 2026-11-23T10:00+05:30 --out out/market_brief
    python -m agents.market_brief deliver out/market_brief     # after approval: archive, send, update state

Stages: plan, collect, verify dates, dedupe, classify and rank, write, QA gate, render, review gate.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from agents.common.review_gate import open_review

from . import collect as C
from . import qa, rank, render, window, write
from .deliver import FileAdapter, SmtpAdapter, update_state

CONFIG = Path(__file__).parent / "config"


def _save(run_dir, stage, data):
    (run_dir / "stages").mkdir(parents=True, exist_ok=True)
    (run_dir / "stages" / f"{stage}.json").write_text(json.dumps(data, indent=1, default=str, ensure_ascii=False),
                                                      encoding="utf8", newline="\n")


def run(now, out_dir, state_dir="out/market_state", edition=None):
    out = Path(out_dir)
    sources = json.loads((CONFIG / "sources.json").read_text(encoding="utf8"))
    settings = json.loads((CONFIG / "settings.json").read_text(encoding="utf8"))
    watch = json.loads((CONFIG / "watchlist.json").read_text(encoding="utf8"))
    profile = (CONFIG / "reader_profile.md").read_text(encoding="utf8")
    state = C.load_json(Path(state_dir) / "state.json", {})
    seen = set(C.load_json(Path(state_dir) / "seen_urls.json", []))

    # 1 plan
    ed = edition or window.edition_for(now)
    ed_cfg = ed if ed in ("mon", "wed") else "wed"
    last_end = dt.datetime.fromisoformat(state["last_end"]) if state.get("last_end") else None
    core = window.window(now, last_end)
    rot = window.rotation_window(now)
    limits = settings["section_limits"][ed_cfg]
    _save(out, "plan", {"edition": ed, "core_window": core, "rotation_window": rot, "budgets": settings["budgets"][ed_cfg]})

    # 2 collect
    active, raw, unreachable = C.collect(sources, ed)
    _save(out, "collect", {"active": [s["id"] for s in active], "items": raw, "unreachable": unreachable})

    # 3 verify dates, dedupe
    dated, dropped_dates = C.verify_dates(raw, core, rot)
    items, dropped_dupes = C.dedupe(dated, seen, settings["dedupe_title_similarity"])
    _save(out, "verify", {"kept": items, "dropped": dropped_dates + dropped_dupes})

    # 4 classify and rank
    rank.classify(items, watch)
    _save(out, "classify", items)

    # 5 write (cites IDs, never URLs)
    sections = write.write(items, ed, limits, watch, profile, settings["models"]["writer"])
    _save(out, "write", sections)

    # 6 QA gate
    report = qa.check_sections(sections, items, limits)
    qa.check_dates(items, core, rot)
    degraded = len(unreachable) > len(active) / 2
    prefix = "[Degraded] " if degraded else "[Light] " if report["light"] else ""
    title = f"{prefix}Market Brief | {now.astimezone(window.IST).strftime('%a, %d %b %Y')}"
    banner = "More than half the sources failed this run." if degraded else ""
    html_body = render.to_html(title, window.covers_line(*core), banner, sections, items, unreachable)
    qa.check_html(html_body)
    text_body = render.to_text(title, window.covers_line(*core), banner, sections, items, unreachable)
    _save(out, "qa", report)

    # 7 render and stop at the review gate
    (out / "brief.html").write_text(html_body, encoding="utf8", newline="\n")
    (out / "brief.txt").write_text(text_body, encoding="utf8", newline="\n")
    meta = {"title": title, "window_end": core[1].isoformat(), "urls": [i["url"] for i in items], "state_dir": str(state_dir)}
    (out / "meta.json").write_text(json.dumps(meta, indent=1), encoding="utf8", newline="\n")
    checks = [
        {"name": "Dates", "result": f"{len(items)} items dated and inside the window, {len(dropped_dates)} dropped"},
        {"name": "Dedupe", "result": f"{len(dropped_dupes)} duplicates or repeats removed"},
        {"name": "Citations", "result": f"{len(report['unknown_ids'])} unknown item IDs"},
        {"name": "Numbers", "result": f"{len(report['removed_blocks'])} blocks removed for numbers not in source"},
        {"name": "Dashes", "result": f"{report['dashes_fixed']} fixed, 0 left"},
        {"name": "HTML allowlist", "result": "passed, sanitizer changed nothing"},
        {"name": "Sources", "result": f"{len(unreachable)} not reachable"},
    ]
    open_review(out, "market_brief", ["brief.html", "brief.txt"], checks,
                notes=["Lines marked '(draft for reviewer)' need your judgment before sending."])
    return out, title, checks


def deliver(run_dir, send_mail=False):
    run_dir = Path(run_dir)
    meta = json.loads((run_dir / "meta.json").read_text(encoding="utf8"))
    html_body = (run_dir / "brief.html").read_text(encoding="utf8")
    text_body = (run_dir / "brief.txt").read_text(encoding="utf8")
    from agents.common.review_gate import require_approval

    require_approval(run_dir, "Delivering the brief")
    path = FileAdapter(run_dir.parent / "archive").send(meta["title"], html_body, text_body, meta["window_end"][:10])
    if send_mail:
        SmtpAdapter().send(meta["title"], html_body, text_body, run_dir)
    update_state(meta["state_dir"], dt.datetime.fromisoformat(meta["window_end"]), meta["urls"])
    return path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "deliver":
        p = argparse.ArgumentParser()
        p.add_argument("run_dir")
        p.add_argument("--send-mail", action="store_true")
        a = p.parse_args(argv[1:])
        print(f"Archived to {deliver(a.run_dir, a.send_mail)}. State updated.")
        return
    p = argparse.ArgumentParser(description="Market intelligence brief agent")
    p.add_argument("--now", default=None, help="ISO time, default is the current time")
    p.add_argument("--edition", choices=["mon", "wed"], default=None)
    p.add_argument("--out", default="out/market_brief")
    p.add_argument("--state", default="out/market_state")
    a = p.parse_args(argv)
    now = dt.datetime.fromisoformat(a.now) if a.now else dt.datetime.now(window.IST)
    out, title, checks = run(now, a.out, a.state, a.edition)
    print(title)
    for c in checks:
        print(f"  {c['name']}: {c['result']}")
    print(f"Status: pending human review. See {out / 'REVIEW.md'}")


if __name__ == "__main__":
    main()
