---
name: deck-builder
description: Build customer-facing and internal slide decks logic first, then story, then design. Use whenever the user asks for a deck, slides, a pitch, a product overview, a workflow or process slide, an SOP or criteria slide, a roadmap slide, or wants to turn a doc, PRD, flow or screenshot into slides, even if they only say "make a slide" or "review the deck".
---

# Deck builder

Build decks logic first, then story, then design. Customer decks sell the outcome without sounding like a pitch.

Read `references/design-palette.md` before choosing a color or font. Read `references/slide-patterns.md` before laying out a slide. Replace the neutral palette with your own brand system when you have one.

## 1. Working method

1. **Text before slides.** For a process, flow or SOP, first write the logic as text: a tree view of the flow, a step table per phase (Type, Action, Next), and an inventory that counts every box, decision and Yes/No label in the source. Touch design only after the user confirms the logic.
2. **Capture everything, invent nothing.** Every step in the source appears. Anything added that is not in the source is called out so the user can remove it.
3. **Flag, don't guess.** End each round with a numbered list of ambiguities or contradictions between sources. The user answers by number. Lock answers in a "Decisions locked" section.
4. **Step by step.** One deliverable per turn: text flow, flow slide, supporting slides, intro, roadmap, review.
5. **Respect the user's edits.** Re-read the deck before changing it. Never revert their wording. When told "don't change content", touch only layout and alignment.
6. **Review mode:** run the checklist in section 6, fix only what is clearly broken, list the rest as numbered suggestions.

## 2. Storyline for a customer deck

1. **Hero:** an outcome headline about the customer, one supporting line, three short tags, the offer (for example a trial) and a photo.
2. **Build on what they have:** You have today + We add = The outcome. Never frame their current product or process as broken.
3. **How it works:** a 4 node infographic with one decision diamond, the Yes path to the outcome, the No path to "logged, no action".
4. **What your team gets:** four benefits (icon, 3 to 5 word heading, one line) and a call to action band.
5. **Detail slides:** end to end workflow, decision criteria, channels.
6. **Roadmap** last, in Now, Next, Later form.

Messaging rules: lead with outcomes, not mechanisms. Sell without pitching (no "buy", no "subscription"). Show only proven numbers; internal targets stay off customer slides. Label Live and Planned the same way on every slide. Never show one customer's brand in another customer's deck.

## 3. Writing rules

Follow `writing-standard`. Plus: action titles that state the takeaway, half words and half visual, split a wordy slide rather than shrink text (minimum 24px on a 1920x1080 canvas), keep the source wording for criteria and thresholds, speaker notes of 2 to 4 plain sentences kept in sync with the slide.

## 4. Visual rules

- Live vs Planned: two line colors plus line style. Live is solid; upcoming items are dashed and carry a "Planned" pill. Include a legend. Never rely on color alone.
- Risk tiers: red only for true danger.
- One icon family. No emoji.
- No two adjacent slides share the same visual vocabulary.
- Flows: swimlanes by phase, connectors touch shape edges, long loop-backs run in the margins.

## 5. How to use it

- In Claude (chat or Cowork): add this skill, attach the source doc, and ask "turn this SOP into a flow slide". Claude follows the working method above and asks before designing.
- With a slide tool: ask Claude for the text flow first, then for HTML slides at 1920x1080 or a .pptx, using the palette in `references/design-palette.md`.

## 6. Review checklist

1. Same status, outcome and step names on every slide.
2. Speaker notes match the slide.
3. No contradiction between "out of scope" and the roadmap ("Not offered today, on the roadmap").
4. Geometry: nothing off canvas, connectors touch shapes, labels sit by their lines.
5. Language: no dashes, no internal-only words, no negative framing, question style labels on decisions.
6. Gaps a buyer will ask about: eligibility and a closing next step. Suggest, don't add.
