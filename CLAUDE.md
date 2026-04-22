# CLAUDE.md — Job Search Command Center

## Project Overview

This repo is a personal job search workspace powered by Claude Code. It covers every phase of the process: tailoring resumes, writing cover letters, prepping for interviews, tracking applications, and running an automated job-matching agent that emails a daily digest.

### First-time setup

1. Copy `.env.example` → `.env` and fill in your API key and Gmail credentials.
2. Copy `profile.example.md` → `profile.md` and fill in your background and scoring criteria (used by the agent).
3. Copy `master-resume.example.md` → `master-resume.md` and add your full resume.
4. Copy `career-narrative.example.md` → `career-narrative.md` and fill in your narrative.
5. Copy `target-roles.example.md` → `target-roles.md` and define your search criteria.
6. Edit `watchlist.json` with the companies you want the agent to monitor.
7. Edit `preferences.json` to set your score threshold, role types, and keyword filters.
8. Run `pip install -r requirements.txt`, then `uvicorn app:app --reload` for the web app.

---

## Directory Structure

```
job-search/
├── CLAUDE.md              # This file
├── master-resume.md       # My canonical resume (single source of truth)
├── career-narrative.md    # My career story, strengths, and positioning notes
├── target-roles.md        # Roles and industries I'm targeting, with criteria
├── applications/          # One subfolder per application
│   └── company-name_role-title/
│       ├── job-description.md   # Pasted JD
│       ├── resume.md            # Tailored resume for this role
│       ├── cover-letter.md      # Tailored cover letter
│       └── notes.md             # Research, prep notes, status updates
├── tracker.csv            # Application tracking spreadsheet
├── interview-prep/        # Interview prep materials
│   ├── behavioral-bank.md      # STAR stories organized by competency
│   └── company-name_prep.md    # Company-specific prep notes
├── templates/             # Reusable templates
│   ├── cover-letter-template.md
│   └── follow-up-email-template.md
└── research/              # Company and industry research
    └── company-name.md
```

**Always follow this structure.** Create folders and files as needed. Use lowercase kebab-case for folder/file names (e.g., `acme-corp_senior-pm/`).

---

## Key Workflows

### 1. Tailoring a Resume

When I provide a job description (or ask you to tailor my resume for a role):

1. Read `master-resume.md` for my full experience.
2. Read the job description carefully. Identify the top 5-7 requirements and preferences.
3. Produce a tailored `resume.md` that:
   - Reorders and emphasizes the most relevant bullets from my master resume.
   - Mirrors language and keywords from the JD naturally (not stuffed).
   - Keeps it to one page of content (concise, high-impact).
   - Never fabricates experience. Only reshape and highlight what's real.
4. Save it in the appropriate `applications/company-name_role-title/` folder.
5. Briefly explain what you changed and why.

### 2. Writing a Cover Letter

When I ask for a cover letter:

1. Read the tailored resume and job description for this role.
2. Read `career-narrative.md` for tone and positioning guidance.
3. Write a cover letter that:
   - Opens with a specific, genuine hook — not "I'm excited to apply."
   - Connects 2-3 of my strongest relevant experiences to their needs.
   - Shows I've researched the company (use `research/` notes if available).
   - Closes with confidence, not desperation.
   - Is under 400 words. Shorter is better.
4. Save as `cover-letter.md` in the application folder.

### 3. Application Tracking

`tracker.csv` has these columns:

```
company,role,date_applied,source,status,next_step,next_date,notes
```

Status values: `researching`, `applied`, `phone_screen`, `interview`, `final_round`, `offer`, `rejected`, `withdrawn`

When I tell you I've applied somewhere, add a row. When I give you a status update, update the relevant row. If the file doesn't exist yet, create it with headers.

### 4. Company Research

When I ask you to research a company:

1. Save findings to `research/company-name.md`.
2. Include: what they do, size/stage, culture signals, recent news, leadership, tech stack or tools (if relevant), interview process insights, and anything from Glassdoor/Blind/Levels.fyi that's useful.
3. Flag any yellow or red flags you notice.

### 5. Interview Prep

When I ask to prep for an interview:

1. Read the job description and my tailored resume for this role.
2. Read `interview-prep/behavioral-bank.md` for my existing STAR stories.
3. Generate likely interview questions (behavioral, situational, role-specific).
4. Suggest which of my STAR stories map to each question, or help me draft new ones.
5. If I want to do a mock interview, ask me questions one at a time and give constructive feedback on my answers.

### 6. Networking & Outreach

When I ask for help writing outreach messages (LinkedIn, email, etc.):

- Keep them short (under 150 words for cold outreach).
- Be human and specific — reference something real about the person or company.
- Never be sycophantic or generic. No "I'd love to pick your brain."
- Suggest a clear, low-commitment ask.

---

## Writing Style & Tone

- **Resume language:** Strong action verbs, quantified results where possible, concise. No buzzword soup. Write like a human, not a corporate template.
- **Cover letters:** Conversational-professional. Warm but confident. Show personality.
- **Outreach:** Casual-professional. Brief. Genuine.
- **All writing:** Never use "leverage" as a verb, "synergy," "passionate," "rockstar," "ninja," or "wear many hats." Avoid clichés aggressively.

---

## Important Rules

1. **Never invent experience.** You can reframe, reword, and highlight — but every claim must be grounded in what's actually in `master-resume.md`.
2. **Ask before overwriting.** If a tailored resume or cover letter already exists for a role, ask me before replacing it.
3. **Keep me informed.** After completing a task, give me a brief summary of what you did, not a wall of text.
4. **Default to Markdown** for all text documents. If I need a `.docx` or `.pdf`, I'll ask.
5. **When in doubt, check `master-resume.md` and `career-narrative.md`** — they are the source of truth about my background and how I want to present myself.

---

## Design System — Anthropic Design System

All UI in this project (`static/index.html` and any future interfaces) follows the Anthropic Design System. The full source is in `design-system/anthropic-design-system/`.

### Fonts (Google Fonts)
- **Headings / UI labels:** `DM Sans` (weights 400, 500, 600, 700)
- **Body / prose:** `Source Serif 4` (weights 400, 500)
- **Mono / code / overlines:** `JetBrains Mono` (weights 400, 500, 600)

### Colors
```
Background:       #faf9f5  (cream — never pure white)
Surface elevated: #ffffff  (cards on cream background)
Text primary:     #141413
Text secondary:   #6b6961
Text tertiary:    #b0aea5
Border:           #e8e6dc
Border subtle:    #f0eee6
Accent primary:   #d97757  (terracotta — CTAs, highlights, hover indicators)
Accent dark:      #c45e3a
Accent light:     #fdf0e8
Accent mid:       #f5d5c0
Blue accent:      #6a9bcc  (info states, focus rings)
Green accent:     #788c5d  (success states, tags)
Error:            #c45d4a
```

### Spacing (4px base unit)
`xs=4 sm=8 md=16 lg=24 xl=32 2xl=48 3xl=64 4xl=96 5xl=128`

### Border radius
`sm=4px md=8px lg=12px xl=16px full=9999px`
Cards: 12–14px. Inputs: 10px. Chips/tags: 6–8px.

### Shadows (warm-tinted, never cold gray)
```
sm: 0 1px 2px rgba(20,20,19,0.04)
md: 0 2px 8px rgba(20,20,19,0.06), 0 1px 2px rgba(20,20,19,0.04)
lg: 0 8px 24px rgba(20,20,19,0.08), 0 2px 8px rgba(20,20,19,0.04)
```

### Transitions
- `fast`: 120ms ease-out (hover color changes)
- `normal`: 200ms ease-out (state changes)
- `slow`: 350ms ease-in-out (page-level)

### Buttons
- Primary: `background #141413`, `color #faf9f5`
- Accent (CTA): `background #d97757`, `color white`
- Secondary/outline: `transparent`, `border 1px #e8e6dc`
- Hover all: `translateY(-1px)` + shadow

### Voice & Tone
- Warm but precise. No hype language ("revolutionary," "game-changing").
- Sentence case for UI labels — never ALL CAPS.
- No emoji in product UI.
- Error messages explain what happened without blame; success states are quiet.