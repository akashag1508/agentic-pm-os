---
name: data-modeling-standard
description: Operating standard for any work with numbers, data, spreadsheets or models. Covers cost, pricing, margin, unit economics, staffing and capacity models; spreadsheet builds, edits and audits; data pulls, SQL, analysis, sensitivities, break-even, payback and insight writing. Use whenever the user asks to build, fix, review, audit or explain a spreadsheet, model or dataset, or to check numbers, even if they only say "check the numbers" or "is this right".
---

# Data and modeling standard

Every number must be defensible, every assumption visible, and every model must answer a business question: at what price, scale, efficiency and capacity do we earn what margin, and when do we break even.

| Task | Reference |
|---|---|
| Any edit, or any number you will report | `references/verification.md` (always, before saying "done") |
| Sensitivities, scenarios, insight writing, metric definitions | `references/analysis-and-insights.md` |

`python -m agents.model_check` (in this repo) runs the repeatable workbook checks: error scan, snapshot and diff, stale sheet names, numbers buried in formulas.

## 1. Non-negotiables

1. **Improve, never damage.** Change nothing outside the request. If something nearby looks wrong, flag it.
2. **Never change defaults without asking.** Test with other values, then put every test input back and say so.
3. **Plan, ask, then build** for anything non-trivial: restate the ask, give the plan, list open decisions with a recommendation each, and wait.
4. **Review asks are read only.** "Review", "audit", "check" mean report findings and change nothing.
5. **Separate data from judgment from decision.** Every number is Data (named source, window, denominator), an Assumption or Judgment (labelled), or a PM decision (who, when).
6. **Label every extension.** Any extrapolation, gap fill, proxy or adjustment is marked on the sheet and named in the reply.
7. **Internal and sourced only.** No web averages or "typical industry" numbers unless asked; if you must estimate, label it and add a question for the owner.
8. **Verify before "done".** Zero formula errors, independent recalculation, scenario sweep, before and after diff, flow check, read-back. Report what you checked and what you did not.
9. **Own mistakes plainly**, at the top of the reply.
10. **Keep backups until told.** Copy a tab before restructuring it.

## 2. Workflow

1. Understand: restate the ask in two or three lines. Read the latest version, change log and questions tab first.
2. Map the flow: for every sheet you touch, what flows in, what is calculated, what flows out.
3. Plan and ask (non-trivial asks): change, why, sheets affected, risk; numbered decisions with recommendations.
4. Build: back up first, one source of truth per fact, no constants buried in formulas.
5. Verify: follow the verification reference.
6. Report: answer first, what changed, the numbers, checks, what was not verified, open questions with owners.

## 3. How to think about a model

- Design outputs backwards from the business question.
- One clear flow: inputs, logic, results, sensitivities, investment and return. Each stage reads only from the one before.
- A sandbox column for experiments, while the presented summary stays on official settings.
- Crisp main tabs, full detail in an appendix.
- Fixed vs variable cost. Rank levers by impact.
- Conservative by default, base case alongside, both labelled.
- Every material assumption becomes a question with an owner.

## 4. Things to avoid

Typed values where a link should drive the cell. Free text where a dropdown belongs. Hardcoded highlights that look dynamic. Pasted snapshots that stop matching the live model. Labels that claim something the formulas do not do. Two values for the same fact. Mixed denominators compared side by side. Fractional people.

## 5. Final check before replying

- Defaults and test inputs restored.
- No formula errors; built-in checks pass.
- Key outputs recalculated independently and matched.
- Every assumption labelled on the sheet and in the reply.
- Text references to moved cells updated.
- Reply leads with the answer, separates data from judgment, states what was not verified, and has no dashes.
