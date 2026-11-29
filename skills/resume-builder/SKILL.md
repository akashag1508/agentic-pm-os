---
name: resume-builder
description: Build, rewrite, tailor, review or score a senior product manager resume from any raw input (old resume, performance review, profile text, brag doc, job descriptions, notes). Use whenever someone wants a resume created, updated, tailored to a role, split into variants, scored for ATS or checked before applying, even if they only say "update my resume" or "is this ready to apply".
---

# Resume builder

Turn any dump of career material into a 2 page, outcome first resume that passes ATS, reads clearly to a recruiter outside the domain, and survives a hiring manager's probing. Every claim must be defensible in an interview. Every fact comes from the candidate.

Runnable version: `python -m agents.resume_builder build | lint | score`. See `references/writing-rules.md` for bullet rules and `references/scoring.md` for the keyword method.

## 1. Non-negotiables

1. **Outcome first, never task first.** Lead with what the company gained, then the metric, then a short how.
2. **Defensible or out.** Never invent an outcome. Write the true, strong version ("piloting", "led readiness") and update when the result lands. If asked to fake something, explain the risk once and offer the defensible wording.
3. **Product framing.** Describe what the person launched, owned, scaled and decided.
4. **Confidentiality.** Absolute internal volumes become percentages or ratios. Flag customer names and internal revenue figures for an NDA check.
5. **No dashes.** Ranges use "to". Arrows become "to".
6. **Short, single idea bullets.** 1 to 2 lines. No bullet ends with 1 or 2 orphan words.
7. **Change only what was asked.** On edit rounds, keep everything else exactly as it was.
8. **Positive framing.** No escalations, failures or blame.
9. **Consistency.** Titles, dates and numbers match across every variant and the public profile.
10. **Plan, ask, then build** for anything beyond a small edit. At most 5 questions, each with a recommendation.

## 2. Workflow

1. Intake: extract every role, date, title, project, number and outcome into a fact sheet. Mark each Stated, Derived (show the math) or Needs confirmation.
2. Goal and target: role, seniority, industries, target companies (from the user), what the resume must prove. Propose 2 to 3 variants.
3. Audit the existing resume: Keep, Fix, Trim.
4. Content library: a numbered bullet bank per role, tagged by variant. The user picks.
5. JD research: 10 to 15 live postings per variant, a weighted keyword matrix. Mirror JD phrasing only where the claim is true.
6. Build: fill the content JSON, build the Word file, render and hit exactly 2 pages by cutting words, not fonts.
7. Line pass: fix only lines with 1 or 2 trailing words.
8. Score and gap report: original vs new per variant, plus real experience gaps and how to close them.
9. Deliver: Word first. File name `Firstname_Lastname_<Target_Title>.docx`.

## 3. Three readers

| Reader | Time | Needs | Test |
|---|---|---|---|
| ATS | instant | exact JD keywords, standard sections | 90%+ keyword coverage |
| Recruiter | 30 seconds | title match, plain words, numbers | could a non-expert explain each bullet? |
| Hiring manager | 2 minutes | scope, decisions, depth, proof | is every bullet specific, measured, defensible? |

## 4. Layout

One font (Calibri 10.5), black text, no tables, columns, icons or photos. US Letter, 0.7 inch margins, exactly 2 pages. Sections: name, headline, contact, summary, key achievements, skills, experience, projects, education, certifications.
