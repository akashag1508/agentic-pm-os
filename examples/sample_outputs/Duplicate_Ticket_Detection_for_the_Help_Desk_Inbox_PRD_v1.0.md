# Duplicate Ticket Detection for the Help Desk Inbox

Version 1.0. Draft for human review.

## 1. Overview

### 1.1 Goals

**Background:** Support agents at Customer B answer the same requester twice when a follow up email opens a new ticket. The customer asked for a fix before its next planning cycle. Originating ask: Customer support operations brief, 10/02/2026 (synthetic). Evidence: A synthetic sample of 500 tickets shows that repeat emails about the same issue make up most duplicate work.

**Goals:**
- Flag likely duplicates with the precision the customer sets on an agreed labelled set
- Keep the share of missed duplicates at or below the current baseline

**Business impact:** Fewer duplicate tickets means agents spend time on new issues and requesters get one consistent answer.

## 2. Requirements

### 2.1 Key Requirements

| # | Requirement | Acceptance Criteria | Milestone |
|---|---|---|---|
| 1 | Flag a new ticket as a likely duplicate when it matches an open ticket from the same requester within 24 hours | Precision on the labelled set meets the target set from the data run; Note: threshold comes from the labelled set run | M0 |
| 2 | Show a link to the matching open ticket on the ticket detail screen | The link appears on every ticket flagged as a likely duplicate | M1 |

### 2.2 Configurations

N/A, no configuration

### 2.3 User Roles and Permissions

N/A, no change to user access

## 3. Acceptance Criteria

| # | Req | Acceptance Criterion | Result | Notes |
|---|---|---|---|---|
| 1 | 1 | Precision on the labelled set meets the target set from the data run | Pass / Fail |  |
| 2 | 2 | The link appears on every ticket flagged as a likely duplicate | Pass / Fail |  |

### 3.1 UX Mockups

N/A

### 3.2 In Scope

| Area | Scope |
|---|---|
| Customer | Customer B (Pro plan) |
| Geography | Region 1 |
| Plan | Pro plan |

### 3.3 Out of Scope

| Area | Scope |
|---|---|
| Geography | Region 2 to Region 6 |

## 4. Legal and Data Privacy

N/A

## 5. Known Risks

- The labelled set has few tickets written in languages other than English. Mitigation: add those tickets before the eval run.

## 6. Success Criteria and Key Metrics

**Success Criteria**
- Customer confirms the precision target is met on the agreed labelled set

**Key Metrics**
- **Duplicate flag precision (Customer B):** baseline from the labelled set run, target set by the customer

## 7. Timeline

Delivery dates will be added here once the customer has reviewed this PRD and engineering has sized the work.

## 8. Change Management

N/A, initial PRD

## 9. Open Questions

| # | Question | Answer | Status | Open With |
|---|---|---|---|---|
| 1 | Which labelled set version does the customer want as the baseline? Please confirm. |  | Open | Customer |

## 10. Appendix

- PM Note: the duplicate definition follows the customer brief.
