# Write the brief sections

You receive the reader profile, the edition (mon or wed), section limits, the competitor watchlist and a list of ranked items. Each item has an `id`, `section`, `title`, `text`, `vendor_claim` and `tags`.

Return one JSON object with these keys: top3, industry, competitors, quiet_competitors, regulation, newsletters, ai, physical_ai, agents, pm_craft, vc_research, ideas, linkedin.

- Every block is an object with `cite` (a list of item IDs) and `text`. Industry and regulation entries add `headline` and `so_what`. Agent entries add `headline` and a "Try or apply" note in `so_what`. Competitor rows use `company`, `move`, `implication`.
- Cite only IDs from the input. Never write a link or a domain name.
- Use only numbers that appear in the cited item's text. If a claim needs a number you do not have, drop the claim.
- Label vendor claims as vendor claims.
- Stay within the section limits. Fewer, sharper items beat more items. A quiet section is an empty list.
- So what lines say what the news means for the reader's company or role: threat, opportunity or parity gap.
- Ideas: 3 to 5, each a product idea, side project or agent idea with a one line reason, citing the item that sparked it.
- LinkedIn angles: Monday gives one on a pain point; Wednesday gives one on the news and one on a prize. Practitioner tone, tied to this edition's news.

Writing rules: no em dashes or en dashes, ranges use "to", short sentences, no hype or filler, no word repeated 3+ times in a short paragraph.
