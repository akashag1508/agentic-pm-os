"""Idea Discovery Advisor agent.

    python -m agents.idea_advisor evaluate examples/inputs/ideas/notes_to_tickets.json --ledger examples/inputs/ideas/ledger.json --out out/idea_advisor
    python -m agents.common.review_gate approve out/idea_advisor --reviewer "Your Name"
    python -m agents.idea_advisor ledger-append out/idea_advisor --ledger my_ledger.json
    python -m agents.idea_advisor score cluster '{"frequency":5,"urgency":4,"wtp":3,"agent_fit":4,"founder_fit":3,"reach":4,"competition":2}'

evaluate: validates the idea card, scores it with the skill's score.py, applies the verdict
rules, compares against the ledger, writes the verdict card, and stops at the review gate.
ledger-append: adds the approved verdict to the ledger. Refuses without approval.
"""
import argparse
import json
import os
import sys
from pathlib import Path

from agents.common.review_gate import NotApprovedError, open_review, require_approval

from .engine import KILL_QUESTIONS, WEIGHTS, InputError, evaluate, score_lib


def card_markdown(card, r):
    nt = card["next_test"]
    L = [f"# Idea Discovery Advisor: {card['idea']}", "", "Draft for human review.", "",
         f"**Verdict: {r['verdict']}**", r["reason"], "",
         f"**Score:** {r['score_100']} / 100 ({r['band']}). **Upside ceiling:** {r['upside_ceiling']} "
         f"(upside re-weight {r['upside_reweighted_100']}).", "",
         f"**Job story:** {card['job_story']}", "", "## Kill test", "",
         "| # | Question | Answer | Why |", "|---|---|---|---|"]
    for i, (q, row) in enumerate(zip(KILL_QUESTIONS, card["kill_test"]), 1):
        L.append(f"| {i} | {q} | {row['answer']} | {row['why']} {row.get('tag', '')} |".replace("  |", " |"))
    L += ["", f"**Critical question:** {r['critical_question']}", "",
          f"**Kill condition:** {card['kill_condition']}", "",
          f"**Hard stops hit:** {'; '.join(card.get('hard_stops') or []) or 'none'}", "",
          f"**Strongest case against:** {card.get('strongest_case_against', 'Not written yet. Run the red team before any Go.')}", "",
          f"**Next test:** {nt['what']}. Pass if {nt['pass_if']}. By {nt['by']}." + (f" Cost: {nt['cost']}." if nt.get("cost") else ""),
          ""]
    if card.get("assumptions"):
        L += ["**Assumptions:**"] + [f"- {a}" for a in card["assumptions"]] + [""]
    if card.get("revisit_trigger") and r["verdict"] == "Park":
        L += [f"**Revisit trigger:** {card['revisit_trigger']}", ""]
    L += ["## Scorecard", "", "| Parameter | Weight | Score | Rationale | Evidence |", "|---|---|---|---|---|"]
    for name, w in WEIGHTS.items():
        s = card["scores"][name]
        L.append(f"| {name} | {w} | {s['score']} | {s['rationale']} | {s.get('tag', '')} |")
    L += ["", f"Payment signals for the named segment: {r['payment_signals']}."]
    if r["ledger_note"]:
        L += ["", f"**Against the ledger:** {r['ledger_note']}"]
    if r["flags"]:
        L += ["", "## Flags for the reviewer", ""] + [f"- {f}" for f in r["flags"]]
    L += ["", "## Ledger line", "", ledger_line(card, r), ""]
    return "\n".join(L)


def ledger_line(card, r):
    nt = card["next_test"]
    return (f"| {card['date']} | {card['idea']} | {card.get('mode', 'Quick Kill')} | {r['score_100']}, {r['verdict']} | "
            f"{card['kill_condition']} | {nt['what']}, by {nt['by']} |")


def run(card_path, ledger_path, out_dir):
    card = json.loads(Path(card_path).read_text(encoding="utf8"))
    ledger = json.loads(Path(ledger_path).read_text(encoding="utf8")) if ledger_path else {}
    r = evaluate(card, ledger)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    md = card_markdown(card, r)
    (out / "verdict_card.md").write_text(md, encoding="utf8", newline="\n")
    entry = {"date": card["date"], "idea": card["idea"], "score": r["score_100"],
             "upside_score": r["upside_reweighted_100"], "verdict": r["verdict"],
             "status": "active" if r["verdict"].startswith("Go") else "parked" if r["verdict"] == "Park" else "closed",
             "kill_condition": card["kill_condition"], "next_gate": card["next_test"],
             "scores": {k: card["scores"][k]["score"] for k in WEIGHTS}}
    (out / "result.json").write_text(json.dumps({"result": r, "ledger_entry": entry}, indent=1), encoding="utf8", newline="\n")
    open_review(out, "idea_advisor", ["verdict_card.md", "result.json"], [
        {"name": "Idea card complete", "result": "15 scores with rationale, 10 kill answers, next test with date"},
        {"name": "Score", "result": f"{r['score_100']} / 100 from the skill's score.py"},
        {"name": "Verdict rules", "result": f"{r['verdict']}: {r['reason']}"},
        {"name": "Ledger comparison", "result": r["ledger_note"] or "no active ideas to compare"},
    ], notes=r["flags"] + ["Run the red team critic before accepting any Go verdict.",
                           "You may lower the verdict (for example to Service only); the engine never raises it."])
    return out, r


def ledger_append(run_dir, ledger_path):
    require_approval(run_dir, "Adding the verdict to the ledger")
    entry = json.loads((Path(run_dir) / "result.json").read_text(encoding="utf8"))["ledger_entry"]
    p = Path(ledger_path)
    ledger = json.loads(p.read_text(encoding="utf8")) if p.exists() else {"active_build_limit": 2, "entries": []}
    ledger["entries"].append(entry)  # append only; earlier rows are never rewritten
    p.write_text(json.dumps(ledger, indent=1), encoding="utf8", newline="\n")
    return entry


def main(argv=None):
    p = argparse.ArgumentParser(description="Idea Discovery Advisor")
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("evaluate")
    e.add_argument("card")
    e.add_argument("--ledger", default=None)
    e.add_argument("--out", default="out/idea_advisor")
    la = sub.add_parser("ledger-append")
    la.add_argument("run_dir")
    la.add_argument("--ledger", required=True)
    s = sub.add_parser("score")
    s.add_argument("kind", choices=["idea", "cluster", "option"])
    s.add_argument("data", help="JSON text or a path to a JSON file")
    a = p.parse_args(argv)
    try:
        if a.cmd == "evaluate":
            out, r = run(a.card, a.ledger, a.out)
            print(f"{r['idea']}: {r['verdict']} ({r['score_100']} / 100). {r['reason']}")
            for f in r["flags"]:
                print(f"  Flag: {f}")
            print(f"Status: pending human review. See {out / 'REVIEW.md'}")
        elif a.cmd == "ledger-append":
            entry = ledger_append(a.run_dir, a.ledger)
            print(f"Appended {entry['idea']} ({entry['verdict']}) to {a.ledger}")
        else:
            data = json.loads(Path(a.data).read_text(encoding="utf8")) if os.path.exists(a.data) else json.loads(a.data)
            if a.kind == "idea":
                data = {k: (v["score"] if isinstance(v, dict) else v) for k, v in data.items()}
            print(json.dumps({"idea": score_lib.idea, "cluster": score_lib.cluster, "option": score_lib.option}[a.kind](data), indent=2))
    except (InputError, NotApprovedError, ValueError) as err:
        print(err, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
