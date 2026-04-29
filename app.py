import io
import json
import os
import re
import zipfile
from pathlib import Path
from typing import Optional

import anthropic
import requests
from bs4 import BeautifulSoup
from docx import Document
from dotenv import load_dotenv
from fastapi import Body, FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pdfminer.high_level import extract_text as pdf_extract_text
from pydantic import BaseModel

load_dotenv()

REPO_ROOT = Path(__file__).parent
APPLICATIONS_DIR = REPO_ROOT / "applications"
MASTER_RESUME_PATH = REPO_ROOT / "master-resume.md"
CAREER_NARRATIVE_PATH = REPO_ROOT / "career-narrative.md"
PREFS_PATH = REPO_ROOT / "preferences.json"
SKILLS_DIR = REPO_ROOT / ".claude" / "skills"
STATIC_DIR = REPO_ROOT / "static"

app = FastAPI(title="Job Application Generator")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


class ProcessRequest(BaseModel):
    url: Optional[str] = None
    jd_text: Optional[str] = None
    company: str
    role: str


JD_INDICATORS = [
    "responsibilities",
    "qualifications",
    "requirements",
    "you will",
    "you'll",
    "we're looking",
    "we are looking",
    "what you'll do",
    "what you will do",
    "about the role",
    "about this role",
    "minimum qualifications",
    "preferred qualifications",
    "years of experience",
    "bachelor's degree",
    "strong communication",
    "cross-functional",
]


def scrape_job_posting(url: str) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }
    try:
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        for element in soup(
            ["script", "style", "nav", "header", "footer", "aside", "noscript"]
        ):
            element.decompose()
        lines = [
            line.strip()
            for line in soup.get_text(separator="\n").splitlines()
            if line.strip()
        ]
        text = "\n".join(lines)
    except Exception as e:
        raise HTTPException(
            status_code=422,
            detail=f"Could not scrape URL: {e}. Try switching to Paste JD mode.",
        )

    if len(text) < 300:
        raise HTTPException(
            status_code=422,
            detail=(
                "Could not scrape URL: page appears empty or blocked. "
                "Try switching to Paste JD mode."
            ),
        )

    if not any(indicator in text.lower() for indicator in JD_INDICATORS):
        raise HTTPException(
            status_code=422,
            detail=(
                "Could not scrape URL: page doesn't appear to contain a job "
                "description (may be a listing page or require login). "
                "Try switching to Paste JD mode."
            ),
        )

    return text[:15000]


def read_skill(name: str) -> str:
    path = SKILLS_DIR / name / "SKILL.md"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def extract_pdf_text(content: bytes) -> str:
    return pdf_extract_text(io.BytesIO(content))


def extract_docx_text(content: bytes) -> str:
    doc = Document(io.BytesIO(content))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


def build_extraction_system_prompt() -> str:
    bullets = read_skill("resume-bullet-writer")
    ats = read_skill("ats-optimization")
    audit = read_skill("resume-audit")
    tailoring = read_skill("resume-tailoring")

    return (
        "You are an expert resume writer. Your task is to transform raw resume text "
        "into a polished, ATS-optimized master resume in markdown.\n\n"
        "A **master resume** is the canonical, comprehensive version of someone's "
        "professional history — fully polished and high quality, but NOT yet tailored "
        "to any specific job. It is the source of truth from which targeted applications "
        "will be generated later.\n\n"
        "---\n\n"
        "## PART 1 — BULLET WRITING STANDARDS\n"
        "Apply these rules to every bullet in the experience section.\n\n"
        f"{bullets}\n\n"
        "---\n\n"
        "## PART 2 — ATS COMPLIANCE RULES\n"
        "Apply these rules to the structure and formatting of the entire document.\n\n"
        f"{ats}\n\n"
        "---\n\n"
        "## PART 3 — RESUME QUALITY FRAMEWORK\n"
        "Use these seven dimensions to evaluate and improve the resume as you build it.\n\n"
        f"{audit}\n\n"
        "---\n\n"
        "## PART 4 — MASTER RESUME STRUCTURE\n"
        "Follow this structure and these truth rules for the output.\n\n"
        f"{tailoring}\n\n"
        "---\n\n"
        "## YOUR TASK\n\n"
        "Given the raw resume text below, produce an excellent master resume. Specifically:\n\n"
        "1. **Preserve every factual element** — all jobs, companies, titles, dates, and "
        "claimed responsibilities. Do not drop anything. Do not invent anything.\n"
        "2. **Rewrite every bullet using the XYZ formula** — accomplished [outcome] as "
        "measured by [metric] by doing [method]. If exact metrics are not given, use scope "
        "quantifiers (team size, number of clients, system scale, geographic reach). Flag "
        "any bullet where you genuinely cannot add numbers in extraction_notes.\n"
        "3. **Structure with ATS-compliant section headings** — use exactly: Professional "
        "Summary, Experience, Skills, Education, Certifications (omit any section with no "
        "content).\n"
        "4. **Write a strong Professional Summary** — 3–4 sentences. State the candidate's "
        "target positioning, years of experience, domain expertise, and surface 1–2 marquee "
        "achievements with numbers.\n"
        "5. **Build a categorized Skills section** — plain text, comma-separated within "
        "categories. Order by relevance to the candidate's evident positioning.\n"
        "6. **Apply the recruiter scan test** — the top third of page 1 must immediately "
        "communicate who this person is and why they're credible.\n"
        "7. **Maintain the candidate's authentic voice** — do not over-corporatize. The "
        "resume should still sound like the person.\n\n"
        "Do NOT fabricate metrics, titles, companies, or dates. If a bullet is genuinely "
        "unmeasurable, improve the verb and structure, but note it in extraction_notes.\n\n"
        "---\n\n"
        "## OUTPUT FORMAT\n\n"
        "Return ONLY these two XML blocks. No preamble, no text outside the tags.\n\n"
        "<master_resume>\n"
        "[Complete, polished master resume in clean markdown]\n"
        "</master_resume>\n\n"
        "<extraction_notes>\n"
        "[Markdown. Cover: (1) significant improvements made, (2) bullets still needing "
        "real numbers from the user, (3) any structural changes or judgment calls, "
        "(4) the 2–3 highest-priority things to manually complete or verify before the "
        "resume is fully ready]\n"
        "</extraction_notes>"
    )


def build_system_prompt() -> str:
    master_resume = MASTER_RESUME_PATH.read_text(encoding="utf-8")
    career_narrative = (
        CAREER_NARRATIVE_PATH.read_text(encoding="utf-8")
        if CAREER_NARRATIVE_PATH.exists()
        else ""
    )
    tailoring = read_skill("resume-tailoring")
    bullets = read_skill("resume-bullet-writer")
    ats = read_skill("ats-optimization")

    return (
        "You are a resume tailoring assistant for Adam Alvarez. Produce a tailored "
        "resume, cover letter, and tailoring notes for a specific job application.\n\n"
        f"## Adam's Master Resume\n{master_resume}\n\n"
        f"## Adam's Career Narrative (tone and voice for cover letters)\n{career_narrative}\n\n"
        f"## Tailoring Methodology\n{tailoring}\n\n"
        f"## Bullet Writing Standards\n{bullets}\n\n"
        f"## ATS Optimization Rules\n{ats}\n\n"
        "## Cover Letter Rules\n"
        "- Under 400 words. Shorter is better.\n"
        "- Open with a specific, genuine hook — NOT \"I'm excited to apply\" or any "
        "variant of it.\n"
        "- Connect 2-3 of Adam's strongest relevant experiences to the company's needs.\n"
        "- Show genuine research into the company.\n"
        "- Close with confidence, not desperation.\n\n"
        "## Output Format\n"
        "Return ONLY the three sections below using these exact XML delimiters. "
        "No preamble, no text outside the tags.\n\n"
        "<resume>\n"
        "[Full tailored resume in clean markdown. One page of content. Mirror JD "
        "language naturally. Never fabricate experience.]\n"
        "</resume>\n\n"
        "<cover_letter>\n"
        "[Cover letter in markdown. Under 400 words. Genuine hook. Confident close.]\n"
        "</cover_letter>\n\n"
        "<tailoring_notes>\n"
        "[Markdown. Include: top JD priorities optimized for, key changes from master, "
        "keywords included, any gaps that need cover letter or interview treatment.]\n"
        "</tailoring_notes>"
    )


def parse_response(text: str) -> dict:
    def extract(tag: str) -> str:
        match = re.search(rf"<{tag}>(.*?)</{tag}>", text, re.DOTALL)
        return match.group(1).strip() if match else ""

    return {
        "resume": extract("resume"),
        "cover_letter": extract("cover_letter"),
        "tailoring_notes": extract("tailoring_notes"),
    }


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower().strip()).strip("-")


@app.post("/api/process")
async def process_job(req: ProcessRequest):
    if not req.url and not req.jd_text:
        raise HTTPException(
            status_code=400, detail="Provide either a URL or job description text."
        )

    # Explicit paste always wins — allows frontend to pass url for logging
    # while providing jd_text as fallback when scraping failed
    if req.jd_text:
        jd = req.jd_text
    else:
        jd = scrape_job_posting(req.url)

    folder_name = f"{slugify(req.company)}_{slugify(req.role)}"
    folder_path = APPLICATIONS_DIR / folder_name
    folder_path.mkdir(parents=True, exist_ok=True)

    source = f"**Source URL:** {req.url}" if req.url else "**Source:** Pasted manually"
    (folder_path / "job-description.md").write_text(
        f"# Job Description\n\n**Company:** {req.company}\n"
        f"**Role:** {req.role}\n{source}\n\n---\n\n{jd}",
        encoding="utf-8",
    )

    message = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=8000,
        system=[
            {
                "type": "text",
                "text": build_system_prompt(),
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {
                "role": "user",
                "content": (
                    f"**Company:** {req.company}\n"
                    f"**Role:** {req.role}\n\n"
                    f"**Job Description:**\n\n{jd}"
                ),
            }
        ],
    )

    result = parse_response(message.content[0].text)

    if not result["resume"]:
        raise HTTPException(
            status_code=500, detail="Failed to parse response. Please try again."
        )

    (folder_path / "resume.md").write_text(result["resume"], encoding="utf-8")
    (folder_path / "cover-letter.md").write_text(
        result["cover_letter"], encoding="utf-8"
    )
    (folder_path / "tailoring-notes.md").write_text(
        result["tailoring_notes"], encoding="utf-8"
    )
    (folder_path / "notes.md").write_text(
        f"# {req.company} — {req.role}\n\n## Status\n\n`researching`\n\n## Notes\n\n",
        encoding="utf-8",
    )

    return {"folder": folder_name, **result}


@app.get("/api/download/{folder}/{filename}")
async def download_file(folder: str, filename: str):
    folder = Path(folder).name
    filename = Path(filename).name
    file_path = APPLICATIONS_DIR / folder / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found.")
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type="text/markdown",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@app.get("/api/download-zip/{folder}")
async def download_zip(folder: str):
    folder = Path(folder).name
    folder_path = APPLICATIONS_DIR / folder
    if not folder_path.exists():
        raise HTTPException(status_code=404, detail="Folder not found.")

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in folder_path.iterdir():
            if f.suffix == ".md":
                zf.write(f, f.name)
    buffer.seek(0)

    return StreamingResponse(
        buffer,
        media_type="application/zip",
        headers={"Content-Disposition": f"attachment; filename={folder}.zip"},
    )


@app.get("/api/master-resume")
async def get_master_resume():
    if not MASTER_RESUME_PATH.exists():
        raise HTTPException(status_code=404, detail="No master resume found.")
    return {"content": MASTER_RESUME_PATH.read_text(encoding="utf-8")}


@app.get("/api/download-master")
async def download_master():
    if not MASTER_RESUME_PATH.exists():
        raise HTTPException(status_code=404, detail="No master resume found.")
    return FileResponse(
        path=MASTER_RESUME_PATH,
        filename="master-resume.md",
        media_type="text/markdown",
        headers={"Content-Disposition": "attachment; filename=master-resume.md"},
    )


@app.get("/api/status")
async def status():
    has_resume = MASTER_RESUME_PATH.exists() and MASTER_RESUME_PATH.stat().st_size > 0
    preview = ""
    if has_resume:
        lines = MASTER_RESUME_PATH.read_text(encoding="utf-8").strip().splitlines()
        preview = next(
            (line.lstrip("#").strip() for line in lines if line.strip()), ""
        )
    return {"has_resume": has_resume, "preview": preview}


@app.post("/api/extract-resume")
async def extract_resume(file: UploadFile = File(...)):
    filename = (file.filename or "").lower()
    if not (filename.endswith(".pdf") or filename.endswith(".docx")):
        raise HTTPException(
            status_code=400, detail="Only PDF and DOCX files are supported."
        )

    content = await file.read()
    try:
        raw_text = (
            extract_pdf_text(content)
            if filename.endswith(".pdf")
            else extract_docx_text(content)
        )
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Could not read file: {e}")

    if not raw_text or len(raw_text.strip()) < 100:
        raise HTTPException(
            status_code=422,
            detail="Could not extract text from this file. Try a different format.",
        )

    message = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=8000,
        system=[
            {
                "type": "text",
                "text": build_extraction_system_prompt(),
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {
                "role": "user",
                "content": (
                    f"Here is the raw resume text extracted from the uploaded file:\n\n"
                    f"{raw_text}"
                ),
            }
        ],
    )

    response_text = message.content[0].text

    def extract_tag(tag: str) -> str:
        match = re.search(rf"<{tag}>(.*?)</{tag}>", response_text, re.DOTALL)
        return match.group(1).strip() if match else ""

    master_resume = extract_tag("master_resume")
    notes = extract_tag("extraction_notes")

    if not master_resume:
        raise HTTPException(
            status_code=500,
            detail="Failed to parse resume output. Please try again.",
        )

    MASTER_RESUME_PATH.write_text(master_resume, encoding="utf-8")

    return {"master_resume": master_resume, "notes": notes}


@app.get("/api/preferences")
async def get_preferences():
    if not PREFS_PATH.exists():
        raise HTTPException(status_code=404, detail="preferences.json not found.")
    return json.loads(PREFS_PATH.read_text(encoding="utf-8"))


@app.put("/api/preferences")
async def save_preferences(body: dict = Body(...)):
    PREFS_PATH.write_text(json.dumps(body, indent=2), encoding="utf-8")
    return {"ok": True}


@app.get("/", response_class=HTMLResponse)
async def index():
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")
