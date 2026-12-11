# Section guide

Write for the least technical customer reader. Echo the customer's own wording from their brief. Keep internals (model architecture, ticket keys, team politics) out of the body.

## 1.1 Goals

Short labelled paragraphs, about 6 to 10 lines:
- **Background:** the originating ask (name, date) and the evidence (a number, an audit, an escalation, a regulation). Who feels it. Why now.
- **Goals:** 2 to 4 outcome bullets, with a number where one exists.
- **Business impact:** one or two sentences in the customer's terms. Tie it to revenue, cost or operational efficiency from the input; when the input gives none, log an open question for Product.

## 2.1 Key Requirements

Verb first and short (Add, Enable, Flag, Show). One capability per row. Acceptance cell: 1 to 3 testable bullets; thresholds that depend on data say so. Scoping caveats start with "Note:". Milestones are delivery phases (M0, M1), not dates. When asked to break a PRD down, make each milestone independently testable and releasable, ordered by how settled its open questions are. Map priorities P0, P1, P2 to M0, M1, M2.

## 2.2 Configurations

Anything a user sets: name, type (toggle, threshold, dropdown, schedule, list), default, who can change it. "N/A, no configuration" when nothing is configurable.

## 2.3 User Roles and Permissions

One row per role, access exactly one of none, view, manage. Confirm default marks with the user before using them. "N/A" with a reason when there is no portal surface.

## 3. Acceptance Criteria

The checklist the customer tests against. One row per verifiable check, each tied to a requirement number. Result stays "Pass / Fail" until testing; fill it only from results the user shares.

## 3.2 and 3.3 Scope

Rows: Customer (mandatory, on top), Geography, Plan or segment, Platform. Out of Scope lists what a reader would reasonably assume is included but is not.

## 4 to 6

Legal and privacy: name the specific consideration (consent, retention, cross-border transfer) or "N/A". Known risks: risk, then "Mitigation:". Success criteria mirror the customer brief; key metrics read "Metric (segment): baseline X, target Y".

## 7 to 10

Timeline keeps the standard sentence until engineering commits dates. Change Management is "N/A, initial PRD" until sign-off. Open Questions double as the decision log; resolved rows stay with their answer. Merge questions on the same topic into one row (up to three short asks) and drop repeats. Each row ends with the ask; when the source holds a proposal, state it and ask the customer to confirm. Appendix: links and "PM Note:" lines.

## Source conflicts

When the source contradicts itself, follow the most detailed or most recent artifact, log the conflict as an open question naming both versions, and add a known risk if it affects acceptance.

## Inline open questions

When asked to show questions beside requirements, add to the requirement cell: "Open question (Qn, owner): ..." and keep the same row in the Open Questions table. Name individuals only on an internal copy.
