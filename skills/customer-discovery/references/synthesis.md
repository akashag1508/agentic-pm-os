# Synthesis and decisions

## Source inventory

| Source ID | Type | What it covers | Period | Known gaps |

Note partial exports, truncated files, AI generated summaries and speakers who may be your own staff. A summary of calls is secondary evidence: spot check quotes and counts against transcripts before they reach a leader.

## Evidence ledger (CSV)

`obs_id,problem_id,customer,role,segment,source_id,source_type,claim_type,quote,stated_ask,situation,struggle,job,workaround,cost,date,arr`

- source_type: interview, call, ticket, survey, usage, crm, sales, market
- claim_type: fact, reported, inference
- customer: one spelling per account, parent account preferred
- arr: account value once known, else blank

Run `python scripts/evidence_count.py ledger.csv` for distinct customers, grade, source types, segments and ARR per problem. Inference rows stay out of the counts.

## From ask to job

| Stated ask | Digging question | Underlying job |
|---|---|---|
| "Give us an export" | Where does the file go next? | Make this data match our system of record |
| "Add more alerts" | What did you miss last month? | Find the problems that need attention before they escalate |

Job statement: "When [situation], I want to [motivation], so I can [outcome]." Include the emotional and social side (trust, fairness, looking credible to a boss) when evidence shows it.

## Reading between the lines

Look for: workarounds, spreadsheets and manual steps; emotion and repetition; who is blamed; what they stopped doing; what renewals and escalations cluster around; what nobody mentions. Mark each reading as Inference with the observation behind it and a way to test it.

## Pressure test

Before ranking, answer for each leading theme:

- Which evidence points the other way?
- Is one account, one loud person, one incident or one salesperson driving it?
- Who is absent from the sample?
- Would it survive removing the largest customer?
- Is it a product gap, or training, configuration, process, price or expectation?
- What other cause explains the same observations?

## Platform view

Draw an opportunity solution tree: company outcome, then problems, then sub problems, then candidate solutions with one test each. Compare several solutions per problem.

## Ranking

Rate High, Medium or Low with one line of reason for each: reach (distinct accounts and segments), severity (cost of the struggle), commercial signal (deals, renewals, ARR counted once per account), strategic fit, platform reuse, confidence. Combined scores hide weak evidence, so show the columns.

Sort into Must have, Good to have, Watch.
