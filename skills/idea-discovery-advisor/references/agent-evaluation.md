# Agent evaluation

Two jobs: (A) judge whether an idea should be an agent product and how to build it, and (B) judge whether an existing agent, tool or workflow actually works.

## Contents
1. What businesses actually buy from agents (five principles)
2. Agent-fit test (7 criteria)
3. Recurring agent patterns (11 shapes with demand counts)
4. Crew design and the human gate
5. Pricing models for agent products
6. Agent quality review (for existing agents)
7. Build versus buy versus platform risk
8. Agent idea verdict checklist

## 1. What businesses actually buy from agents

Businesses pay for an outcome they can check, not for an agent.

| Principle | User mindset | Buyer mindset | Build implication |
|---|---|---|---|
| Outcome beats tool | "Just get my invoices chased" | Pays for hours saved or revenue recovered, not seats | Price per pack, per role, per resolution or per recovered rupee |
| Trust is the bottleneck | "Will it embarrass me with a client?" | Needs an audit trail before anything goes out | Approval gates, run logs and a QA agent are product features |
| Distribution lives where the work lives | Already on WhatsApp, Gmail, Sheets, Slack, Tally | Will not adopt a new dashboard | Interface is the channel they already use; web app second |
| Memory is the moat | Hates explaining context twice | Switching cost grows with every run | Client file, exception rules and voice profile compound; models do not |
| Accuracy has a price | Forgives a bad draft, never a wrong number | One wrong payment match costs more than a month's fee | Pick jobs where the agent drafts and a human signs; publish precision |

Three structural patterns: **service first, software later** (sell the outcome by hand, the repeated steps become the product); **same engine, many buyers** (one research-draft-check-deliver crew pointed at different domains); **India as the lab, global as the market** (cheap pilots and WhatsApp-native feedback in India, 5 to 10x pricing for the same workflow in the US, UK and Gulf).

## 2. Agent-fit test

An idea passes when the work:
1. **Repeats** (daily, weekly or per transaction, not one-off)
2. **Has several steps** (otherwise it is a prompt or a feature)
3. **Has digital inputs** (PDFs, emails, portals, exports, messages)
4. **Produces checkable output** (a match, a draft, a filled form, a booked slot that can be verified)
5. **Tolerates draft-then-approve** (a human can review before harm)
6. **Has realistic data access** (credentials, exports or APIs the buyer will actually share)
7. **Carries a bounded cost of error** (a mistake is recoverable and its cost is capped)

Failing 5, 6 or 7 is usually fatal. Failing two or more of any: not an agent product; evaluate as software, a service or a content play.

## 3. Recurring agent patterns

Common shapes seen across public demand signals. Map every agent idea to one or more; a shared pattern means a shared engine.

| Pattern | What the agent does |
|---|---|
| Document intake to system of record | Read PDFs, photos, emails; post clean entries into Tally, QuickBooks, ERP, EHR, CRM with an exceptions queue |
| Outsourced labour replacement | Do what Upwork and Fiverr freelancers are paid for: data entry, lead lists, listings, catch-up books |
| Denials, disputes and appeals | Read the rejection, check policy or law, draft the appeal with deadlines tracked |
| Portal work without APIs | Operate payer portals, GeM, marketplace dashboards, legacy ERPs by browser |
| Speed to lead | Respond, qualify and book within minutes; log to CRM |
| Reconciliation and mismatch hunting | Match two sources and explain every gap (bank, GSTR-2B, payouts) |
| Regulatory deadline documentation | Inventories, assessments, evidence packs forced by a dated mandate |
| Voice and messaging front desk | Answer calls and WhatsApp, book and route, in local languages |
| Chasing humans for missing inputs | Follow up until documents or payments arrive |
| Professional drafting with sign-off | Notices, contracts, bids, replies drafted for a professional to approve |
| Eval and governance of agents | Measure, audit and certify that agents work |

Demand tends to concentrate in back-office paperwork in regulated, document-heavy industries (healthcare billing, accounting and tax, legal and compliance).

## 4. Crew design and the human gate

Default crew, reusable across ideas: **lead agent** (plans, routes), then **researcher or parser** (extracts, retrieves), then **drafter** (produces the output), then **QA agent** (checks against rules, golden set, confidence), then **human approval gate** with a **run log** and **memory** (client file, exceptions, edits).

For every agent idea, specify:
- What the agent does versus what the human must own (deciding, signing, sending to customers, data consent).
- Where the human gate sits and what the approver sees (diff, citations, confidence).
- Surface: WhatsApp, Gmail, Telegram, Sheets, Slack, Tally add-on, API, MCP server.
- State: Postgres or similar; memory that compounds per client.
- The hardest constraint (the one thing that, if unsolvable, ends it). Attempt it in week one.

**2-week build template:** First, 3 user interviews, map the workflow, collect 20 to 30 real past cases with the human's actual output as a golden set. Then build the crew with approve-before-send, run in shadow mode for 5 working days on live inputs, score against the golden set. Proof bar example: 20+ live drafts, 70 to 80%+ approved with light or no edits, task time cut by a named multiple, client pays the run fee or gives a written referral.

## 5. Pricing models for agent products

Moving from hours to fixed sprints, retainers and per-result fees (Intercom Fin and Sierra price per resolution).
- Per outcome: per resolution, per notice, per booked meeting, per matched transaction.
- Share of money recovered: fee plus a percentage. Cleanest when trust is low; buyer pays only when it works.
- Per client per month through a channel partner (e.g. per GST client via a CA firm).
- Setup fee plus monthly run fee for custom builds.
- Value-based anchor: price at 10 to 25% of the measurable value delivered; check against the salary or freelancer cost replaced.

Value ladder for service-led agent businesses: free teardown content, then free self-serve scorecard, then $49 to $199 blueprints and eval packs, then $1,500 to $5,000 paid diagnostic, then $5,000 to $6,000 fixed build sprint, then $1,500 to $3,500 monthly managed retainer, then outcome-based pricing once metrics are proven, then multi-tenant product from the most repeated pattern.

## 6. Agent quality review (existing agents, tools, workflows)

Use when the user asks to evaluate an agent they built, a vendor tool, or a workflow. Verdict: Ship / Ship with guardrails / Fix then re-test / Kill.

| Dimension | What to measure | Typical bar |
|---|---|---|
| Task success | Share of real cases completed end to end correctly | Set per task from the golden set; report with n |
| Precision on golden set | Correct outputs ÷ outputs produced; also recall where misses matter | Report both; say which error type costs more |
| Draft acceptance | Share approved with light or no edits | 70 to 80%+ for drafting agents |
| Edit distance | How much the human changes | Under about 25% for content agents |
| Harmful error rate | Incorrect number, recipient or action | Near zero for anything sent externally; any occurrence is a blocker |
| Cost per task | Model, tools, channel, human review minutes | Below the price and well below the human cost replaced |
| Latency | Time to usable output | Fits the workflow (minutes for speed-to-lead) |
| Robustness | Messy inputs, missing fields, unusual formats | Graceful exception queue, not silent failure |
| Security and safety | Prompt injection, PII leakage, tool misuse, over-permissioned credentials | Red-team before external use |
| Observability | Run logs, traces, citations, replay | Every output traceable to inputs |
| Drift plan | Nightly or weekly golden-set replay, regression alerts on prompt or model change | Exists before launch |
| Adoption | Usage at 30 and 60 days after go-live | 50%+ still in use at 60 days |

Method: build or request a golden set from real historical cases (not synthetic first); run in shadow mode beside the human; calibrate any LLM judge against human labels before trusting it; segment errors by failure mode; separate model problems from labelling or spec problems before proposing fixes; rerun after every change.

Kill signals for an agent: harmful errors that the human gate cannot reliably catch; acceptance stuck below threshold after two iteration cycles; cost per task above the price; buyers refuse the data access it needs.

## 7. Build versus buy versus platform risk

- **Product or feature?** If a platform team (Meta, Google, OpenAI, Microsoft, Tally, Shopify, Zapier, n8n) could build it in a sprint from a one-page brief, it is a feature. Check their last 6 months of launches. Example: Meta's Business Agent for Indian small businesses (Jul 2026) made basic WhatsApp catalog Q&A free.
- **Workflow tools are cheap now** (n8n, Make, Zapier Agents, Relevance AI with agent nodes at $20 to $50 a month). Building is not scarce; trust, vertical case studies, data access and distribution are.
- **Generic AI automation agencies are crowded.** Narrow vertical retainers and eval-led readiness gates hold up better.
- **Legal risk in scraping and platform terms** (e.g. LinkedIn's case against Proxycurl, Jul 2025). Check before building on someone else's data.

## 8. Agent idea verdict checklist

Before giving a verdict on an agent idea, confirm you have stated:
- Pattern(s) it maps to and whether it reuses the shared crew kit or evals core
- Agent-fit result (7 criteria)
- Who signs the output and why the error cost is bounded
- Data access path and whether buyers will grant it
- The eval metric, golden set source and the shadow-mode proof bar
- Pricing unit and the human cost it replaces
- Platform absorption risk with the nearest platform named
- Employment conflict flag if the idea touches a conflict domain listed in founder-context.md
