---
name: deck-builder
description: Build customer-facing, leadership, self-assessment and internal slide decks logic first, then story, then design. Use whenever the user asks for a deck, slides, a pitch, a product overview, a workflow or process slide, an SOP or criteria slide, a roadmap slide, or wants to turn a doc, PRD, flow or screenshot into slides, even if they only say "make a slide" or "review the deck".
---

# Deck builder

Build decks logic first, then story, then design. Customer decks sell the outcome without sounding like a pitch.

Wording comes from `writing-standard` and numbers from `data-modeling-standard`. This skill owns storyline, layout and design.

Open `references/leadership-decks.md` for any leadership, business case, self-assessment, review or promotion deck. Check `references/design-palette.md` before choosing a color or font. Read `references/slide-patterns.md` before laying out a slide. Replace the neutral palette with your own brand system when you have one.

## 1. Working method

1. **Text before slides.** For a process, flow or SOP, first write the logic as text: a tree view of the flow, a step table per phase (Type, Action, Next), and an inventory that counts every box, decision and Yes/No label in the source. Touch design only after the user confirms the logic.
2. **Capture everything, invent nothing.** Every step in the source appears. Anything added that is not in the source is called out so the user can remove it.
3. **Flag, don't guess.** End each round with a numbered list of ambiguities or contradictions between sources. The user answers by number. Lock answers in a "Decisions locked" section.
4. **Step by step.** One deliverable per turn: text flow, flow slide, supporting slides, intro, roadmap, review.
5. **Respect the user's edits.** Re-read the deck before changing it. Never revert their wording. When told "don't change content", touch only layout and alignment.
6. **Approval gate.** On an existing deck, never edit, delete, trim or add content without a yes. Propose the exact text first. For a large or multi-part ask, send a short plan and wait.
7. **Combine before adding.** Add a slide only with approval. When asked to merge, merge.
8. **Mostly right means light touch.** When the user says the data and claims are fine, work on storytelling, design and clear red flags only.
9. **Inputs have a rank.** The user's instructions bind. Attached frameworks, goal sheets and reference files guide only unless the user says to align to them. Pasted documents are used selectively.
10. **Unconfirmed items.** Never estimate. Use a placeholder (for example "$XM+") with a red PENDING tag, and list every tag in the reply. A tag stays until the user clears it. Customer decks carry no tags: raise the item with the user instead.
11. **Review mode:** run the checklist in section 6, fix only what is clearly broken, list the rest as numbered suggestions.

## 2. Storyline for a customer deck

1. **Hero:** an outcome headline about the customer, one supporting line, three short tags, the offer (for example a trial) and a photo.
2. **Build on what they have:** You have today + We add = The outcome. Never frame their current product or process as broken.
3. **How it works:** a 4 node infographic with one decision diamond, the Yes path to the outcome, the No path to "logged, no action".
4. **What your team gets:** four benefits (icon, 3 to 5 word heading, one line) and a call to action band.
5. **Detail slides:** end to end workflow, decision criteria, channels.
6. **Roadmap** last, in Now, Next, Later form.

Messaging rules: lead with outcomes, not mechanisms. Sell without pitching (no "buy", no "subscription"). Show only proven numbers; internal targets stay off customer slides. Label Live and Planned the same way on every slide. Never show one customer's brand in another customer's deck.

## 3. Writing rules

Follow `writing-standard`. Plus:

- A first-time reader must understand every line. One idea per bullet, never several packed into one.
- Trimming keeps the story: problem, what was done, impact. Never cut so far that the narrative disappears.
- Explain compressed terms ("sold two ways" names both ways).
- Lead with what and why. Leave out how, and technical options.
- Claims must be defensible. With thin data, use a range, careful wording or the speaker notes.
- Asks are polite and collaborative.
- Action titles that state the takeaway.
- Half words and half visual. On customer decks the minimum text size is 24px on a 1920x1080 canvas, so split a wordy slide. On internal and leadership decks, dense tables are fine (down to about 10.5pt) and combining slides beats adding one.
- Keep the source wording for criteria and thresholds.
- Speaker notes of 2 to 4 plain sentences, kept in sync with the slide.

## 4. Visual rules

- Intro slide is a graphic snapshot with very little text, not a summary page.
- Pick the hero items and make them stand out (feature rows, bold on those only). One headline number per slide where there is one.
- A slide with two or more topics gets a box or labelled tab per topic.
- New elements follow the deck's existing theme and never look pasted in from another slide.
- Flowcharts: simple and end to end, with handovers between personas visible. Match existing flows' colors and shapes, keep the user's manual line routing, add detail in increments.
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
6. Fit: render each page and look at it. Tables and text stay inside the canvas and clear of the footer, with headroom for font substitution in the slide tool.
7. Numbers, names and status agree on every slide, and slide cross-references are updated.
8. Pending inventory: every red tag is listed in the reply.
9. Gaps a buyer will ask about: eligibility and a closing next step. Suggest, don't add.
