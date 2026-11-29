"""Classify each verified item into a section, tag it and score it.

Offline backend: keyword rules from config/watchlist.json. The optional Claude
backend (write.py) can re-rank with prompts/classify.md. Vendor newsroom items
are labelled as vendor claims.
"""
import re


def _hits(text, words):
    t = text.lower()
    return [w for w in words if re.search(rf"\b{re.escape(w.lower())}", t)]


def classify(items, watch):
    for it in items:
        blob = f"{it['title']} {it['text']}"
        it["companies"] = _hits(blob, watch["companies"])
        reg = _hits(blob, watch["regulation"])
        phys = _hits(blob, watch["physical_ai"])
        agent = _hits(blob, watch["agents"])
        market = _hits(blob, watch["market"])
        it["vendor_claim"] = it["kind"] == "vendor"
        d = it["domain"]
        if d == "industry":
            it["section"] = "regulation" if reg else "industry"
        elif d == "ai":
            it["section"] = "physical_ai" if phys else "agents" if agent else "ai"
        elif d == "pm":
            it["section"] = "pm_craft"
        else:
            it["section"] = "vc_research"
        has_number = bool(re.search(r"\d", it["text"]))
        it["score"] = 3 * len(it["companies"]) + 2 * len(reg) + len(phys) + len(agent) + len(market) + (1 if has_number else 0)
        it["tags"] = sorted(set(it["companies"] + reg + market))
    return items


def top_n(items, n):
    ranked = sorted(((-i["score"], i["id"]) for i in items))
    by_id = {i["id"]: i for i in items}
    return [by_id[i] for _, i in ranked[:n]]
