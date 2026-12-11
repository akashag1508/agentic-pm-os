# CLAUDE.md: how to work in Agentic PM OS

Every agent, skill, subagent and command in this repo follows one loop: take input, give output, learn from feedback, change the code or skill, publish to GitHub. Nothing learned stays only on one laptop.

## 1. Routing: request to skill to agent

| Request | Skill (method) | Runnable agent |
|---|---|---|
| idea, kill test, evaluate, what to build, opportunity, sweep, judge | `skills/idea-discovery-advisor` | `python -m pmos idea new / eval / approve` |
| market brief, competitor digest | `skills/market-intelligence` | `python -m pmos run market_brief` |
| Jira ticket, epic, story | `skills/jira-tickets` | `python -m pmos run jira_writer` |
| customer discovery, interviews, survey, voice of customer, feedback themes, win/loss, problem statements | `skills/customer-discovery` | skill plus `scripts/evidence_count.py` |
| PRD, requirements | `skills/prd-writer` | `python -m pmos run prd_writer` |
| resume | `skills/resume-builder` | `python -m pmos run resume_builder` |
| deck, slides | `skills/deck-builder` | skill only |
| spreadsheet, model, numbers | `skills/data-modeling-standard` | `python -m pmos run model_check` |
| any writing | `skills/writing-standard` | `python -m pmos run writing_linter` |

Read the skill's SKILL.md before doing the task. Claude Code subagents and slash commands live in `claude/`.

## 2. Private data stays private

This repo is public. The user's own material (founder profile, real idea ledger, idea cards, real inputs) lives in the private folder named in `pmos.local.json` (gitignored). When that file exists, read `founder-context.md` and the ledger from there, and write runs there. Never copy private content into this repo. The blank templates in `skills/*/references` stay blank.

## 3. The feedback loop (every skill, agent, subagent and command)

When the user gives feedback, an instruction, a rule, or edits an output:

1. **Log it** in `skills/<skill>/feedback.md` in the user's words, status open.
2. **Apply it** to the skill, its references, the agent code or the subagent or command file. Keep the method intact unless the user changes it.
3. **Lock it in** with an eval in `evals/` when the feedback is a rule (a threshold, a format, a verdict rule).
4. **Check it:** `make test`, the writing linter on changed docs, and `python evals/sanitization_scan.py`.
5. **Mark it applied** in the feedback log with the date, the change and the files.
6. **Publish:** the Stop hook (`.claude/hooks/sync.py`) commits and pushes after every turn once the privacy scan and tests pass. Run `python -m pmos sync` to sync by hand.

The user's own feedback is the approval; apply it in the same session. Changes Claude proposes on its own go to the feedback log as "proposed" and wait for a yes.

## 4. Rules for every output

- No em dashes or en dashes; ranges use "to". No checkboxes. Plain, short, specific.
- Never invent data, names or numbers. Missing input means one short list of questions.
- Every agent stops at its review gate. Writes (tickets, mail, ledger rows) need approval.
- No employer, customer or personal details in any file in this repo.
