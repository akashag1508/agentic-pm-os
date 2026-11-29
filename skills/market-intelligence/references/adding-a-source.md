# Adding a source or competitor

## Add a source

1. Find the site's RSS or Atom feed. Prefer it over a listing page.
2. Add an entry to `agents/market_brief/config/sources.json`:

```json
{"id": "short_id", "name": "Readable name", "domain": "industry", "kind": "newsletter",
 "cadence": "core", "parser": "rss", "feed": "<feed address>", "enabled": true}
```

- `domain`: industry, ai, pm or vc. It decides the default section.
- `kind`: newsletter, vendor (labelled as vendor claims) or blog.
- `cadence`: core (every run), monday_rotation or wednesday_rotation (7 day lookback).

3. Run the brief once and check the "Sources" line in REVIEW.md. A source that fails twice is listed as not reachable; fix the feed or set `enabled` to false.

## Add a competitor or topic

Edit `agents/market_brief/config/watchlist.json`. Companies drive the competitor table and ranking. Topic lists drive section placement.

## Change sections or prompts

Section limits live in `config/settings.json`. Prompts for the Claude writer live in `agents/market_brief/prompts/` as plain Markdown.
