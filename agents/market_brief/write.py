"""Write the brief as structured sections that cite item IDs. The writer never emits URLs.

Two backends:
- extractive (default, offline): headline plus the first sentences of the source text.
  Judgment lines (so what, ideas, hooks) are left as marked drafts for the reviewer.
- claude (optional): sends ranked items with IDs and text to the Claude API using the
  prompts in prompts/. Needs the anthropic package and an API key in the environment.
  The same QA gate runs on its output.
"""
import json
import os
import re
from pathlib import Path

from .rank import top_n

PROMPTS = Path(__file__).parent / "prompts"
REVIEWER = "(draft for reviewer)"
SECTIONS = ["top3", "industry", "competitors", "regulation", "newsletters", "ai", "physical_ai",
            "agents", "pm_craft", "vc_research", "ideas", "linkedin"]


def first_sentences(text, n=2):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return " ".join(parts[:n])


def extractive(items, edition, limits, watch):
    by = {s: [] for s in SECTIONS}
    for it in items:
        if it["section"] in by:
            by[it["section"]].append(it)
    out = {"top3": [], "competitors": [], "quiet_competitors": [], "newsletters": [], "ideas": [], "linkedin": []}
    for it in top_n(items, 3):
        out["top3"].append({"cite": [it["id"]], "text": f"{it['title']}. Why it matters {REVIEWER}."})
    for sec in ["industry", "regulation", "ai", "physical_ai", "agents", "pm_craft", "vc_research"]:
        cap = limits.get(sec, [0, 99])[1]
        ranked = top_n(by[sec], cap)
        out[sec] = [{
            "cite": [it["id"]],
            "headline": it["title"] + (" (vendor claim)" if it["vendor_claim"] else ""),
            "text": first_sentences(it["text"]),
            "so_what": f"So what {REVIEWER}." if sec in ("industry", "regulation") else
                       f"Try or apply {REVIEWER}." if sec == "agents" else "",
        } for it in ranked]
    for c in watch["companies"]:
        moves = [it for it in items if c in it["companies"]]
        if moves:
            out["competitors"].append({"company": c, "cite": [moves[0]["id"]], "move": moves[0]["title"],
                                       "implication": REVIEWER})
        else:
            out["quiet_competitors"].append(c)
    covered = {i for s in out.values() if isinstance(s, list) for b in s if isinstance(b, dict) for i in b.get("cite", [])}
    per_source = {}
    for it in items:
        if it["kind"] == "newsletter" and it["domain"] == "industry":
            per_source[it["source"]] = per_source.get(it["source"], 0) + 1
            if per_source[it["source"]] > 2:
                continue
            note = " (covered above)" if it["id"] in covered else ""
            out["newsletters"].append({"cite": [it["id"]], "text": f"{it['source_name']}: {it['title']}{note}"})
    for it in top_n(items, 3):
        out["ideas"].append({"cite": [it["id"]], "text": f"Idea seed from: {it['title']} {REVIEWER}."})
    hooks = ["Monday (pain)"] if edition == "mon" else ["Wednesday (news)", "Friday (prize)"]
    for h, it in zip(hooks, top_n(items, len(hooks))):
        out["linkedin"].append({"cite": [it["id"]], "text": f"{h} hook seed: {it['title']} {REVIEWER}."})
    return out


def with_claude(items, edition, limits, watch, profile, model):
    """Optional backend. Not used by tests or the offline demo."""
    import anthropic  # optional dependency

    client = anthropic.Anthropic()  # reads the API key from the environment
    rules = (PROMPTS / "write_sections.md").read_text(encoding="utf8")
    payload = [{"id": i["id"], "section": i["section"], "title": i["title"], "text": i["text"][:3000],
                "vendor_claim": i["vendor_claim"], "tags": i["tags"]} for i in items]
    msg = client.messages.create(
        model=model, max_tokens=4000,
        system=[{"type": "text", "text": profile, "cache_control": {"type": "ephemeral"}},
                {"type": "text", "text": rules, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": json.dumps({"edition": edition, "limits": limits,
                                                          "watchlist": watch["companies"], "items": payload})}],
    )
    text = "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")
    return json.loads(text[text.find("{"): text.rfind("}") + 1])


def write(items, edition, limits, watch, profile, model, backend=None):
    backend = backend or os.environ.get("BRIEF_WRITER", "extractive")
    if backend == "claude":
        return with_claude(items, edition, limits, watch, profile, model)
    return extractive(items, edition, limits, watch)
