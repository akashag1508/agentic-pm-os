# Agentic PM OS

Claude skills, Python agents, MCP connectors and evals that take recurring product work off a PM's plate, from idea discovery to delivery, with a person approving every output.

## The problem

Product managers lose whole days to work that repeats: competitor reading, tickets, PRDs, resumes, checking a model before a review. The method rarely changes; only the data does. That time belongs with customers and decisions.

## Architecture

```mermaid
flowchart LR
  S[Skills: standards and methods] --> A[Agents: workflows with built-in checks]
  C[MCP connectors: Jira, Confluence, Microsoft 365, data warehouse, feeds] --> A
  A --> G{Human review gate}
  G -->|approved| O[Outputs: briefs, tickets, PRDs, verdict cards]
  G -->|changes| A
```

Full diagram and run flow: [docs/architecture.md](docs/architecture.md).

## How it works

- **Skills are reusable standards.** Each `SKILL.md` holds one method (how to write a PRD, how to kill test an idea) or one standard (writing, numbers). Claude loads them on demand.
- **Agents are workflows.** Each agent is a small Python package that follows its skill step by step and runs its own checks.
- **MCP connectors bring live data.** Agents read through a fixed interface. This repo ships mock clients that read local fixtures, so everything runs offline with zero credentials.
- **A person reviews before anything ships.** Every run ends with `REVIEW.md`. Creating a ticket or sending a brief refuses to run until a reviewer approves.

## What is inside

| Skill | Runnable agent | What it does |
|---|---|---|
| market-intelligence | `agents.market_brief` | Twice weekly digest with date checks, dedupe and a QA gate |
| jira-tickets | `agents.jira_writer` | Tickets in four modes, scope enforced |
| prd-writer | `agents.prd_writer` | Customer PRD on a fixed template, Word output, template lint |
| resume-builder | `agents.resume_builder` | Word resume from JSON, style lint, keyword score |
| writing-standard | `agents.writing_linter` | Flags dashes, AI phrasing, negative openings, repeats, checkboxes |
| data-modeling-standard | `agents.model_check` | Workbook error scan, snapshot and diff, buried constants |
| customer-discovery | skill plus `scripts/evidence_count.py` | Interviews, surveys and calls to graded problems, jobs to be done and platform opportunities |
| idea-discovery-advisor | `agents.idea_advisor` | Idea Discovery Advisor: kill test, 100 point scorecard, verdict rules, ledger comparison; plus 3 subagents and 6 slash commands in Claude Code |
| deck-builder | (skill only) | Logic first slide building in Claude |

Eight skills and seven runnable agents today, plus three Claude Code subagents (researcher, red team critic, scorer). More get added as new PM workflows prove out.

## Guardrails and evals

| Agent | Checks before handover |
|---|---|
| Market brief | Items without a machine readable date are dropped. The writer cites item IDs, never links. Numbers missing from the source are removed. HTML passes an allowlist. |
| Idea Discovery Advisor | A score without a rationale is rejected. A failed kill question or hard stop beats any score. Go needs an independent payment signal for the named segment. A new idea must beat the weakest active idea in the ledger. |
| Jira and PRD writers | Scope is mandatory. Requirements start with a verb and carry acceptance criteria. Missing inputs become questions. |
| Every agent | Writes need human approval. The warehouse connector is read only. |

The `evals/` folder holds 53 pytest checks: window rules, date checks, dedupe, the QA gate, idea verdicts, template lint, the linter rules, and the approval guard.

## Quickstart

Needs Python 3.10 or newer.

```
make setup
make demo
make test
```

No `make`? Use `./run.sh setup`, `./run.sh demo`, `./run.sh test`, or `.\run.ps1 setup` on Windows. Outputs land in `out/`. To use the skills inside Claude, see [docs/use-with-claude.md](docs/use-with-claude.md).

## Use it daily

Open this folder in Claude Code and ask in plain words ("kill test this idea", "draft a PRD from these notes"). Claude follows `CLAUDE.md`: pick the skill, run the agent, stop at the review gate.

- One command for everything: `python -m pmos list`, `python -m pmos run <agent>`, `python -m pmos idea new "Name"`.
- Feedback is never lost: it is logged in `skills/<skill>/feedback.md`, applied, tested, then pushed to GitHub by the sync hook after every turn.
- The sync hook only publishes when the privacy scan and the tests pass. Private material lives outside the repo, in the folder named by `pmos.local.json`.
- GitHub Actions runs the demo, the tests and the scans on every push.

## Repo map

```
CLAUDE.md      routing and the feedback loop for every agent
pmos/          one command for every agent, idea lab, feedback, sync
.claude/       sync hook that publishes to GitHub after every turn
skills/        eight SKILL.md folders with references and feedback logs
agents/        one Python package per agent, plus the shared review gate
claude/        Claude Code subagents and slash commands
connectors/    interface contract and mock MCP clients
data/          seeded synthetic data generators and outputs
evals/         pytest checks
examples/      sample inputs, sample outputs, linter before and after
docs/          architecture, design principles, using the skills in Claude
```

## Roadmap

- **Now:** eight skills, seven agents, idea discovery through delivery, offline demo, evals.
- **Next:** live MCP clients for Jira and Microsoft 365 behind the same interfaces, a scheduled run for the market brief, a reviewer feedback log that tunes each skill.
- **Later:** more PM workflows (release notes, stakeholder updates, experiment readouts) and an eval dashboard across agents.

## Note

All data is synthetic and generated from a fixed seed. The examples use a made up help desk product, and every company, customer and region name is a placeholder.
