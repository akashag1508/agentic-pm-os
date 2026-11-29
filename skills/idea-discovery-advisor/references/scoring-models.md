# Scoring models

Five models, each for a different decision. Never mix models in one ranking. All inputs are 1 to 5, where 5 is always better (inverted factors such as effort and competition are converted with 6 minus the raw value). Every score needs a one-line rationale per parameter; a number without a reason is not a score.

## Contents
1. Idea score /100 (default for any single idea or a shortlist)
2. Cluster score /60 (opportunity hunts)
3. Option score /25 (expansions)
4. Service model score /25 (agency and consulting offers)
5. Signal score 1 to 5 with flags (research sources)
6. Beachhead score /50 (segment choice)
7. Agent-fit test (pass/fail gate, see agent-evaluation.md)
8. Calibration and sensitivity rules

## 1. Idea score /100

Weighted score = sum of (score × weight) ÷ 5. Weights total 100. Tuned for a solo founder with a full-time job: proving demand and revenue fast matters more than market size at this stage. Upside ceiling (Low, Medium, High, Very high) is judged separately and always reported.

| Parameter | Weight | What a 5 means | What a 1 means |
|---|---|---|---|
| Pain severity | 10 | Urgent, costly, emotionally charged | Mild annoyance, "nice to have" |
| Need and demand evidence | 10 | People already pay or run workarounds today | No one has tried to solve it |
| Usage frequency | 6 | Daily or weekly | Once in years |
| Willingness to pay | 10 | Clear budget owner, price accepted without friction | Expects it free |
| Market size | 6 | Lakhs of buyers or a large B2B budget pool | A few hundred buyers |
| Competition openness | 7 | Few credible alternatives in this segment | Crowded with funded players |
| Moat potential | 6 | Data, network or compliance advantage compounds | Pure integration work |
| Founder fit | 8 | The founder's skills, network, lived experience are a direct edge | No edge (see founder-context.md) |
| Build ease | 6 | MVP in one or two build days | Months of build |
| Build cost | 4 | Under Rs 25k to first paying users | Large upfront spend |
| Time to first revenue | 6 | Paid within 2 to 3 weeks | 6+ months |
| GTM ease | 7 | Reachable through channels the founder already owns | Cold outreach to strangers only |
| Regulatory and legal risk | 5 | Minimal licensing, liability or data exposure | Licence needed or high liability |
| Platform risk | 4 | Unlikely to be absorbed by OpenAI, Google, Meta or incumbents | A platform could ship it as a checkbox |
| Execution risk | 5 | Solo-buildable, few partner dependencies | Many moving parts and partners |

Bands: 75+ strong, 70 to 75 competitive with the active list, 60 to 70 park or narrow, under 60 no-go unless it is pure content or learning.

**Upside re-weight check.** Recompute with market size and moat doubled and build ease, build cost, time to revenue halved. If the rank changes by 2+ places, say so: it means the idea is a bigger but slower bet.

## 2. Cluster score /60 (opportunity hunts)

Score = 3 × frequency + 2 × urgency + 2 × willingness to pay + 2 × agent fit + founder fit + reachability + (6 minus competition).

| Factor | 5 means |
|---|---|
| Frequency | Many independent sources (blend distinct domains and raw signal count, average of two 1 to 5 bins, so investor-heavy clusters are not over or under counted) |
| Urgency | Deadline, penalty, lost revenue or regulatory date |
| Willingness to pay | Spend signals, priced alternatives, outsourced labour already bought |
| Agent fit (or build fit for non-agent ideas) | Passes all 7 agent-fit criteria |
| Founder fit | Direct edge from founder-context.md |
| Reachability | The founder can name the channel and first 10 buyers |
| Competition (raw) | 1 = open field, 5 = funded leaders |

Rank by demand evidence first; founder fit has the smallest weight by design so the ranking reflects the market, not the founder's preferences.

## 3. Option score /25 (expansions)

Composite = (3 × revenue + 2 × learning + 2 × content + 2 × fit + (6 minus effort)) ÷ 2. Effort: 1 = a weekend, 5 = months. Also record weeks to first revenue, the agent skill it teaches, the content angle and the moat.

Weights favour revenue because the goal is compounding assets. 20+ is a strong option, 17 to 20 worth keeping, under 15 drop.

## 4. Service model score /25

Composite = 2 × revenue + 2 × fit + ease (6 minus effort). Every service model must name its productisation path (what repeated steps become software), or it scores ease and fit only.

## 5. Signal score for research sources

Run the first-principles filter first:
1. Does it contain a data point, finding or argument a builder or investor would not already know from Twitter and TechCrunch?
2. Does it point to a specific opportunity: a gap, a wedge, a named market, a quantified problem?
3. If true, would it change a decision on where or what to build?
4. Is it specific enough to act on?

Fail all four: score 1 or 2. Pass two or more: 3 or higher by strength.

| Score | Label | Meaning |
|---|---|---|
| 5 | Asymmetric | Original data, proprietary survey or non-consensus insight; clear opportunity or threat. Read now |
| 4 | High | Strong argument or solid data, vertical angle, actionable. Read this week |
| 3 | Medium | Familiar ground with one specific useful area |
| 2 | Low | General commentary, light on data |
| 1 | Very low | Press release, recap, recycled insight |

Flags (suffix, multiple allowed): (C) contrarian, (D) relevant to the user's focus domain, (G) gap with no obvious incumbent, (A) asymmetric and under-cited, (N) non-AI but high signal. Asterisk (*) when scored from a paywalled preview. Example: 5(A)(G), 4(D)(C).

## 6. Beachhead score /50

Score each candidate segment 1 to 10 on: pain intensity, willingness to pay, reachability, expansion potential, competitive intensity (10 = no direct competitors). Highest total is the beachhead. If the top two are within 3 points, pick the one the founder can reach this month.

## 7. Agent-fit test

Pass/fail gate before any agentic idea is scored. Seven criteria in agent-evaluation.md. Failing two or more means it is not an agent product; evaluate it as software or a service instead.

## 8. Calibration and sensitivity rules

- **State who scored.** Scores are judgment calls. Say which parameters rest on verified evidence and which on estimates.
- **Founder fit bias.** Founder fit favours options that match the founder's background. When such an option tops a list, check whether demand evidence alone would still rank it there.
- **Gate beats score.** A high score with a failed critical question is a no-go.
- **Tie-breaker.** Within 3 points, the faster paid signal wins.
- **Evidence thinness.** If a score leans on fewer than 3 independent sources, or mostly on funding signals, flag it in the review caveats.
- **Do not double count.** Market size and frequency often overlap with demand evidence; score each on its own definition.
- **Re-score on new evidence.** Interviews, paid pilots and competitor launches change scores. Record the change and the reason in the ledger.
