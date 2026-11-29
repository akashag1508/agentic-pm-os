# Research playbook

How to research so the output changes a decision. Four methods: evidence harvest (opportunity hunts), market sweep (sources and trends), voice-of-customer mining (comments, reviews, forums), competitive teardown (summarised here, full in Stage 12 of evaluation-framework.md).

## Contents
1. Research principles
2. Method 1: Evidence harvest and clustering
3. Method 2: Market intelligence sweep
4. Method 3: Voice-of-customer mining
5. Method 4: Competitive teardown (short form)
6. Source map
7. Research honesty block

## 1. Research principles

- **Macro to mezzo to micro, never skip.** Category forces, then which buyer feels it most and what they spend today, then one person's actual workflow and words. The mezzo layer tells you who to interview.
- **Hunt for the edge, not the consensus.** Every finding should answer at least one of: Where is money flowing that has not yet become a product? What pain can now be solved that nobody has built for? What works in one industry and is missing in another? What assumption is data quietly disproving? What is the 12 to 36 month shift and who captures it?
- **Disconfirm on purpose.** For every thesis, run at least one search designed to kill it (e.g. "[category] failed", "[competitor] free feature", "[platform] launches [feature]").
- **One query per entity.** Search each competitor, regulation or claim separately. Blended queries return shallow results.
- **Dates matter.** Prefer the last 6 to 12 months. Record the date of every signal. Market reports lag 12 to 18 months; job posts, conference abstracts and practitioner complaints lead.
- **Weak signals.** Sudden hiring for a skill, conference sessions that filled 6 months ago, top practitioners complaining before it is a published pain point.
- **AI is the main lens, not the only one.** Keep high-signal non-AI findings (flag N).

## 2. Method 1: Evidence harvest and clustering

Use for "find opportunities in X" or "what should I build".

**Step 1. Harvest by source family.** Run searches across families so no single source type dominates:
- Communities: Reddit, Hacker News, Indie Hackers, niche Slack and Discord
- Social and video: X, LinkedIn, YouTube (comments as well as videos)
- Investors: YC Requests for Startups and recent batches, VC theses, funding rounds
- Reviews and marketplaces: G2, Capterra, app store complaints, Upwork and Fiverr demand (outsourced labour = budget already spent)
- India: Inc42, YourStory, MSME and CA communities, government portals
- Regulation and research reports: deadlines, mandates, penalties
- Consumer and prosumer pain

**Step 2. Log every signal.** One row each:

| Field | Values |
|---|---|
| ID | family-number |
| Source type, URL, date | |
| Access | opened (page read) or snippet (search result only) |
| Segment | solo, SMB, mid-market, enterprise, consumer |
| Geo | US, India, UK/EU, Gulf/SEA, global |
| Sector, function, workflow | the specific job being done |
| Signal type | stated pain, workaround in use, money already spent, intent to switch, hiring post, funded startup, regulatory deadline, stat |
| Evidence | the fact, with number |
| WTP hint | price, hours, salary replaced, penalty |
| Agent or build fit | 1 to 5 |
| Angle | what the product would do |

Use `assets/evidence-log-template.csv` when producing a file.

**Step 3. Cluster and count.** Merge duplicates into problem clusters (buyer + workflow + sector). Frequency = number of independent sources, blended with raw count.

**Step 4. Fit test.** Agentic ideas: 7-point agent-fit test. Others: can it be solved with a checkable output and realistic data access?

**Step 5. Rank** on the /60 cluster model.

**Step 6. Report the evidence breakdown before the ranking:** counts by signal type, segment, geography, function. Then the recurring patterns (reusable product shapes). Then limits.

**Step 7. Review the top picks in depth** with the close review template (output-templates.md).

**Step 8. Converge:** what to build first, the portfolio, what to skip and why, review caveats (which ranks rest on thin or unverified evidence), open questions for the user.

## 3. Method 2: Market intelligence sweep

Use for "what's happening in X", trend scans, "what should I read". Reader: a technically fluent senior AI PM who discards weak insight immediately.

**Sources (search each for the last 6 to 12 months, more than one piece per source):**
- Tier 1: a16z, Sequoia, Goldman Sachs Insights, Air Street / State of AI, McKinsey Global Institute and QuantumBlack, Stanford HAI AI Index
- Tier 2 (product, SaaS, business models): CB Insights, Bessemer Atlas, Iconiq Growth, First Round Review, Menlo Ventures, Lightspeed, Greylock, Redpoint, Insight Partners
- Tier 3 (research depth): Accenture Research, BCG Henderson Institute, Capgemini Research Institute, IBM IBV, Deloitte AI Institute, Morgan Stanley
- Tier 4 (operators): YC blog and RFS, Accel, General Catalyst, Conviction, Altimeter, Kleiner Perkins
- Tier 5 (geography): Peak XV, Blume (Indus Valley report), Atomico (State of European Tech)

**Domains to sweep (cast wide, filter hard):** AI business model change (pricing, margins, NRR, AI-native versus augmented, services being rebuilt, agents in production versus demo-ware); computer vision and surveillance (smart city, retail, industrial inspection, privacy-preserving CV, ALPR, dashcam and bodycam ecosystems, drones); hardware and deep tech (edge silicon, on-device versus cloud economics, robotics, sensor fusion, 5G, AR, batteries); developer infrastructure (orchestration, evals, observability, labelling, synthetic data, AI security, MCP and API middleware); fintech; edtech; e-commerce and quick commerce; healthcare ops; logistics, fleet and mobility; enterprise ops (HR, legal, procurement, support, real estate); geographies (India, SEA, Middle East, UK/EU, Africa); non-AI high signal (climate, biotech, space, quantum).

**Per item:** title, publisher, date, summary (2 to 3 sentences: finding, the data point, the implication for building or investing), opportunity signal (one sentence or "None identified"), link, score with flags, tags.

Tags. Domain: AI, Vision, Surveillance, Hardware, DeepTech, Fintech, EdTech, Ecomm, Health, Logistics, Fleet, Legal, SaaS, Infra, Consumer, Industrial, RealEstate, HR, Climate, Biotech, Space, Quantum, Robotics, Mobility, CryptoWeb3. Technology: Agents, LLM, EdgeAI, RAG, Multimodal, ComputerVision, Sensors, 5G, Silicon, MLOps, DataLayer, Security, AR. Business: BizModel, Pricing, GTM, B2SMB, Vertical, Platform, API. Opportunity: Build, Invest, Gap, GeoArb, Contrarian, DomainRelevant, NonAI. Reader: Founder, Investor, Operator, PM, Tech, Consultant.

Sort by score descending, then date descending. Paywalled: title, publisher, date, link, "Paywalled. Based on preview:", score with asterisk. Do not pad to hit a count; every row must be worth opening.

**After the table:**
- Section A, Top must-reads (5-scored only): one paragraph each on what it means for building or investing now, with the opportunity signal.
- Section B, Emerging opportunity map (7 to 10): the opportunity in one sentence, evidence by row number, size or urgency signal, who is best placed (solo founder, funded startup, incumbent, investor, consultant), horizon (now 0 to 18 months, near 18 to 36, horizon 36+).
- Section C, Watch list (5 to 8): early signals seen across several sources but thin; one sentence each on why.

Calibration anchors: 5(A)(G) is a buyer survey showing which SaaS categories are being cancelled for AI replacements, by category. 4(D) is a vertical penetration gap with no dominant vendor. 1 is "AI is transforming every industry" with no data.

For a sweep too large for one chat, say so and recommend a deep research run with this protocol, then bring the output back for scoring and synthesis.

## 4. Method 3: Voice-of-customer mining

Use when the question is "what do these people actually want or fear" (audience research, product demand, content strategy).

1. **Define the dataset:** channels, subreddits, review pages, app store listings. State the count and how it was sampled (top by likes, all questions and requests, every substantive comment in low-volume sources).
2. **Segment the speakers** by who they are (stage, age band, experience, geography, language) before reading for themes.
3. **Code into buckets:** fears and pain points, explicit requests, objections and distrust, language patterns (the exact words, which become messaging), willingness-to-pay hints, unanswered questions.
4. **Weight properly:** likes as weight where volume is high; frequency where likes are low. Quote short evidence with its count.
5. **Rank themes** by weighted evidence, with one insight line each.
6. **Map to the funnel or product:** which segment, which stage, which offer. Name the least-served segment with the highest fit.

Listen for emotional language ("hate", "always", "never", "wish"), specific numbers (time, money, frequency), unsolicited product requests ("I wish someone would just..."), detailed workarounds.

## 5. Method 4: Competitive teardown (short form)

For each relevant competitor: what it does and does not do, pricing page and who it targets, funding and investors, current hiring, pricing changes in 12 months, 3-star reviews and "alternative / vs / leaving" searches. Output a gap table: rows are customer outcomes, columns are competitors, cells are delivers / partial / not at all. Empty across all = opportunity; empty only for the cheapest accessible player = wedge. Always ask what the nearest platform (Meta, Google, OpenAI, Microsoft, Tally, Shopify, the marketplace itself) has shipped in the last 6 months. Full method: Stage 12.

## 6. Source map

| Question | Best sources |
|---|---|
| Is the pain real and paid for? | Upwork/Fiverr listings, G2/Capterra negative and 3-star reviews, Reddit and HN threads, job posts for the role being replaced |
| Is there budget? | Pricing pages of partial solutions, agency rates, salaries of the role replaced, penalties and fees |
| Why now? | Regulatory notices and deadlines, platform launches and API changes, cost curves, dated adoption data |
| Who else is building? | Crunchbase, YC batches, Product Hunt, LinkedIn hiring, competitor changelogs and docs |
| Is it big? | Bottom-up: count buyers × realistic ACV; government and industry registries for counts |
| India specifics | Inc42, YourStory, MCA/GST/MSME data, ICAI and CA communities, Blume Indus Valley report |
| What do users say? | YouTube comments, Reddit, app reviews, LinkedIn comments, support docs |

Known access limits: Reddit often blocks direct fetching (use search results and quote as snippets); some news sites block fetch (ask the user to paste); some review sites need login. Say so when it happens.

## 7. Research honesty block

End every research output with a short block:
- Sources opened versus snippets only
- What was blocked or thin, and how that skews the result (e.g. US sources outnumber India 2.5 to 1)
- Which numbers are prior knowledge or estimates
- What would most change the conclusion if checked next
