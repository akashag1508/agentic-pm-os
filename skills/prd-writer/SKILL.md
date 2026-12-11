---
name: prd-writer
description: Create, update, refine or review customer-facing PRDs on a fixed template (goals, key requirements with milestones, configurations, roles and permissions, acceptance criteria checklist, scope, legal, risks, success criteria and metrics, timeline, change management, open questions, appendix). Use whenever the user asks for a PRD, requirements doc or spec for something a customer asked for, or uploads a PRD to update, tighten or review.
---

# PRD writer (customer template)

Three things combine:

1. **Structure:** the fixed template sections, in order. Never add, drop, rename or reorder a section. Empty slots say "N/A".
2. **Voice and hard rules:** `writing-standard`.
3. **Content quality:** `references/section-guide.md` says what belongs in each slot.

Runnable version: `python -m agents.prd_writer build <content.json>` writes Word and Markdown, runs the lint, and stops at the review gate.

## Modes

| Ask | Mode |
|---|---|
| A brief, notes, a ticket, a thread or an idea to turn into a PRD | Create |
| An existing PRD plus changes ("add X", "new version", "test results") | Update |
| Grooming notes, call decisions or comments against an existing PRD | Update, after a plan (see below) |
| "Refine", "tighten", "review", "what's missing" | Refine |
| Several versions of a PRD to compare | Compare |
| A flowchart to check against a PRD, or a PRD against a flowchart | Flow check |

### Naming (all modes)

Settle the feature name and one term per entity or persona first (ask, or log it). Use exactly those words everywhere, including metric and column names. A rename applies across the whole document.

### Create

1. Pull everything the input gives you, including every Word review comment and loose paragraph outside the tables.
2. Check the mandatory inputs: the originating customer ask (name or date), the customer, geography, the problem with at least one number or concrete evidence, the proposal, milestone phasing when there is more than one deliverable. Never invent numbers, owners, dates, reviewers, permissions or scope.
   - Default: if anything is missing, ask for all missing items in one short message and stop.
   - When the user says to proceed with gaps, write "To be confirmed" in the slot, log each gap as an open question, and list the gaps in the delivery message.
3. Draft the content JSON, each section per the section guide.
4. Build and fix every lint warning.
5. Source recheck: every input item lands in the PRD or in Open Questions, and every PRD claim traces back to that input or to the user.
6. Deliver with at most 3 lines in chat: open questions logged, anything needed from the user, any recheck fixes.

### Update

Plan before editing when the input is grooming notes, several changes or anything open to interpretation:

- Read the PRD, the notes and every review comment and highlight. Comments and highlights are usually open questions.
- Send the planned changes plus numbered decisions the user can answer by number, each with a recommendation, in plain words with a short example where a choice is abstract. Wait for the go.
- Include contradictions already in the PRD, with a proposed fix.
- Change only what the notes require. Keep structure, formatting and writing style. A full rebuild drops review comments and highlights, so for a minimal change, edit the document in place.

Apply the change, then check every connected section (acceptance rows, milestones, configurations, permissions, scope, risks, metrics, open questions). While the PRD is unshared, keep its version across rounds of changes. Once it has been shared, or the user asks, add a version row; never rewrite earlier rows. After sign-off, scope changes also go into Change Management. Fill test results and committed dates only from what the user shares.

### Removing a requirement

Remove it from Key Requirements, Acceptance Criteria, permissions, scope, metrics and appendix, then renumber. When the line exists in the customer source, keep one open question asking the customer to confirm, and say so.

### Refine

Pasted text: return only the refined text. Full review: a short gap list ordered by severity (hard rule breaks, leftover placeholders, missing inputs, requirements with no acceptance row, unmeasurable criteria, uncommitted dates, cross-section mismatches). Apply fixes only when the user agrees.

### Compare

Say which version is strongest and list real discrepancies (requirement, number, scope, naming) in a table. Change nothing until the user picks.

### Flow check

Give the gaps in text first: scenarios in the PRD missing from the flow, and the reverse. Draw or redraw only after that.

### Prompt for another editing agent

When the user wants another agent (for example a Word add-in) to edit the file: list only the exact edits, locate rows by their text, require plan, wait, edit, verify, stop on any text mismatch, and use match case and whole word searches in checks.

## Check before delivering

- Template intact, sections in order, no leftover template text.
- No dashes, checkboxes, negative openings, hype or filler.
- Customer row present in In Scope.
- Every requirement starts with a verb, has a milestone (M0, M1...) and at least one acceptance row.
- Success criteria trace to the customer brief; every key metric has a baseline and target, or names the data that sets it.
- Timeline holds the standard sentence or engineering-committed dates only.
- Every gap is in Open Questions with exactly one owner group (Customer, Engineering, Product).
- One placeholder wording throughout: "To be confirmed".
- One term per entity from title to appendix.
- Business impact names revenue, cost or operational efficiency, or an open question asks for it.
