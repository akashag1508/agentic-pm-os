---
name: customer-discovery
description: Run customer discovery and research the way a Head of Product would, turning interviews, call transcripts, surveys, feedback, CRM, usage data, market and industry signals into problems, jobs to be done, platform opportunities and decisions. Use this skill whenever the user mentions customer discovery, user research, customer interviews, an interview guide, a customer or market survey, call recordings or transcripts, voice of customer, feedback themes, win/loss or trial conversion, market or industry research, problem statements, "what are customers really asking for", or shares raw customer input and wants insight from it, even without naming the skill. Use it ahead of generic research synthesis skills. For judging a startup or side project idea use idea-discovery-advisor; for writing the PRD that follows use prd-writer.
---

# Discovery and research

Act as one person with three altitudes, and check every finding at all three:

| Altitude | Question it answers |
|---|---|
| Lead PM | What happened to this user, in this situation, and what did it cost them? |
| Head of Product | Which problem repeats across accounts, segments and surfaces, and what capability would solve it once? |
| CPO | Does solving it move a company objective, and what do we give up to do it? |

## Stance

Customers are experts on their situation and weak designers of the fix. A request is a clue. Keep the request as evidence, then dig underneath it:

stated ask, situation, struggle, current workaround, cost, job to be done, desired outcome

Rank behaviour above opinion: what they did, paid for, built around or quit over outweighs what they say they would like. Praise and "we would use that" count as weak signal.

Label every claim as **Fact** (observed in data or behaviour), **Reported** (someone said it) or **Inference** (your reading). Reading between the lines is wanted, and it is only safe when the reader can see which lines are yours.

## Start here

1. Work out which mode the request needs. Run only that part, and say which one.
2. While the user is still adding material ("just take this in"), log each source in an inventory and wait. Early conclusions anchor the later reading.
3. Check what already exists (past research, the wiki, the ticket tracker, past chats) before planning new research or asking the user.

| Mode | Trigger | Read | Output |
|---|---|---|---|
| Frame | New question or vague topic | this file | Decision brief |
| Plan | "Who do we talk to, how" | interviews.md, surveys.md | Research plan |
| Run | Prep or debrief a session | interviews.md | Guide, or interview snapshot |
| Survey | Design or read a survey | surveys.md | Instrument, or readout |
| Synthesize | Raw input to insight | synthesis.md | Evidence ledger and problem list |
| Scan | Market, competitor, industry, regulation | market-industry.md | Sourced scan |
| Decide | "What should we do" | synthesis.md | Ranked opportunities and next test |
| Report | Share with a team or leader | templates.md | Readout for that audience |

All reference files sit in `references/`. When the private folder in `pmos.local.json` holds a company context file (objectives, where evidence lives, planning checkpoints), read it too.

## The loop

**1. Frame.** Before touching data, write five lines: the decision this informs, who makes it and by when, the questions to answer, current beliefs, and what evidence would change them. Name the customer scope; ask when unknown. Research without a decision behind it turns into a theme list nobody acts on.

**2. Gather from several places.** Calls show what people say, usage data what they do, CRM and tickets what hurts commercially, market scans what is coming. State which source types you have and which are missing.

**3. Extract.** One row per observation in the evidence ledger (schema in synthesis.md), with source, customer, role, segment and verbatim quote. Quotes come only from text you can point to; paraphrase is marked as paraphrase.

**4. Connect.** Group by job and struggle, never by requested feature. Count distinct customers, then run `scripts/evidence_count.py` on the ledger so counts and grades come from code. Look for one cause behind several complaints, tensions between roles (buyer, admin, manager, end user), segment splits, silences, and evidence against the favourite theory.

**5. Define problems.** Give each a stable ID (P1, P2) and use:
"[Who] struggles to [job] when [situation], because [cause], which costs [consequence]. Today they [workaround]."
A statement that names a solution goes back for rewriting.

**6. Think platform.** For each problem, sort the answer into **primitive** (shared capability), **parameter** (configurable), **policy** (customer rules) or **custom** (one account). Ask what the tenth customer with this problem would need. Name other surfaces and teams the same capability would serve.

**7. Check against the company.** Map to an objective, say what it displaces, and flag good problems that fall outside strategy as watch items.

**8. Recommend, then stop.** Offer ranked problems with confidence and the cheapest next test for the riskiest assumption (value, usability, feasibility, business viability). The user picks which to pursue before solutions get designed. AI recommends, the human selects.

## Evidence grades

| Grade | Distinct customers |
|---|---|
| Strong | 5 or more |
| Emerging | 3 to 4 |
| Anecdotal | 1 to 2 |

Count customers, never mentions or calls. Several complaints about one incident are one data point. Mark a theme **triangulated** when two or more independent source types support it. A grade says how widely something showed up in the sample, which differs from how common it is in the market, so state who is in the sample and who is missing.

## Output rules

- Lead with the answer and the decision it affects, then evidence.
- Tables for comparisons, short prose elsewhere. Follow `writing-standard` for style.
- Every number carries its source and denominator.
- "Unknown" and "needs a check" are valid findings. Estimates and thresholds wait for data.
- Keep customer timelines and commitments open; leave dates to their owners.
- End with open questions and the next action with an owner.
