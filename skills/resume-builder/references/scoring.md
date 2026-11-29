# Scoring

## Keyword matrix

Per variant, 25 to 30 terms from 10 to 15 live job descriptions. Weight 2 if most postings ask for it, 1 if frequent. Store as a list of `[label, regex, weight]`, for example `examples/inputs/keywords_ai_pm.json`.

`python -m agents.resume_builder score <resume> <keywords.json> --original <old resume>` prints coverage, missing terms and the lift over the original.

## Rubric

| Dimension | Weight | How to score |
|---|---|---|
| ATS keyword match | 35% | coverage from the score command |
| Must-haves | 25% | share of must-haves the resume proves with evidence |
| Recruiter readability | 15% | every bullet clear to a non-expert in 30 seconds |
| Hiring manager depth | 25% | specific, measured, defensible bullets with the right vocabulary |

Always score the original too.

## Gap report

List what the postings repeat that the candidate cannot truthfully claim, with a concrete way to close each (a project, a certification, an interview framing). Keyword coverage gets past the filter; honesty about gaps wins the interview.
