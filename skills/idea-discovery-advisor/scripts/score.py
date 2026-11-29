"""Deterministic scoring for the idea-discovery-advisor skill.

Usage:
  python score.py idea  scores.json   # {"Pain severity": 5, ...} -> /100 plus upside re-weight
  python score.py cluster '{"frequency":5,"urgency":5,"wtp":3,"agent_fit":4,"founder_fit":5,"reach":5,"competition":2}'
  python score.py option  '{"revenue":3,"learning":5,"content":5,"fit":5,"effort":3}'
No third-party dependencies.
"""
import json, os, sys

IDEA_WEIGHTS = {
    "Pain severity": 10, "Need and demand evidence": 10, "Usage frequency": 6,
    "Willingness to pay": 10, "Market size": 6, "Competition openness": 7,
    "Moat potential": 6, "Founder fit": 8, "Build ease": 6, "Build cost": 4,
    "Time to first revenue": 6, "GTM ease": 7, "Regulatory and legal risk": 5,
    "Platform risk": 4, "Execution risk": 5,
}
UPSIDE_X2 = {"Market size", "Moat potential"}
UPSIDE_HALF = {"Build ease", "Build cost", "Time to first revenue"}


def _check(v, name):
    if not isinstance(v, (int, float)) or not 1 <= v <= 5:
        raise ValueError(f"{name} must be 1 to 5, got {v}")


def idea(scores):
    missing = [k for k in IDEA_WEIGHTS if k not in scores]
    if missing:
        raise ValueError(f"missing parameters: {missing}")
    for k in IDEA_WEIGHTS:
        _check(scores[k], k)
    base = sum(scores[k] * w for k, w in IDEA_WEIGHTS.items()) / 5
    up_w = {k: w * (2 if k in UPSIDE_X2 else 0.5 if k in UPSIDE_HALF else 1) for k, w in IDEA_WEIGHTS.items()}
    upside = sum(scores[k] * w for k, w in up_w.items()) / (5 * sum(up_w.values())) * 100
    return {"score_100": round(base, 1), "upside_reweighted_100": round(upside, 1)}


def cluster(s):
    for k in ["frequency", "urgency", "wtp", "agent_fit", "founder_fit", "reach", "competition"]:
        _check(s[k], k)
    v = 3 * s["frequency"] + 2 * s["urgency"] + 2 * s["wtp"] + 2 * s["agent_fit"] + s["founder_fit"] + s["reach"] + (6 - s["competition"])
    return {"score_60": v}


def option(s):
    for k in ["revenue", "learning", "content", "fit", "effort"]:
        _check(s[k], k)
    v = (3 * s["revenue"] + 2 * s["learning"] + 2 * s["content"] + 2 * s["fit"] + (6 - s["effort"])) / 2
    return {"score_25": v}


if __name__ == "__main__":
    kind, arg = sys.argv[1], sys.argv[2]
    data = json.load(open(arg)) if os.path.exists(arg) else json.loads(arg)
    print(json.dumps({"idea": idea, "cluster": cluster, "option": option}[kind](data), indent=2))
