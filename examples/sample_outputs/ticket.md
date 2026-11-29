# `Help Desk Inbox - Bulk Assign Tickets to a Team`

Issue type: Epic

**Description:**
Support leads need to move many open tickets to another team at once during a shift handover. This removes one by one reassignment, speeds up the handover, and keeps a full audit trail. The feature adds bulk assignment as an admin controlled permission per workspace.

**Customer Scope:** All customers, first rollout for the Pro plan

---

**Requirements:**

1. _Selection & Entry Point_
    * Add an "Assign to team" action when one or more tickets are selected.
    * Show only teams the workspace admin has enabled.
2. _Assignment Rules_
    * Keep each ticket's priority and tags unchanged after the move.
    * Allow up to 200 tickets per action.
3. _Audit Logging & Compliance_
    * Log who moved each ticket, the old and new team, and the time per ticket ID.
    * Prevent assigning a closed ticket.

_Out of Scope (Deferred)_
* Automatic routing rules (Phase 2)
* Notification delivery (platform team responsibility)

---

**Acceptance Criteria:**

* "Assign to team" appears only for users the workspace admin allowed.
* Moved tickets keep their priority and tags.
* A closed ticket in the selection is skipped with a clear message.
* Every move shows in the ticket history with time, old team, new team and the user who moved it.

---

**PRD Link:** [link to your PRD]
