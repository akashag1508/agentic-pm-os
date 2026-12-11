---
name: resume-builder
description: Build, rewrite, tailor, review or score a senior product manager resume (AI PM, applied AI, AI platform, fintech, physical AI, big tech) from any raw input (old resume, performance review, profile text, brag doc, screenshots, job descriptions, notes). Use whenever someone wants a resume created, updated, tailored to a role or company, split into variants, merged into a master, scored for ATS or checked before applying, even if they only say "update my resume", "tailor this", "score my resume" or "is this ready to apply".
---

# Resume builder

Turn any dump of career material into a 2 page, outcome first resume that passes ATS, reads clearly to a recruiter outside the domain, and survives a hiring manager's probing. Every claim must be defensible in an interview. Every fact comes from the candidate.

Runnable version: `python -m agents.resume_builder build | lint | score`. Open the reference that matches the step:

| Step | Reference |
|---|---|
| Writing or rewriting any bullet, summary or achievement | `references/writing-rules.md` |
| Layout, sections, fonts, Word build | `references/structure-and-format.md` |
| Picking targets, variants, industry vocabulary | `references/variant-playbook.md` |
| JD research, keyword matrix, scoring, gap report | `references/scoring.md` |
| Final checks before delivery or applying | `references/review-checklist.md` |

## 1. Non-negotiables

1. **Outcome first, never task first.** Lead with what the company gained (revenue, cost, time, quality, adoption, scale), then the metric, then a short how.
2. **Defensible or out.** Every number and claim must be explainable in a 20 minute interview. Never invent an outcome. Write the true, strong version ("piloting", "led readiness") and update when the result lands. If asked to fake something, say once why it is risky (reference checks, background checks, interview probing), offer the defensible wording, and move on.
3. **Product framing.** Describe what the person launched, owned, scaled and decided. Operations words ("service", "handled", "supported") stay out of the summary and key achievements.
4. **Confidentiality.** Internal product names never appear: say what the product does, who it served and the result. Absolute company volumes become percentages or ratios. Flag customer names and private revenue figures for an NDA check. Public company facts are fine as context.
5. **No dashes.** Ranges use "to". Arrows become "to". Hyphens only inside real compound words. Write "end to end" and "0 to 1" without hyphens.
6. **Short, single idea bullets.** 1 to 2 lines. Two bullets beat one bullet with two sentences. No bullet ends with 1 or 2 orphan words: shorten it to one line, or use the second line for real context.
7. **Change only what was asked.** On edit rounds, keep everything else exactly as it was.
8. **Positive framing.** No escalations, complaints, gaps, failures or blame. Reframe as the outcome delivered.
9. **Consistency.** Titles, dates and numbers match across every variant and the public profile. One title per role everywhere (the designation held at exit is safest for background checks).
10. **Plan, ask, then build** for anything beyond a small edit. Ask only questions that change the output, at most 5, each with a recommendation.

## 2. Workflow

Scale depth to the ask, but never skip steps 2, 6 and 8.

1. **Intake:** extract every role, date, title, project, number, customer, tool and outcome into a fact sheet. Mark each Stated, Derived (show the math) or Needs confirmation.
2. **Goal and target:** state back the goal role and seniority, industries, target companies (from the user), geographies, and what the resume must prove. Propose 2 to 3 variants. Confirm before writing.
3. **Audit the existing resume:** Keep, Fix, Trim. Respect what the user says is accurate; fix wording, do not delete their facts.
4. **Content library:** a numbered bullet bank per role, tagged by variant. The user keeps, merges, drops; lock their picks.
5. **JD research:** 10 to 15 live postings per variant, a weighted keyword matrix. Mirror JD phrasing only where the claim is true.
6. **Build:** fill the content JSON, build the Word file, render and hit exactly 2 pages by cutting words, not fonts or margins.
7. **Line pass:** fix only lines with 1 or 2 trailing words.
8. **Score and gap report:** original vs new per variant, plus real experience gaps that wording must not paper over, each with a concrete way to close it.
9. **Deliver:** Word first, PDF on request. File name `Firstname_Lastname_<Target_Title>.docx`, never a name that reveals variants. Short summary: what changed, scores, open checks (NDA, profile alignment, links).

### Merging variants into a master resume

Use when asked for one resume that fits any company. Read every variant, keep each fact once in its strongest wording, keep the house format, stay within 2 pages without stretching, and aim at no single employer. Cut the oldest, least relevant item first and say what was dropped.

### Profile headline

Count characters in code and respect the stated limit. Shape: title, school, years and domains, 2 or 3 proof points, skills. Tailor vocabulary to the target companies and drop employer-specific references they will not care about.

### Application answers and outreach

Start from the master resume for facts. Brand names and plain language outcomes lead; each point has one hard number. Cold email shape lives in `writing-standard`.

## 3. Three readers

| Reader | Time | Needs | Test |
|---|---|---|---|
| ATS | instant | exact JD keywords, standard sections, parseable layout | 90%+ keyword coverage |
| Recruiter | 30 seconds | title match, recognizable companies, plain words, numbers | could a non-expert explain each bullet? |
| Hiring manager | 2 minutes | scope, decisions, tradeoffs, depth, proof | is every bullet specific, measured, defensible? |

Explain in-line, the first time, any acronym the target industry does not use.

## 4. Edit rounds

- Apply only the listed changes, in the user's words where given.
- List each change in the reply in one line, plus anything you could not do and why.
- If a change forces another (a wrap, a page overflow), make the smallest fix and say so.
- Re-run the dash scan, orphan check and page count every round.
