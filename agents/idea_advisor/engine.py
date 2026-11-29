"""Idea Discovery Advisor engine: scoring, verdict rules, flags and ledger comparison.

The research and judgment happen in Claude with the idea-discovery-advisor skill. This
engine takes the evaluated idea as JSON and applies the skill's rules the same way every
time, so a verdict can be checked and reproduced.

Scoring comes from the skill's own scripts/score.py (one source of truth).

Verdict rules, in order (this repo's implementation of the skill's vocabulary):
1. Kill question 1 is No (no real, acute pain for a named group)   -> No opportunity
2. Any hard stop hit                                                 -> No-go
3. Any other clear No in the kill test (the critical question failed;
   a gate beats any score)                                          -> No-go
4. Score under 60                                                    -> No-go, or Content only when the goal is content or learning
5. Score 60 to under 70                                              -> Park (name the revisit trigger)
6. Score 70+ without an independent payment signal for the segment  -> Conditional
7. Score 75+, payment signal, no Unknown in the kill test, and the
   next test due within 21 days                                     -> Go now
8. Otherwise                                                         -> Go, gated
9. A Go verdict that scores below the weakest active idea in the ledger (outside the
   3 point tie band, or losing the tie-breaker on time to first revenue) -> Park

Service only is a judgment call the reviewer makes; the engine never assigns it.
"""
import datetime as dt
import importlib.util
from pathlib import Path

SCORE_PY = Path(__file__).resolve().parents[2] / "skills" / "idea-discovery-advisor" / "scripts" / "score.py"
_spec = importlib.util.spec_from_file_location("idea_score", SCORE_PY)
score_lib = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score_lib)
WEIGHTS = score_lib.IDEA_WEIGHTS

KILL_QUESTIONS = [
    "Is the problem real and acute for a specific, identifiable group of people?",
    "Are those people currently paying for a partial or inferior solution?",
    "Is this problem growing worse or more visible over time?",
    "Is there a recent unlock that makes a better solution possible now?",
    "Can you be 10x better on the dimension customers actually optimize for?",
    "Is there a distribution channel you can access that a well-funded competitor cannot easily replicate?",
    "Can you build a moat before the most likely competitors (including platform players) respond?",
    "Does the beachhead, if won, give a clear path to a meaningful market?",
    "Do you have the unfair advantage required to win specifically this market?",
    "Can you test the core assumption before spending more than 4 weeks and a small fixed budget?",
]
VERDICTS = ["Go now", "Go, gated", "Conditional", "Service only", "Content only", "Park", "No-go", "No opportunity"]
PAYMENT_SIGNALS = {"spend", "workaround"}
ANSWERS = {"Yes", "No", "Unknown"}


class InputError(ValueError):
    """The idea card is incomplete. The message says what to ask the user for."""


def validate(card):
    problems = []
    for field in ("idea", "date", "job_story", "segment", "kill_condition", "next_test", "upside_ceiling"):
        if not card.get(field):
            problems.append(f"missing '{field}'")
    kt = card.get("kill_test", [])
    if len(kt) != 10:
        problems.append(f"kill test needs 10 answers, got {len(kt)}")
    for i, row in enumerate(kt, 1):
        if row.get("answer") not in ANSWERS:
            problems.append(f"kill question {i}: answer must be Yes, No or Unknown")
        if not row.get("why"):
            problems.append(f"kill question {i}: give a one-line reason")
    scores = card.get("scores", {})
    for name in WEIGHTS:
        s = scores.get(name)
        if not s:
            problems.append(f"score missing for '{name}'")
            continue
        if not isinstance(s.get("score"), (int, float)) or not 1 <= s["score"] <= 5:
            problems.append(f"'{name}' score must be 1 to 5")
        if not s.get("rationale"):
            problems.append(f"'{name}' needs a one-line rationale (a number without a reason is not a score)")
    nt = card.get("next_test") or {}
    for k in ("what", "pass_if", "by"):
        if not nt.get(k):
            problems.append(f"next test needs '{k}'")
    if card.get("regulated") and not card.get("regulatory_note"):
        problems.append("regulated domain: add a regulatory line ('regulatory_note')")
    if problems:
        raise InputError("Idea card incomplete. Ask the user for:\n- " + "\n- ".join(problems))


def score(card):
    flat = {k: card["scores"][k]["score"] for k in WEIGHTS}
    return score_lib.idea(flat), flat


def payment_signal(card):
    seg = card["segment"].lower()
    return [e for e in card.get("evidence", []) if e.get("signal_type") in PAYMENT_SIGNALS
            and e.get("independent") and seg in e.get("segment", "").lower()]


def band(value):
    if value >= 75:
        return "strong"
    if value >= 70:
        return "competitive with the active list"
    if value >= 60:
        return "park or narrow"
    return "no-go unless pure content or learning"


def base_verdict(card, value, paid):
    kt = card["kill_test"]
    if kt[0]["answer"] == "No":
        return "No opportunity", "Kill question 1 failed: no real, acute pain for a named group."
    if card.get("hard_stops"):
        return "No-go", "Hard stop: " + "; ".join(h.rstrip(".") for h in card["hard_stops"]) + "."
    first_no = next((i for i, r in enumerate(kt) if r["answer"] == "No"), None)
    if first_no is not None:
        return "No-go", f"Critical question failed (kill question {first_no + 1}): {kt[first_no]['why']}"
    if value < 60:
        if card.get("goal") in ("content", "learning"):
            return "Content only", f"Scores {value}, below 60, but the goal is {card['goal']}."
        return "No-go", f"Scores {value}, below the 60 floor."
    if value < 70:
        return "Park", f"Scores {value}: park or narrow."
    if not paid:
        return "Conditional", "No independent signal of money spent or a workaround in use for this segment yet."
    unknown = any(r["answer"] == "Unknown" for r in kt)
    days = (dt.date.fromisoformat(card["next_test"]["by"]) - dt.date.fromisoformat(card["date"])).days
    if value >= 75 and not unknown and days <= 21:
        return "Go now", f"Scores {value} with a payment signal; the critical test lands within {days} days."
    why = "open kill questions remain" if unknown else f"the next test is {days} days out" if days > 21 else "score sits below 75"
    return "Go, gated", f"Scores {value} with a payment signal, but {why}."


def against_ledger(card, value, flat, verdict, reason, ledger):
    active = [e for e in ledger.get("entries", []) if e.get("status") == "active"]
    if not active or not verdict.startswith("Go"):
        return verdict, reason, None
    weakest = active[min((e["score"], i) for i, e in enumerate(active))[1]]
    note = f"Weakest active idea: {weakest['idea']} at {weakest['score']}."
    gap = value - weakest["score"]
    if gap >= 3:
        return verdict, reason, note + " This idea beats it."
    if abs(gap) < 3:
        mine = flat["Time to first revenue"]
        theirs = weakest.get("scores", {}).get("Time to first revenue", 0)
        if mine > theirs:
            return verdict, reason, note + " Within 3 points; wins the tie-breaker on time to first revenue."
        return "Park", f"{reason} Loses to the active list.", note + " Within 3 points and loses the tie-breaker on time to first revenue."
    return "Park", f"{reason} Loses to the active list.", note + " Scores below it; waits unless it shares an engine with an active idea."


def flags(card, value, flat, ledger):
    out = []
    # founder fit bias: would a neutral founder fit (3) move the idea to a lower band?
    neutral = dict(flat, **{"Founder fit": 3})
    neutral_value = score_lib.idea(neutral)["score_100"]
    if band(neutral_value) != band(value):
        out.append(f"Founder fit drives the band: with a neutral founder fit the score is {neutral_value} ({band(neutral_value)}).")
    ev = card.get("evidence", [])
    independent = [e for e in ev if e.get("independent")]
    funded = [e for e in ev if e.get("signal_type") == "funded"]
    if len(independent) < 3:
        out.append(f"Evidence is thin: {len(independent)} independent source{'' if len(independent) == 1 else 's'} (fewer than 3).")
    if ev and len(funded) * 2 > len(ev):
        out.append("Evidence leans on funding signals, which prove investor belief, not buyer willingness to pay.")
    estimates = [k for k in WEIGHTS if card["scores"][k].get("tag", "").lower() in ("[est.]", "[assumption]")]
    if estimates:
        out.append("Scores resting on estimates or assumptions: " + ", ".join(estimates) + ".")
    if card.get("conflict_domain_hit"):
        out.append("Employment conflict domain: check outside-work, IP and non-compete clauses before any paid work.")
    if card.get("regulated"):
        out.append(f"Regulated domain: {card['regulatory_note']}")
    active = [e for e in ledger.get("entries", []) if e.get("status") == "active"]
    if active:
        up = score_lib.idea(flat)["upside_reweighted_100"]
        base_rank = 1 + sum(1 for e in active if e["score"] > value)
        up_rank = 1 + sum(1 for e in active if e.get("upside_score", e["score"]) > up)
        if abs(base_rank - up_rank) >= 2:
            out.append(f"Upside re-weight moves this idea from rank {base_rank} to {up_rank}: a bigger but slower bet.")
        limit = ledger.get("active_build_limit", 2)
        if len([e for e in active if e.get("building")]) >= limit:
            out.append(f"Active build limit ({limit}) is full: a Go here means parking a current build.")
    return out


def evaluate(card, ledger=None):
    ledger = ledger or {}
    validate(card)
    result, flat = score(card)
    value = result["score_100"]
    paid = payment_signal(card)
    verdict, reason = base_verdict(card, value, paid)
    verdict, reason, ledger_note = against_ledger(card, value, flat, verdict, reason, ledger)
    kt = card["kill_test"]
    crit_idx = next((i for i, r in enumerate(kt) if r["answer"] == "No"), None)
    if crit_idx is None:
        crit_idx = next((i for i, r in enumerate(kt) if r["answer"] == "Unknown"), None)
    assert verdict in VERDICTS
    return {
        "idea": card["idea"], "verdict": verdict, "reason": reason,
        "score_100": value, "upside_reweighted_100": result["upside_reweighted_100"],
        "band": band(value), "upside_ceiling": card["upside_ceiling"],
        "payment_signals": len(paid),
        "critical_question": card.get("critical_question") or (
            f"Kill question {crit_idx + 1}: {KILL_QUESTIONS[crit_idx]}" if crit_idx is not None else "All 10 kill questions answered Yes."),
        "ledger_note": ledger_note, "flags": flags(card, value, flat, ledger),
    }
