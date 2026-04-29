---
name: resume-tailoring
description: Tailor a master resume to a specific job description for maximum fit and ATS scoring. Use this skill whenever the user provides a job description and asks for a resume tailored to that role, wants to apply for a specific job, asks to "customize" or "adapt" their resume for an opening, or wants help prioritizing which experiences to highlight. This is the core applications workflow — trigger it aggressively for any role-specific resume work.
---

# Resume Tailoring

A tailored resume dramatically outperforms a generic one. It ranks higher in the ATS, catches the recruiter's eye in the first 6-second scan, and signals to the hiring manager that the candidate actually understands the role. This skill is the systematic workflow for producing a tailored resume from a master resume and a job description.

Companion skills: **resume-bullet-writer** (for rewriting individual bullets) and **ats-optimization** (for formatting and keyword rules). Pull those in as needed during the tailoring process.

## The Tailoring Workflow

Follow these steps in order. Don't skip ahead — the JD analysis step is what makes the tailoring smart rather than superficial.

### Step 1: Analyze the Job Description

Before touching the resume, extract structured intelligence from the JD. Produce (internally or explicitly) a short analysis covering:

**1a. What they actually do**
- What's the company's business, stage, and context?
- What team is this role on? What does the team own?

**1b. Top 5-7 must-haves**
- What are the non-negotiable requirements? These usually appear multiple times, sit near the top of the requirements list, or are repeated across the responsibilities and qualifications sections.

**1c. Nice-to-haves**
- What do they list as "preferred" or "bonus" but not required?

**1d. The real job behind the job**
- What problem is this role actually solving? A "Senior PM" posting that keeps talking about 0-to-1 product work signals a startup hire, not a feature PM role. Read the posting like it's a novel — what's the subtext?

**1e. Keywords (for ATS)**
- Hard skills, tools, platforms, certifications
- Methodologies and frameworks
- Domain/industry terms
- The exact job title and variations
- Seniority markers (Senior, Lead, Staff, Principal, Director)

Produce a concise mental map before touching the resume. If the JD is long, focus on what a recruiter would actually screen for.

### Step 2: Map Master Resume to JD

Read `master-resume.md` (or whatever the user's canonical resume is). For each bullet in the master resume, classify it:

- **Core match:** Directly addresses a top JD must-have. These belong near the top of each role.
- **Supporting match:** Relevant but not central. Include if space allows.
- **Weak match:** Not obviously relevant. Demote, rewrite to emphasize a transferable angle, or cut.
- **Noise:** Unrelated to this role. Cut for this tailored version (keep in master).

Also note any *gaps*: JD requirements that the master resume doesn't clearly address. For each gap, decide:

- Can you re-surface existing experience that covers this implicitly? (E.g., they want "stakeholder management" and you have bullets about "aligning execs on roadmap" — reword to use their language.)
- Is this a genuine gap you can't fill? (Acknowledge it; don't fabricate.)

### Step 3: Build the Tailored Resume

Produce a new `resume.md` in the appropriate `applications/` folder. Structure:

**3a. Contact header** — carries over from master.

**3b. Headline / sub-title** — directly under the name. Use this real estate for 3-5 JD-aligned signals. Example format:
```
Senior Product Manager | B2B SaaS | Growth, Experimentation, Analytics
```
Match the target job title if yours is close. If your title is non-standard, lead with the JD's title and disambiguate in the role history.

**3c. Professional summary** — 2-4 sentences. Must:
- Mirror the target job title
- Include 3-5 high-priority keywords from the JD
- State the candidate's years of experience and domain
- Surface 1-2 marquee achievements (with numbers)

Write it last — you'll know what to emphasize after you've tailored the rest.

**3d. Skills section** — categorized plain-text list. Front-load JD keywords. Only include skills the candidate genuinely has and has evidence for elsewhere in the resume.

**3e. Experience section** — the big lift.
- Reorder bullets within each role: **core matches first, supporting matches next, cut the rest.**
- Rewrite bullets that could more directly mirror the JD's language — without fabricating. If your bullet says "led partnerships with engineering" and the JD says "cross-functional collaboration," rewrite as "Drove cross-functional collaboration with engineering, design, and data teams to ship X, delivering Y."
- Keep quantification from the master resume — don't lose numbers in the rewrite.
- Preserve the truth. Never invent experience, metrics, titles, or dates. Re-express honestly.
- Aim for 3-6 bullets per recent role, 2-4 for older roles, 1-2 for the oldest. Tail off deliberately.

**3f. Education, certifications, projects** — carry over selectively. Move relevant certifications higher if they're JD must-haves.

**3g. One page vs two pages**
- **<10 years of experience:** One page.
- **10+ years or executive roles:** Two pages is acceptable.
- Three pages is reserved for CVs, academic roles, or unusually senior executives.
- If trimming to fit: cut the oldest/least relevant content first, then tighten bullet wording (look for weasel words and backstory that can go).

### Step 4: Keyword Audit

Before finalizing, do a keyword check:

1. List the top 10-15 keywords from the JD (from Step 1e).
2. For each one, find it (or a justified absence) in the tailored resume.
3. If a keyword is missing but applicable to the candidate's experience, weave it into an existing bullet honestly.
4. Don't stuff keywords that don't apply. An ATS may catch them; a recruiter definitely will.

### Step 5: The Recruiter Scan Test

Imagine a recruiter spending 6-8 seconds on your resume. What do they see?

- Name, target-matching title, strong summary in the top third
- 2-3 impressive, quantified bullets in the first visible role
- Clean, scannable layout — no walls of text

If the top third of the page doesn't scream "this person matches the role," rework it.

### Step 6: Save and Report

Save the tailored resume to `applications/<company>_<role>/resume.md`. Also save a brief `tailoring-notes.md` in the same folder covering:

- Top JD priorities you optimized for
- Key changes from the master resume
- Any gaps you couldn't bridge (so the user can address them in the cover letter or interview)
- Keywords you intentionally included

Then give the user a short summary — not a wall of text. Something like: "Tailored the resume for the Senior PM role at Acme. Emphasized your experimentation and B2B SaaS experience in the top half; surfaced the stakeholder management angle from your Globex bullets; pulled forward the Python/SQL skills since they're in the must-haves. Left the educational tech work since it's less relevant here. One gap: they want 'experience with PLG' and I couldn't find a clean match — worth addressing in the cover letter."

## Tailoring Intensity: Light vs Heavy

Not every application deserves a ground-up rewrite. Gauge intensity based on fit:

**Heavy tailoring (the full Step 1-6 workflow):** The role is a top target, the candidate is a strong-but-not-obvious fit, or the JD is unusually specific.

**Medium tailoring:** The role is a good fit for the master resume. Update the summary, reorder bullets in the most recent 2 roles, refresh the skills section. 30-45 minutes of work.

**Light tailoring:** The role is adjacent and speculative. Update the summary only, tweak the skills section, ship it. 10 minutes.

Ask the user (or infer) which level is appropriate if it's unclear.

## Truth Rules

These are non-negotiable:

1. **Never invent experience, titles, dates, or metrics.** Tailoring is about emphasis, not invention.
2. **Never take credit for work you didn't do.** "Contributed to" work can become "Partnered on" — not "Led."
3. **Don't inflate seniority.** If you were a Senior PM, don't rebrand yourself as a Principal PM for a role that requires one. Instead, highlight the highest-scope work you actually did.
4. **Be careful with percentages and dollar figures.** If the candidate doesn't remember the exact number, estimate honestly and note the basis. Don't make numbers up.
5. **If you're uncertain whether a claim in the master resume is true, flag it to the user** before amplifying it in the tailored version.

## Common Tailoring Mistakes to Avoid

- **Keyword stuffing without context.** Listing "Python" in skills when you've never used Python is both ATS fraud and interview-killing.
- **Over-optimizing for ATS at the expense of humans.** A resume that ranks #1 in the ATS but reads like a buzzword salad won't convert when the recruiter reads it.
- **Same resume for every role.** The whole point is differentiation. If you're sending the same PDF to 10 companies, you're getting generic results.
- **Losing the candidate's voice.** A tailored resume should still sound like the person. Avoid over-corporate rewriting that washes out their personality and specificity.
- **Ignoring the cover letter lever.** If there's a legitimate gap the resume can't fully close, the cover letter is where you bridge it. Flag this explicitly in the tailoring notes.

## Deliverables Checklist

For each tailored application, the user should walk away with:

- [ ] `applications/<company>_<role>/resume.md` — the tailored resume
- [ ] `applications/<company>_<role>/tailoring-notes.md` — what you changed and why, plus flagged gaps
- [ ] The job description saved as `applications/<company>_<role>/job-description.md` if not already there
- [ ] A brief summary in-chat of changes + any gaps that need interview or cover-letter treatment

After this, the user is ready to apply — or to run the cover-letter workflow with full context of what the resume emphasizes.
