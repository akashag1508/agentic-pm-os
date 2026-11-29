---
name: jira-tickets
description: Create Jira tickets (epics, stories, tasks, placeholders) an engineer can start on without a follow-up question. Use whenever the user asks to create, draft, rewrite or split a ticket, epic or story, turn a PRD, meeting note or idea into tickets, or "log this in Jira", even for casual asks like "make a ticket for X" or "jira this".
---

# Jira tickets

The ticket defines what and why. The PRD owns the narrative and metrics. Engineering owns the how. Style rules come from `writing-standard`; the ones that matter most in tickets are repeated below.

Runnable version: `python -m agents.jira_writer draft <spec.json>`. It refuses to create a ticket until a person approves the draft.

## Step 1: Pick the mode

| Mode | Use when | Template |
|---|---|---|
| Feature epic | New capability with a PRD behind it | A |
| Change epic or story | Modifying existing behaviour | B |
| Story (child) | One slice of a larger initiative | C |
| Placeholder | Intent is known, details are not | D |

Thin input (a line or two, no requirements) defaults to a placeholder. Never pad thin input into a full ticket.

## Step 2: Gather, or ask

- Product area prefix for the title
- Customer Scope: all customers, one customer, or one plan or segment. Mandatory. If missing, ask. Never assume.
- Issue type and project
- PRD, design or wiki link if one exists

Use only what the user or the linked PRD states. No invented thresholds, numbers, channels or options. Open items go under Open Questions.

## Step 3: Write it

Title: `<Product Area> - <Feature or Change>`. Title case, specific, verb-led for changes. The spaced hyphen after the area is the one accepted separator.

**Template A, feature epic:** Description (who needs to do what, the benefit, what the feature introduces and how it is controlled), Customer Scope, numbered requirement groups with bullets, Out of Scope (Deferred), Acceptance Criteria, PRD link.

**Template B, change:** Summary, Customer Scope, Current Behavior (2 to 3 factual lines), Proposed Changes (numbered, with default state and save or cancel behaviour), Acceptance Criteria, design link.

**Template C, story:** Background (current way, what now enables this), Customer Scope, Objective, Requirements, Acceptance Criteria, parent link.

**Template D, placeholder:** Description (1 to 3 lines), Customer Scope, Known Requirements and Open Questions only if given, links. No acceptance criteria or out of scope unless supplied.

## Conventions

- Description opens with the user and the need ("Analysts need to..."). Second sentence names the benefit. Third says what the feature adds and how it is controlled.
- Requirements: numbered groups with short labels (Operator Workflow and Entry Point, Admin and Channel Configuration, Audit Logging and Compliance). One requirement per bullet. Always state mandatory vs optional, default state, limits, edit rights and fallback behaviour.
- Protect the existing system: "All downstream flows continue to work per current logic."
- Acceptance criteria: flat bullets, present tense, one testable statement each, mirroring the requirement groups. Include counts and exact option names. Functional, not implementation.
- Formatting: sections separated by `---`, UI names in double quotes, statuses in backticks, links at the bottom.

## Hard rules

- No em dashes or en dashes. No hyphen as punctuation except the title separator.
- No checkboxes. No negative or passive openings.
- Customer Scope in every ticket.
- Never commit dates or owners on someone else's behalf.
- No filler or hype. Link to the PRD instead of copying it.

## Step 4: Deliver

1. Show the draft: title, issue type, priority and labels only if given, then the description.
2. Final check: dash scan, scope present, every requirement group has acceptance criteria, nothing invented.
3. Create the ticket only after the user approves. For edits, read the existing ticket first and change only what was asked.
4. When splitting an epic, keep each story self-contained and linked to the parent.

See `references/examples.md` for one condensed example per mode.
