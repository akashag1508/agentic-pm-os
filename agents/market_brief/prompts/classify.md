# Classify and rank items

For each item, return `id`, `section` (industry, regulation, ai, physical_ai, agents, pm_craft, vc_research), `importance` (1 to 5) and `tags` (companies, regions, product areas).

- Score importance against the reader profile, not general newsworthiness.
- A competitor move, a regulation with a date, or a pricing change scores high.
- Vendor newsroom items keep `vendor_claim: true`.
- Use only what the item text says. If the text is too thin to judge, score 1.
