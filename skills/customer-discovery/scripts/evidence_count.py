#!/usr/bin/env python3
"""Count distinct customers, grade and source spread per problem in an evidence ledger CSV.

Standard library only. Usage: python evidence_count.py ledger.csv
"""
import csv
import re
import sys
from collections import defaultdict

REQUIRED = {"problem_id", "customer", "source_type", "claim_type"}


def norm(name):
    """Fold case, punctuation and common company suffixes so one account counts once."""
    key = re.sub(r"[^\w\s]", " ", name.casefold())
    key = re.sub(r"\b(inc|llc|ltd|co|corp|company|pvt|limited)\b", " ", key)
    return " ".join(key.split())


def grade(n):
    return "Strong" if n >= 5 else "Emerging" if n >= 3 else "Anecdotal"


def summarise(rows):
    problems = defaultdict(lambda: {"customers": {}, "sources": set(), "segments": set(), "rows": 0})
    for row in rows:
        pid = (row.get("problem_id") or "").strip()
        key = norm(row.get("customer") or "")
        if not pid or (row.get("claim_type") or "").strip().lower() == "inference":
            continue
        p = problems[pid]
        p["rows"] += 1
        source = (row.get("source_type") or "").strip().lower()
        if source:
            p["sources"].add(source)
        if (row.get("segment") or "").strip():
            p["segments"].add(row["segment"].strip())
        if key:
            raw = (row.get("arr") or "").replace(",", "").replace("$", "").strip()
            try:
                value = float(raw)
            except ValueError:
                value = None
            old = p["customers"].get(key)
            p["customers"][key] = max((v for v in (old, value) if v is not None), default=None)
    return problems


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            sys.exit("Missing columns: " + ", ".join(sorted(missing)))
        problems = summarise(reader)
    print("| Problem | Customers | Grade | Triangulated | Source types | Segments | Rows | Known ARR (accounts with value) |")
    print("|---|---|---|---|---|---|---|---|")
    ranked = sorted((-len(v["customers"]), k) for k, v in problems.items())
    for _, pid in ranked:
        p = problems[pid]
        known = [v for v in p["customers"].values() if v is not None]
        arr = f"{sum(known):,.0f} ({len(known)} of {len(p['customers'])})" if known else "unknown"
        count = len(p["customers"])
        print(f"| {pid} | {count} | {grade(count)} | {'yes' if len(p['sources']) > 1 else 'no'} | "
              f"{', '.join(sorted(p['sources']))} | {', '.join(sorted(p['segments'])) or 'unknown'} | {p['rows']} | {arr} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
