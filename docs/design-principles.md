# Design principles

## 1. A person approves every output

Agents draft. People decide. Every agent ends at the review gate with a `REVIEW.md` that lists what it checked and what still needs a human eye. Write actions (create a ticket, send mail) refuse to run until the run is approved. This keeps accountability with the person who signs, and it makes the agent safe to run on a schedule.

## 2. Guardrails live in code, not in the prompt

Prompts ask nicely. Code enforces. Each agent carries hard checks that run every time:

| Agent | Guardrail |
|---|---|
| Market brief | Undated items dropped; writer cites item IDs, never links; numbers must appear in the source; HTML allowlist |
| PRD writer | Fixed sections, verb first requirements, milestone and acceptance row per requirement |
| Jira writer | Scope is mandatory; thin input becomes a placeholder |
| Idea Discovery Advisor | Gate beats score; Go needs an independent payment signal; ledger entries land only after approval |
| Connectors | Warehouse is read only; writes need approval |

## 3. Eval first

Each method has a test before it has a prompt. The evals cover the rules (date windows, scoring, verdicts), the failure paths (the QA gate must drop a number that is not in the source), and the guardrails (writes without approval must raise). `make test` runs them all.

## 4. Data, judgment and decision stay separate

- **Data** has a named source, window and denominator. Agents compute it.
- **Judgment** (an insight, a so what, an idea) is labelled as a draft for the reviewer when the agent cannot source it.
- **Decisions** (ship, launch, send) belong to a named person and are recorded in the review gate.

An agent never blends the three in one sentence without saying so.

## 5. Ask, never invent

When an input is missing (scope, geography, a baseline), the agent stops and asks one short list of questions, or logs the gap as an open question when told to proceed. Placeholders stay placeholders.

## 6. Small, readable modules

Each agent is a few short Python files a product manager can read and change. Standard library first; three third party packages in total.
