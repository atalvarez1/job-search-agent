---
name: ats-optimization
description: Optimize resumes to pass Applicant Tracking Systems (ATS) like Workday, Greenhouse, Lever, and Taleo. Use this skill whenever the user is preparing a resume for online job applications, asks about ATS, keyword optimization, resume formatting, parsing issues, "beating the bots," or wants their resume to rank higher in recruiter searches. Also trigger when reviewing a resume that uses tables, columns, graphics, or unconventional section headers that will likely fail ATS parsing.
---

# ATS Optimization

An ATS is the gatekeeper: over 90% of large companies use one, and roughly 75% of resumes are filtered out before a human ever sees them. The causes are almost always the same — broken formatting that scrambles the parse, or missing keywords that cause the resume to rank poorly in recruiter searches. This skill makes sure neither happens.

Important mindset: **ATS optimization is not "gaming the system."** It's making sure your real qualifications are accurately read and ranked. Keyword stuffing without substance is both unethical and detectable. The goal is honest clarity, not manipulation.

## How ATS Actually Works

Understanding the mechanism matters for making good decisions:

1. **Parse** — The ATS extracts text from the uploaded file into structured fields: contact info, work experience (company, title, dates, bullets), education, skills.
2. **Score** — The system scores the resume against the job description, primarily via keyword matching. 99.7% of recruiters use keyword filters.
3. **Rank** — Resumes are ranked. Recruiters typically review the top-ranked candidates first and most carefully.
4. **Search** — Even after initial screening, recruiters search their ATS database with keyword filters to find candidates for new roles. Your resume needs to surface in those searches, which means it has to contain the exact terms they search for.

Two failure modes to defend against:
- **Parsing failure:** The ATS can't extract your info cleanly, so your experience looks like gibberish or is missing entirely.
- **Keyword mismatch:** Your resume parses fine but doesn't contain the language recruiters are searching for, so it ranks low.

## Format Rules: What Breaks the Parse

These rules are non-negotiable for any resume being submitted through an online application.

### File format
- **Submit `.docx` by default.** It's the most reliably parsed format across all major ATS platforms.
- **`.pdf` is acceptable** if generated from Word or a text-based tool (not scanned). Modern ATS handle clean PDFs fine. Never upload a scanned PDF — it has no extractable text.
- **Never submit** `.pages`, `.txt` (unless requested), or image files.

### Layout
- **Single-column only.** Multi-column layouts are the #1 cause of parse failure. The ATS reads left-to-right, top-to-bottom — a two-column layout can interleave your name with job titles in ways that render your resume incoherent.
- **No tables.** Even for skills lists. Use plain text lists instead.
- **No text boxes.** Content inside text boxes is often skipped entirely.
- **No headers/footers.** Critical info (like contact details) placed in Word's header/footer regions frequently doesn't get parsed.
- **No images, logos, photos, icons, or graphics.** These either get ignored or can corrupt the parse of nearby text.
- **No skill bars, star ratings, or charts.** Visual ratings of your skills are meaningless to an ATS.
- **No fancy bullets.** Use standard round bullets (•) or dashes. Symbols like ► or ✓ sometimes fail to parse.

### Typography
- **Standard fonts only:** Calibri, Arial, Helvetica, Georgia, Times New Roman, Cambria. 10-12 pt body, 14-16 pt for name.
- **No text in headers as images.** Your name should be typed text, not a styled graphic.

### Section headings
Use conventional, unmistakable section names. ATS systems look for these specific strings:

- `Professional Summary` or `Summary` (not "About Me" or "Who I Am")
- `Experience` or `Professional Experience` or `Work Experience` (not "Career Journey" or "Where I've Been")
- `Education` (not "Academic Background" unless you also use the word Education)
- `Skills` (not "Toolkit" or "What I Bring")
- `Certifications`, `Projects`, `Publications` as applicable

Clever section names hurt you. Save creativity for the content, not the labels.

### Dates and locations
- **Consistent date format:** `Jan 2022 – Present` or `2022 – 2024`. Pick one and stick to it.
- **Don't skip months** if you've had short stints or gaps — the ATS uses these to calculate tenure and years of experience.
- **City, State** for locations. If fully remote, note it as "Remote" with a city if relevant for geographic filters.

### Job title labeling
If your company gave you an unusual internal title, include a recognizable equivalent in parentheses. This preserves honesty while improving ATS matching.

Example:
- `Product Ninja (Senior Product Manager) — Acme Corp — Jan 2022 – Present`

## Keyword Strategy: What Makes You Rank

### Extract keywords from the job description first

Every tailored resume starts by pulling the right keywords from the target JD. Look for:

1. **Hard skills** — specific tools, platforms, languages, certifications (e.g., "Salesforce," "Python," "PMP," "SOC 2")
2. **Methodologies** — processes and frameworks (e.g., "Agile," "Scrum," "OKRs," "Lean Six Sigma")
3. **Role-specific verbs** — what they want you to be able to *do* (e.g., "stakeholder management," "forecasting," "A/B testing")
4. **Domain terms** — industry-specific language (e.g., "ARR," "churn," "EHR," "GTM")
5. **The exact job title** and common variations
6. **Years of experience** requirements and seniority indicators

Put the top 10-15 keywords from the JD somewhere in your resume, wherever they honestly apply.

### Use exact terminology, not synonyms

ATS systems are surprisingly literal. If the job description says "Adobe Creative Suite," don't write "Adobe Creative Cloud" — the keyword filter may miss you. If they say "stakeholder management," use "stakeholder management" (not just "stakeholder engagement"). Match their phrasing.

**Include both spellings/forms** for ambiguous terms when reasonable:
- "Customer Relationship Management (CRM)"
- "Search Engine Optimization (SEO)"
- "Master of Business Administration (MBA)"

### Place keywords strategically

Keyword *placement* matters as much as keyword *presence*. Priority zones:

1. **Headline / job title** directly under your name (if you use one): This is prime real estate. Example: `Senior Product Manager | B2B SaaS | Growth, Experimentation, GTM`
2. **Professional summary:** 2-4 sentences at the top. Should mirror the job title and include 3-5 critical keywords.
3. **Skills section:** A categorized, text-based list near the top. Include both hard skills and methodologies.
4. **First half of your most recent role:** The first 2-3 bullets of your most recent job should weave in top JD keywords naturally.

### Embed keywords inside achievement bullets, not as standalone lists

Keywords surrounded by context outperform keywords in isolation. Both the ATS and the recruiter gain signal.

- Weak: "Skills: Power BI, SQL, data visualization" (fine for the skills section)
- Strong (in experience): "Built Power BI dashboards backed by SQL queries that reduced weekly reporting time by 4 hours across 3 regional teams."

Both versions should appear on the resume — the skills list for fast scanning and ATS matching, the in-context mention for proof.

### Keyword density, not keyword stuffing

Mention each critical keyword 1-3 times across the resume. A keyword that appears zero times is invisible; a keyword that appears ten times is suspicious. If the job description emphasizes a term heavily (it appears in the title, the summary, and multiple requirement bullets), aim for 2-3 mentions in your resume. For secondary keywords, one mention is enough.

## The Skills Section: How to Structure It

Create a plain-text, categorized skills section. Example:

```
Skills
Technical: Python, SQL, Airflow, dbt, Snowflake, Tableau
Methods: A/B testing, experimental design, causal inference, stakeholder management
Tools: Jira, Confluence, Git, Figma
```

Rules:
- Plain text, comma-separated. No bars, stars, or graphics.
- Categorize when you have more than 8-10 skills total.
- Every item here should also appear in context somewhere else in the resume (either in a bullet or the summary). If it's important enough to list, there should be evidence elsewhere.
- Order skills within each line by relevance to the target job, not alphabetically.

## Common ATS-Killers to Hunt For

When auditing a resume for ATS compatibility, scan for these red flags and fix them:

- [ ] Multi-column layout → convert to single-column
- [ ] Tables anywhere → convert to plain lists
- [ ] Contact info in the header region → move into the body
- [ ] Logos, photos, graphics → delete
- [ ] Skill rating bars or stars → convert to plain text list
- [ ] Non-standard section headings → rename to conventional names
- [ ] Inconsistent date formats → standardize
- [ ] Job titles missing recognizable equivalents → add them in parens
- [ ] Missing keywords from the target JD → weave them in honestly
- [ ] Text boxes → move content into the main body
- [ ] Scanned PDF or image-based resume → regenerate from source

## The Two-Version Strategy

For any given application, the user may benefit from maintaining two versions:

1. **ATS version** — single-column, plain formatting, keyword-optimized. Use for online applications and job boards.
2. **Designed version** — can use subtle two-column layouts, accent colors, custom typography. Use for recruiter emails, networking, in-person interviews, and portfolio/website display.

When preparing a tailored resume, default to the ATS version unless the user has specifically said the submission channel is direct (not through a job portal).

## The Final ATS Check

Before delivering an ATS-optimized resume, verify:

- [ ] Single column, no tables, no text boxes, no images
- [ ] Standard section headings (Experience, Education, Skills, Summary)
- [ ] Contact info in the body, not a header/footer
- [ ] 10-15 of the top keywords from the JD appear somewhere, honestly
- [ ] Job titles are recognizable (or disambiguated in parens)
- [ ] Dates are consistent and include months for short tenures
- [ ] Skills section is a plain text categorized list
- [ ] File is `.docx` (or clean `.pdf` from a text source)
- [ ] A quick "paste into plain text" test: copy the whole resume, paste into Notepad/TextEdit. If the result is jumbled or missing content, the ATS will mangle it too. Fix and re-test.

That last test is the single most useful ATS sanity check that exists — do it every time.
