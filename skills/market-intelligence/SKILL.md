---
name: market-intelligence
description: Twice weekly market intelligence brief for roadmap planning. Collects news from feeds, verifies every publish date, dedupes, ranks against the reader profile and a competitor watchlist, writes sections that cite item IDs, and runs a code QA gate before a person reviews and sends it. Use when the user asks for the market brief, competitor digest, "what happened this week" or wants to add a source or competitor.
---

# Market intelligence brief

A twice weekly digest (Monday and Wednesday) that turns industry, competitor, AI and research news into roadmap input. The runnable pipeline lives in `agents/market_brief`. Nothing in it depends on a chat session at runtime.

## Inputs the user owns

- `config/reader_profile.md`: role, company focus, markets, goals. Placeholders stay placeholders until the user fills them.
- `config/watchlist.json`: competitors and topic keywords.
- `config/sources.json`: every source with id, name, domain, kind (newsletter, vendor, blog), cadence (core, monday_rotation, wednesday_rotation), feed and enabled flag.
- `config/settings.json`: budgets, section limits, model names.

## Lessons designed in

- The code does its own fetching and date parsing, so a missing tool never produces a "reduced edition".
- Every item needs a machine parsed publish date. Undated items are dropped, never guessed.
- The writer never emits links. It cites item IDs; the renderer resolves IDs to links from collected data.
- A code gate rejects any number not present in the cited source text.

## Window

- Monday edition: previous Wednesday 09:45 IST to now.
- Wednesday edition: this Monday 09:45 IST to now.
- Other days: from the most recent Monday or Wednesday 09:45 IST.
- If state holds the end of the last successful run, start there, so a failed run never leaves a gap. State updates only after delivery succeeds.
- Rotation sources use a 7 day lookback. Never pad with old news; a quiet section says so in one line.

## Pipeline

1. Plan: window, edition, active sources, budgets.
2. Collect: feeds first. A failed source is retried once, then listed as not reachable. Never search around a blocked site.
3. Verify dates: feed date, then page metadata (published time tag, structured data). Drop undated or out of window items. Canonicalize links (strip tracking parameters) and dedupe by link and similar titles. Skip links sent in earlier editions.
4. Classify and rank: section, importance, tags. Vendor newsroom items are labelled vendor claims.
5. Write: sections cite item IDs only.
6. QA gate (code): no dashes (auto fixed, then rechecked), only allowlisted HTML tags and only link attributes, every cited ID exists, every number appears in its source, every date inside its window, section counts within limits. Too few items marks the edition [Light]; most sources failing marks it [Degraded].
7. Render HTML and plain text.
8. Review gate: a person reads, edits the "draft for reviewer" lines, approves, then delivery archives, sends and updates state.

## Sections

0. Covers line. 1. Top 3 with why it matters. 2. Industry news, each with a "so what" (threat, opportunity or parity gap). 3. Competitor watch table (company, move, implication), quiet companies in one line. 4. Regulation and market signals. 5. Newsletter roundup (best 1 to 2 per newsletter, reference items already covered). 6. AI and LLM. 7. Physical AI and edge. 8. Agents and AI product, each with "try or apply". 9. PM craft. 10. VC and research lens. 11. Ideas worth stealing. 12. LinkedIn angles (Monday: one on a pain point; Wednesday: one on the news and one on a prize). 13. Sources and not reachable footer.

Limits per edition live in `config/settings.json` (Monday is about a 10 minute read, Wednesday about 6). Fewer, sharper items beat more items.

## Writing rules

Follow `writing-standard`. Insight over summary: always say what it means for the reader's company or role. Never fabricate news, numbers or links; if it cannot be verified from collected text, drop it.

## Run

```
python -m agents.market_brief --now 2026-11-23T10:00+05:30
python -m agents.common.review_gate approve out/market_brief --reviewer "Your Name"
python -m agents.market_brief deliver out/market_brief
```

The offline demo uses the extractive writer. Set `BRIEF_WRITER=claude` with the `anthropic` package installed and an API credential in your environment to use the prompts in `agents/market_brief/prompts/`.
