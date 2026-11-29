# Condensed examples (synthetic)

## Feature epic

**Title:** `Help Desk Inbox - Bulk Assign Tickets to a Team`

**Description:** Support leads need to move many open tickets to another team at once during a shift handover. This removes one by one reassignment, speeds up the handover and keeps a full audit trail. The feature adds bulk assignment as an admin controlled permission per workspace.

**Customer Scope:** All customers, first rollout for the Pro plan

**Requirements:** 1. _Selection and Entry Point_ (add an "Assign to team" action for selected tickets; show only admin enabled teams) 2. _Assignment Rules_ (keep priority and tags unchanged; up to 200 tickets per action) 3. _Audit Logging and Compliance_ (log who moved each ticket, old and new team, time; block assigning closed tickets)

**Acceptance Criteria:** "Assign to team" appears only for users the admin allowed. A closed ticket in the selection is skipped with a clear message.

## Change story

**Title:** `Ticket Detail - Replace Free Text Resolution Reason with a Dropdown`

**Summary:** Change the resolution reason field on the ticket detail screen from free text to a dropdown. This lets support leads filter and report on resolution reasons.

**Current Behavior:** Agents type the reason as free text, so reports group the same reason under many spellings.

**Proposed Changes:** 1. Show a "Resolution Reason" dropdown with 5 options. 2. Default state: empty, required before save. 3. Cancel closes the dialog with no change to existing behaviour.

## Placeholder

**Title:** `Help Desk Inbox - Team Directory Lookup`

**Description:** Home for the team directory work that bulk assignment and routing rules will need. Details follow once the routing PRD is approved.

**Customer Scope:** To be confirmed with the product owner

**Open Questions:** Which directory is the system of record for teams?
