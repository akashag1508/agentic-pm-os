# Architecture

Five layers. Skills hold the standards. Agents run the workflows. Connectors bring in live data. A person reviews every output before it ships.

```mermaid
flowchart LR
  subgraph S[Skills layer: reusable standards]
    S1[writing-standard]
    S2[data-modeling-standard]
    S3[market-intelligence]
    S4[jira-tickets]
    S5[prd-writer]
    S6[deck-builder]
    S7[resume-builder]
    S8[idea-discovery-advisor]
  end
  subgraph C[MCP connector layer]
    C1[Jira]
    C2[Confluence]
    C3[Microsoft 365]
    C4[Data warehouse]
    C5[Feeds and web]
  end
  subgraph A[Agent layer: workflows with built-in checks]
    A1[market_brief + QA gate]
    A2[jira_writer]
    A3[prd_writer + template lint]
    A4[resume_builder + scorer]
    A5[writing_linter]
    A6[model_check]
    A7[idea_advisor + verdict rules]
  end
  G{Human review gate}
  subgraph O[Outputs]
    O1[Market brief email]
    O2[Ticket, PRD, resume]
    O3[Verdict card and ledger entry]
    O4[Model check report]
  end
  S --> A
  C --> A
  A --> G
  G -->|approved| O
  G -->|changes| A
```

## How a run flows

1. The agent loads its skill (the method and the writing rules).
2. It reads data through connectors. Reads run freely. Writes never run on their own.
3. It runs its own checks: the QA gate rejects numbers not in the source, the template lint blocks a PRD with missing sections, the verdict rules block a Go without evidence.
4. It writes a draft plus `REVIEW.md` and `review.json` with status "pending_review".
5. A person reads, edits and approves with `python -m agents.common.review_gate approve <run_dir> --reviewer "Name"`.
6. Only then can a write action run: create the ticket, send the brief, add the ledger entry.

## Where each piece lives

| Layer | Folder | Notes |
|---|---|---|
| Skills | `skills/` | Each folder has a SKILL.md that Claude loads, plus references |
| Agents | `agents/` | One Python package per agent, run with `python -m agents.<name>` |
| Claude Code extras | `claude/` | Subagents and slash commands, registered in `.claude-plugin/plugin.json` |
| Connectors | `connectors/` | Interface contract plus mock clients that read local fixtures |
| Review gate | `agents/common/review_gate.py` | Shared by every agent |
| Data | `data/synthetic/` | Seeded generators and generated files |
| Evals | `evals/` | Pytest checks |

## Going live

Swap a mock client for a class with the same methods that calls your MCP server. The agents do not change. Credentials stay in your MCP server config, never in this repo.
