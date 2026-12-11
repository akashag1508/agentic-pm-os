# JD research and scoring

## Pull job descriptions

Per variant, 10 to 15 live postings at the target level, from the target companies and geographies (company career pages and public job boards). For each capture: company, title, level, years asked, must-haves, nice-to-haves, exact phrases for outcomes and skills, and anything the candidate cannot claim.

If the user provides their own JD analysis (role archetypes, must-haves, good-to-haves), merge it. Their must-have list becomes the must-have dimension in scoring.

## Keyword matrix

Per variant, 25 to 30 terms. Weight 2 if most postings ask for it, 1 if frequent. Store as a list of `[label, regex, weight]`, for example `examples/inputs/keywords_ai_pm.json`.

`python -m agents.resume_builder score <resume> <keywords.json> --original <old resume>` prints coverage, missing terms and the lift over the original.

## Rubric

| Dimension | Weight | How to score |
|---|---|---|
| ATS keyword match | 35% | coverage from the score command |
| Must-haves | 25% | share of must-haves the resume proves with evidence, not just names |
| Recruiter readability | 15% | every bullet clear to a non-expert in 30 seconds |
| Hiring manager depth | 25% | specific, measured, defensible bullets with the right vocabulary |

Always score the original too, so the user sees the lift.

## Gap report

| Gap | Seen in | Close it by |
|---|---|---|
| e.g. hardware or device ownership | device roles | target the software and AI roles at those companies |
| e.g. vision language models in production | applied AI roles | a small project with an eval harness |
| e.g. hands-on agent frameworks | agentic roles | a public repo with working agents |
| e.g. P&L ownership | platform roles | a bridge story from adjacent pricing work |

Keyword coverage gets past the filter. Honesty about gaps wins the interview; never hide a gap behind wording.
