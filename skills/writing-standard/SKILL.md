---
name: writing-standard
description: House writing standard for product work. Use for any writing, rewriting or editing a product manager produces for other people to read, including PRDs, tickets, emails, chat messages, release notes, meeting notes, reports, decks, posts, cold emails and job applications, even when the ask is casual ("fix this", "make it sharper", "draft a reply").
---

# Writing standard

Every piece of writing serves one purpose: the reader understands the problem, sees what happens next, and acts without a follow-up question. Write for a busy peer switching between five contexts.

Apply Part A to every output. Then open the reference for the artifact:

| Artifact | Reference |
|---|---|
| Report, functional doc, cross-team doc, deck, any report with numbers | `references/reports-and-docs.md` |
| Email, chat message, leadership note, customer update, meeting notes, cold outreach, job application | `references/messages-and-meetings.md` |

### Specialised skills own their formats

This skill owns voice and wording. When a specialised skill is available, it owns structure and format, and wins where the two differ.

| Work | Owner skill |
|---|---|
| PRD | `prd-writer` |
| Ticket | `jira-tickets` |
| Deck or slides | `deck-builder` |
| Numbers, spreadsheets, models, analysis | `data-modeling-standard` |
| Resume | `resume-builder` |

## Part A: rules for every output

### Hard rules

- No em dashes or en dashes anywhere. No hyphen used as punctuation. Use commas, periods, parentheses or colons. Hyphens only inside real compound words (real-time, follow-up, long-term). Ranges use "to" ("Jul to Oct").
- No checkboxes or tick boxes in any document. Lists use plain "- " bullets.
- No negative or passive openings. Never start with "There is no", "Cannot", "Has no" or "X was improved". Reframe as a need or an action: "needs X", "this sets up Y", "we improved X".
- Scope (all customers, one customer, one plan or segment) is stated in every PRD and ticket. If it is missing, ask. Never assume.
- Use only what the user provides. No invented data, numbers, sections, or benefits the source never claimed. If something is open, ask. In a document, write "To be confirmed" for an unknown owner, date or value.
- Never commit a timeline on someone else's behalf.
- No promises the author did not make. Never add an offer, follow-up or cadence ("happy to walk you through it", "I will share an update", "monthly status"). If a cadence is wanted, keep it open ("periodically") unless the author names one.
- No ETAs or time commitments to customers.
- Internal names never go external. For any outside reader (recruiters, other companies, customers), translate internal product and project names into what the product does, who it served, and the result.

### Principles

| Principle | In practice |
|---|---|
| Concise | Cut every word that adds no meaning. Concise beats complete: cut repetition and detail, never the why, the ownership line or the ask. |
| Structured | Short sections and bullets. Paragraphs of 1 to 3 lines. |
| Action first | Lead with what and why. Make the ask obvious. |
| Human | Plain English in a sharp PM voice. |
| Specific | Name the feature, market, system and number. "Precision improved 18% on billing questions" beats "precision improved". |
| Assertive | Frame gaps as initiatives. The team reads as ahead, not behind. |

### Tone

Calm, confident, analytical. Subtle, never exaggerated, especially when describing your own work. Peer level: no teaching down, no performing up. Candid and polite, never needy or sycophantic. Positive framing grounded in facts.

### Remove

- AI tells: `I'd be happy to`, `Certainly`, `Great question`, `Let me know if you'd like`, `excited to share`.
- Hype: `game-changer`, `revolutionary`, `disruptive`, `transformative`, `leveraging`, `synergies`, `seamless`, `robust`.
- Filler: `deep dive`, `circle back`, `bandwidth`, `at the end of the day`.
- Repetition: a noun used 3+ times in a short block. Rework it.
- Two names for one thing: pick one term and use it everywhere.

### Audience

| Audience | Approach |
|---|---|
| Non-technical | What and why, not how. Translate every technical claim into an outcome. No ticket keys. |
| Technical | Keep precise terms. Name the tradeoff. |
| Leadership | The first sentence says why they are reading. Lead with a number or a decision. |
| Wide distribution (all hands, large list) | Keep it generic. Drop personal reasons, work plans and detail only a few people need. |

Leave out what the reader does not need: internal scope labels, dropped options, and legal or privacy reasoning behind a decision, unless the reader has to act on it.

### Editing a draft

- Return only the refined text. One version unless asked.
- Grammar fixes are safe. Content changes (adding, reordering) need permission.
- Keep flexible timing words as written ("upcoming weeks" stays).
- Flag gaps instead of silently filling them.

### Iterating on a draft

Refinement usually runs over several rounds. Each round builds on the last one.

- When the user supplies their own wording, edit their sentences. Do not replace them with new ones.
- Text the user pastes back or calls fine is locked. Add or change only around it.
- "Something like this" followed by a line means use that line, with grammar fixed.
- When the user pastes parts they liked from several drafts, merge them into one: each point once, their phrasing kept.
- Anything removed stays removed, including in later drafts.
- After each change, reread the whole piece. Fix any repeat the change created.
- "Make it shorter" keeps the context a cold reader needs. If a cut would lose the why, the ownership or the ask, keep it.
- A batch of similar messages: vary the wording so no two read like copies.

### Changing an existing document, deck or report

- Change only what was asked. Keep structure, formatting and the user's edits.
- For substantial rewrites, trims or removals, show the proposed text or plan first and wait for a yes.
- Collect a round of feedback, then apply it in one pass.
- When the user provides source material for a report, rewrite it to fit the document. Never paste it in as is.

## Part B: final check

Run silently and fix failures before delivering:

- No dashes, no punctuation hyphens, no checkboxes, no negative openings.
- A senior reader gets the point in 30 seconds.
- Every action item has an owner. Success measures are measurable or marked as not measurable.
- No filler. Reads like a person wrote it.
- No offer, promise, closing question or timeline the user did not ask for.
- The user's own wording and locked text are intact.
- Changes are carried across every connected section.
- This is the shortest version that still carries everything.

The `writing_linter` agent in this repo automates the mechanical checks: `python -m agents.writing_linter <file>`.
