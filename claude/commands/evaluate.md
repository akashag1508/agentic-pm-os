---
description: Full evidence-first evaluation of an idea with scorecard, gates and red team
argument-hint: <idea, or path to an idea folder>
---
Use the idea-discovery-advisor skill in Mode B (Full Evaluation) on: $ARGUMENTS

1. Create `ideas/<slug>/` from `skills/idea-discovery-advisor/assets/workspace-template/ideas/_template` if a workspace exists.
2. Delegate evidence gathering to the opportunity-researcher subagent.
3. Run the stages, then delegate scoring to idea-scorer.
4. Before writing any Go verdict, delegate to red-team-critic and fold its findings in.
5. Write the full report to `ideas/<slug>/report.md` and append the ledger line.
