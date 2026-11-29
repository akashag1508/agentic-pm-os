"""Evals for the Idea Discovery Advisor: scoring math, verdict rules, flags, ledger and review gate."""
import copy
import json
from pathlib import Path

import pytest

from agents.common.review_gate import NotApprovedError, approve
from agents.idea_advisor.__main__ import ledger_append, run
from agents.idea_advisor.engine import WEIGHTS, InputError, evaluate, score_lib
from agents.writing_linter.lint import lint_text

ROOT = Path(__file__).resolve().parents[1]
IDEAS = ROOT / "examples" / "inputs" / "ideas"


def load(name):
    return json.loads((IDEAS / f"{name}.json").read_text(encoding="utf8"))


LEDGER = load("ledger")


def with_scores(card, value):
    c = copy.deepcopy(card)
    for k in WEIGHTS:
        c["scores"][k]["score"] = value
    return c


def all_yes(card):
    c = copy.deepcopy(card)
    for row in c["kill_test"]:
        row["answer"] = "Yes"
    return c


def test_weights_total_100_and_score_range():
    assert sum(WEIGHTS.values()) == 100
    assert score_lib.idea({k: 5 for k in WEIGHTS})["score_100"] == 100.0
    assert score_lib.idea({k: 1 for k in WEIGHTS})["score_100"] == 20.0


def test_cluster_and_option_formulas_match_the_skill():
    c = {"frequency": 5, "urgency": 4, "wtp": 3, "agent_fit": 4, "founder_fit": 3, "reach": 4, "competition": 2}
    assert score_lib.cluster(c)["score_60"] == 3 * 5 + 2 * 4 + 2 * 3 + 2 * 4 + 3 + 4 + (6 - 2)
    o = {"revenue": 4, "learning": 3, "content": 3, "fit": 5, "effort": 2}
    assert score_lib.option(o)["score_25"] == (3 * 4 + 2 * 3 + 2 * 3 + 2 * 5 + (6 - 2)) / 2


def test_demo_verdicts_are_stable():
    got = {n: evaluate(load(n), LEDGER) for n in ("notes_to_tickets", "caption_writer", "board_deck")}
    assert (got["notes_to_tickets"]["verdict"], got["notes_to_tickets"]["score_100"]) == ("Go, gated", 77.6)
    assert (got["caption_writer"]["verdict"], got["caption_writer"]["score_100"]) == ("No-go", 54.8)
    assert (got["board_deck"]["verdict"], got["board_deck"]["score_100"]) == ("Park", 64.6)


def test_first_kill_question_no_means_no_opportunity():
    c = all_yes(load("notes_to_tickets"))
    c["kill_test"][0]["answer"] = "No"
    assert evaluate(c)["verdict"] == "No opportunity"


def test_gate_beats_score():
    c = with_scores(all_yes(load("notes_to_tickets")), 5)
    c["kill_test"][6]["answer"] = "No"
    r = evaluate(c)
    assert r["score_100"] == 100.0 and r["verdict"] == "No-go" and "kill question 7" in r["reason"]


def test_hard_stop_is_no_go():
    c = with_scores(all_yes(load("notes_to_tickets")), 5)
    c["hard_stops"] = ["Customer is not the buyer and the gap is large."]
    assert evaluate(c)["verdict"] == "No-go"


def test_low_score_is_content_only_when_goal_is_content():
    c = with_scores(all_yes(load("notes_to_tickets")), 2)
    assert evaluate(c)["verdict"] == "No-go"
    c["goal"] = "content"
    assert evaluate(c)["verdict"] == "Content only"


def test_no_payment_signal_caps_at_conditional():
    c = with_scores(all_yes(load("notes_to_tickets")), 5)
    c["evidence"] = [{"source": "x", "signal_type": "funded", "independent": True, "segment": "small product teams"}] * 3
    assert evaluate(c)["verdict"] == "Conditional"


def test_payment_signal_must_be_independent_and_for_the_segment():
    c = with_scores(all_yes(load("notes_to_tickets")), 5)
    c["evidence"] = [{"source": "vendor blog", "signal_type": "spend", "independent": False, "segment": "small product teams"},
                     {"source": "y", "signal_type": "spend", "independent": True, "segment": "enterprise IT"}]
    assert evaluate(c)["verdict"] == "Conditional"


def test_go_now_needs_all_yes_75_plus_and_a_test_within_21_days():
    c = all_yes(load("notes_to_tickets"))
    assert evaluate(c)["verdict"] == "Go now"
    c["next_test"]["by"] = "2027-02-01"
    assert evaluate(c)["verdict"] == "Go, gated"


def test_ledger_bar_parks_an_idea_that_loses_to_the_weakest_active_one():
    ledger = {"entries": [{"idea": "Strong active", "score": 85.0, "status": "active", "scores": {"Time to first revenue": 3}}]}
    r = evaluate(load("notes_to_tickets"), ledger)
    assert r["verdict"] == "Park" and "Strong active" in r["ledger_note"]


def test_tie_within_3_points_goes_to_faster_first_revenue():
    card = load("notes_to_tickets")  # 77.6, time to first revenue 4
    slower = {"entries": [{"idea": "A", "score": 78.0, "status": "active", "scores": {"Time to first revenue": 3}}]}
    faster = {"entries": [{"idea": "B", "score": 78.0, "status": "active", "scores": {"Time to first revenue": 5}}]}
    assert evaluate(card, slower)["verdict"] == "Go, gated"
    assert evaluate(card, faster)["verdict"] == "Park"


def test_a_score_without_a_reason_is_rejected():
    c = load("notes_to_tickets")
    c["scores"]["Moat potential"]["rationale"] = ""
    with pytest.raises(InputError, match="rationale"):
        evaluate(c)


def test_regulated_domain_needs_a_regulatory_line():
    c = load("notes_to_tickets")
    c["regulated"] = True
    with pytest.raises(InputError, match="regulatory"):
        evaluate(c)
    c["regulatory_note"] = "Data protection review needed before storing transcripts."
    assert any("Regulated domain" in f for f in evaluate(c)["flags"])


def test_founder_fit_bias_and_thin_evidence_are_flagged():
    c = load("notes_to_tickets")
    for k in WEIGHTS:
        c["scores"][k]["score"] = 4
    c["scores"]["Founder fit"]["score"] = 5  # 81.6; a neutral founder fit drops it to 78.4, same band
    c["scores"]["Pain severity"]["score"] = 3  # now 79.6 vs 76.4: still strong
    c["scores"]["Willingness to pay"]["score"] = 3  # 77.6 vs 74.4: crosses from strong to competitive
    c["evidence"] = c["evidence"][:1]
    flags = " ".join(evaluate(c)["flags"])
    assert "Founder fit drives the band" in flags and "Evidence is thin" in flags


def test_ledger_append_needs_approval_and_is_append_only(tmp_path):
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps(LEDGER))
    out, r = run(IDEAS / "notes_to_tickets.json", led, tmp_path / "run")
    with pytest.raises(NotApprovedError):
        ledger_append(out, led)
    approve(out, "Reviewer")
    ledger_append(out, led)
    after = json.loads(led.read_text())
    assert after["entries"][:2] == LEDGER["entries"] and after["entries"][2]["verdict"] == "Go, gated"


def test_verdict_cards_pass_the_writing_linter(tmp_path):
    for n in ("notes_to_tickets", "caption_writer", "board_deck"):
        out, _ = run(IDEAS / f"{n}.json", IDEAS / "ledger.json", tmp_path / n)
        assert lint_text((out / "verdict_card.md").read_text(encoding="utf8")) == []
