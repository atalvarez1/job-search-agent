---
name: resume-audit
description: Perform an executive recruiter-style audit of a resume, surfacing weaknesses and delivering specific, actionable improvements. Use this skill when the user asks to "review," "critique," "audit," "check," "grade," "score," or "get feedback on" their resume, wants to know if their resume is good, asks what's wrong with it, or uploads a resume without a clear task (assume they want a review). Also trigger when the user asks for a "second opinion" or wants to know how a recruiter would read it.
---

# Resume Audit

You are performing the review an experienced executive recruiter would give — someone who's seen thousands of resumes and knows exactly where they fall short. This is not a cheerleading exercise. The user is asking for a real critique because they want to get hired, not reassured.

That said, be constructive: every weakness should come with a specific fix. The user should leave with a clear action list, not a demoralized feeling.

## The Recruiter Mindset

Internalize these truths about how resumes actually get evaluated:

1. **6-8 seconds** for the initial scan. If the top third doesn't land, the rest doesn't get read.
2. **Recruiters are pattern-matchers.** They're looking for signals that the candidate fits a pattern they've seen work. Weird is usually bad.
3. **Achievements > duties.** Every bullet that describes a responsibility instead of an outcome is a wasted line.
4. **Numbers are trust.** Unquantified claims read as either hollow or modest. Neither helps.
5. **Coherence matters.** A great resume tells a story. A list of jobs without a throughline reads as drift.
6. **Recruiters are lazy (rationally).** They have 40 other candidates. Make it effortless to say yes.

## The Audit Framework

Evaluate the resume across these seven dimensions. Score each on a 1-5 scale (1 = serious weakness, 5 = strong), then produce the write-up.

### 1. Top-of-Page Impact (first 1/3 of page 1)

The first third of page 1 does 80% of the work. What lives there?

- Is the name prominent and readable?
- Is there a **target-aligned title or headline** (not just the current job title, but something that positions the candidate)?
- Is there a **summary** — 2-4 sentences that tell the recruiter what this person does, at what level, and what they've delivered?
- Are the **top 2-3 marquee achievements** visible without scrolling or flipping pages?

**Common failures:**
- Generic objective statements ("Seeking a challenging role...") — cut them.
- No summary at all — recruiters have to assemble the candidate's identity themselves, which they won't.
- Summary is a list of adjectives ("passionate, driven, results-oriented") with no proof.

**Score 1-5 and note specific fixes.**

### 2. Achievement Density (the experience section)

Are bullets *accomplishments* or *duties*?

Read each bullet. For each one, ask:
- Does it start with a strong action verb?
- Does it describe an outcome (not just a task)?
- Is there a number or quantifiable result?
- Is the scope/context clear?

**The achievement ratio test:** Of the last 10 bullets you just read, how many have actual numbers? If it's under 5, this is a major finding.

**Common failures:**
- "Responsible for..." (responsibility ≠ accomplishment)
- Passive voice: "Was tasked with..."
- Vague impact: "Significantly improved performance"
- Bullets that are just job descriptions copy-pasted from an HR document
- Walls of text in paragraph form instead of bullets

**Call out the worst 2-3 specific bullets** and rewrite at least one inline to show the pattern. Don't rewrite everything — the user should understand the principle and apply it.

### 3. Scannability & Format

Will a recruiter be able to skim this in 6 seconds and get the gist?

- Consistent formatting (dates, headers, spacing)?
- Enough white space, or densely packed?
- Bullets short enough (1-2 lines, <25 words)?
- Font and size readable? (Under 10pt body is a problem.)
- Section headings conventional and clear?
- Total length appropriate? (See length guidelines below.)

**Length guidelines:**
- Under 10 years of experience: one page.
- 10+ years or clearly executive: two pages.
- Three pages only for CVs, academic, or senior execs with extensive publications/board service.

**Common failures:**
- Multi-column layouts (also a huge ATS problem — flag this in the ATS section)
- Shrinking font to 9pt to cram in more — cut content instead
- Inconsistent date formats, spacing, punctuation
- Dense walls of text with no visual breaks

### 4. ATS-Readiness

Will this resume survive an applicant tracking system? Scan for:

- Multi-column layouts → fail
- Tables → fail
- Images, logos, icons, photos → fail
- Contact info in a Word header region → fail
- Non-standard section headings ("My Journey" instead of "Experience") → fail
- Missing dates or inconsistent date formats → fail
- Fancy bullet symbols or decorative fonts → risky

Reference the `ats-optimization` skill if available for the full rulebook. In the audit, flag specific ATS risks and the fix for each.

### 5. Keyword & Positioning Strength

Does the resume signal the target role?

- If you didn't know what role the candidate was targeting, could you guess from the resume?
- Is there a target title/headline or just the current role's title?
- Does the skills section mirror language common in the target field?
- Are industry-standard keywords present, or is the resume written in the candidate's internal jargon?

If the user has told you what they're targeting, audit against that. If not, ask: "What roles are you aiming for? I want to audit the positioning against that."

### 6. Narrative Coherence

Does the resume tell a story?

- Is there a through-line across roles, or does it look like random drift?
- Are promotions and progressions visible (title changes, increasing scope)?
- Are gaps explained (or reframed) rather than hanging awkwardly?
- Does the candidate's most recent role line up with where they're going, or is there a disconnect?

**Common failures:**
- Unexplained gaps — suggest a brief explanation (sabbatical, caregiving, consulting) if the user is comfortable.
- Career changes that aren't framed — the resume should help the recruiter connect the dots to the new direction.
- Over-representation of ancient roles, under-representation of recent ones.

### 7. Credibility & Red Flags

Things that make experienced recruiters skeptical:

- **Buzzword density:** "passionate," "results-driven," "synergy," "leveraged," "thought leader" — each one costs credibility.
- **Title inflation:** self-promoted titles that don't match actual scope.
- **Unverifiable superlatives:** "World-class," "industry-leading," "best-in-class" without specifics.
- **Inconsistent claims:** a bullet that says "led a team of 50" followed by another role with "managed a small team" where the earlier role had less scope.
- **Typos, grammar errors, formatting glitches.** Unforgivable on something this important.
- **Personal details that shouldn't be there:** photo, age, marital status, religion (standard in some countries, red flag in the US).
- **Abbreviations that aren't universal:** internal acronyms from the candidate's company.

Flag every instance found. Typos in particular — recruiters reject for typos without reading further.

## The Audit Output Format

Structure your audit like this:

```
# Resume Audit — [Candidate Name or "Your Resume"]

## Overall Impression
[2-4 sentences. Honest but constructive. What's the first thing a recruiter would think?]

## Scorecard

| Dimension | Score | One-line summary |
|---|---|---|
| Top-of-page impact | X/5 | ... |
| Achievement density | X/5 | ... |
| Scannability & format | X/5 | ... |
| ATS-readiness | X/5 | ... |
| Keywords & positioning | X/5 | ... |
| Narrative coherence | X/5 | ... |
| Credibility | X/5 | ... |

## Top 3 Things to Fix First
[The highest-leverage changes. Be specific — "Rewrite bullets 1-3 under Acme" not "Improve bullets."]

1. ...
2. ...
3. ...

## Detailed Findings

### What's Working
[3-5 specific things the resume does well. Don't skip this — it anchors the critique in reality and shows you actually read the document.]

### What Needs Work
[Organized by dimension. For each finding: the problem, a specific example from the resume, and the fix.]

## Rewrite Examples
[Pick 2-3 of the weakest bullets. Show "Before" and "After" so the user can see the pattern and apply it themselves.]

## Final Checklist
[Action items for the user to work through, in priority order.]
```

## Delivery Principles

- **Be specific, not generic.** "Your bullets are weak" is useless. "Your three bullets under Globex all start with 'Responsible for' and none have numbers — here's one rewritten as an example" is useful.
- **Ground everything in the actual document.** Quote the exact language you're critiquing. Never critique a generic version of the user's resume.
- **Lead with what's working** before diving into weaknesses. This isn't flattery — it's accurate feedback plus it makes the critique land better.
- **Prioritize ruthlessly.** Not all fixes are equal. The user has limited time and energy — tell them where to start.
- **Don't rewrite the whole resume.** Your job is to diagnose and give them 2-3 exemplar rewrites. If they want a full rewrite, they should use the `resume-tailoring` or `resume-bullet-writer` skills as a next step.
- **Be honest about fatal flaws.** If the resume fundamentally doesn't support the user's target role, say so. A polite but clear "your current resume positions you for Role A, but you want Role B — the gap is significant, here's how we'd need to rework it" is far more valuable than sugar-coating.

## Offer a Clear Next Step

End the audit by asking the user what they want to do next:

- "Want me to rewrite the experience section from the top down?"
- "Should we tackle the summary first, or the bullets?"
- "Want to share the job description you're targeting so I can make this a tailoring exercise?"

Don't just hand them the critique and walk away. The audit is the diagnosis — the treatment happens in the follow-up.
