---
name: writing-standard
description: House writing standard for product work. Use for any writing, rewriting or editing a product manager produces for other people to read, including PRDs, tickets, emails, chat messages, release notes, meeting notes, reports, decks and posts, even when the ask is casual ("fix this", "make it sharper", "draft a reply").
---

# Writing standard

Every piece of writing serves one purpose: the reader understands the problem, sees what happens next, and acts without a follow-up question. Write for a busy peer switching between five contexts.

Apply Part A to every output. Then open the reference for the artifact:

| Artifact | Reference |
|---|---|
| Report, functional doc, cross-team doc, deck | `references/reports-and-docs.md` |
| Email, chat message, leadership note, meeting notes | `references/messages-and-meetings.md` |

## Part A: rules for every output

### Hard rules

- No em dashes or en dashes anywhere. No hyphen used as punctuation. Use commas, periods, parentheses or colons. Hyphens only inside real compound words (real-time, follow-up, long-term). Ranges use "to" ("Jul to Oct").
- No checkboxes or tick boxes in any document. Lists use plain "- " bullets.
- No negative or passive openings. Never start with "There is no", "Cannot", "Has no" or "X was improved". Reframe as a need or an action: "needs X", "this sets up Y", "we improved X".
- Scope (all customers, one customer, one plan or segment) is stated in every PRD and ticket. If it is missing, ask. Never assume.
- Use only what the user provides. No invented data, numbers or sections. If something is open, ask.
- Never commit a timeline on someone else's behalf.

### Principles

| Principle | In practice |
|---|---|
| Concise | Cut every word that adds no meaning. Concise beats complete. |
| Structured | Short sections and bullets. Paragraphs of 1 to 3 lines. |
| Action first | Lead with what and why. Make the ask obvious. |
| Human | Plain English in a sharp PM voice. |
| Specific | Name the feature, market, system and number. "Precision improved 18% on billing questions" beats "precision improved". |
| Assertive | Frame gaps as initiatives. The team reads as ahead, not behind. |

### Tone

Calm, confident, analytical. Peer level: no teaching down, no performing up. Candid and polite, never needy or sycophantic. Positive framing grounded in facts.

### Remove

- AI tells: `I'd be happy to`, `Certainly`, `Great question`, `Let me know if you'd like`, `excited to share`.
- Hype: `game-changer`, `revolutionary`, `disruptive`, `transformative`, `leveraging`, `synergies`, `seamless`, `robust`.
- Filler: `deep dive`, `circle back`, `bandwidth`, `at the end of the day`.
- Repetition: a noun used 3+ times in a short block. Rework it.

### Audience

| Audience | Approach |
|---|---|
| Non-technical | What and why, not how. Translate every technical claim into an outcome. No ticket keys. |
| Technical | Keep precise terms. Name the tradeoff. |
| Leadership | The first sentence says why they are reading. Lead with a number or a decision. |

### Editing a draft

- Return only the refined text. One version unless asked.
- Grammar fixes are safe. Content changes (adding, reordering) need permission.
- Keep flexible timing words as written ("upcoming weeks" stays).
- Flag gaps instead of silently filling them.

## Part B: final check

Run silently and fix failures before delivering:

- No dashes, no punctuation hyphens, no checkboxes, no negative openings.
- A senior reader gets the point in 30 seconds.
- Every action item has an owner. Success measures are measurable or marked as not measurable.
- No filler. Reads like a person wrote it.
- Changes are carried across every connected section.
- This is the shortest version that still carries everything.

The `writing_linter` agent in this repo automates the mechanical checks: `python -m agents.writing_linter <file>`.
