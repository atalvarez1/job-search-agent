import io
import os
import re
import zipfile
from pathlib import Path
from typing import Optional

import anthropic
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

load_dotenv()

REPO_ROOT = Path(__file__).parent
APPLICATIONS_DIR = REPO_ROOT / "applications"
MASTER_RESUME_PATH = REPO_ROOT / "master-resume.md"
CAREER_NARRATIVE_PATH = REPO_ROOT / "career-narrative.md"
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
        for element in soup(["script", "style", "nav", "header", "footer", "aside", "noscript"]):
            element.decompose()
        lines = [line.strip() for line in soup.get_text(separator="\n").splitlines() if line.strip()]
        return "\n".join(lines)[:15000]
    except Exception as e:
        raise HTTPException(
            status_code=422,
            detail=f"Could not scrape URL: {e}. Try switching to Paste JD mode.",
        )


def read_skill(name: str) -> str:
    path = SKILLS_DIR / name / "SKILL.md.md"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def build_system_prompt() -> str:
    master_resume = MASTER_RESUME_PATH.read_text(encoding="utf-8")
    career_narrative = CAREER_NARRATIVE_PATH.read_text(encoding="utf-8")
    tailoring = read_skill("resume-tailoring")
    bullets = read_skill("resume-bullet-writer")
    ats = read_skill("ats-optimization")

    return f"""You are a resume tailoring assistant for Adam Alvarez. Produce a tailored resume, cover letter, and tailoring notes for a specific job application.

## Adam's Master Resume
{master_resume}

## Adam's Career Narrative (tone and voice for cover letters)
{career_narrative}

## Tailoring Methodology
{tailoring}

## Bullet Writing Standards
{bullets}

## ATS Optimization Rules
{ats}

## Cover Letter Rules
- Under 400 words. Shorter is better.
- Open with a specific, genuine hook — NOT "I'm excited to apply" or any variant of it.
- Connect 2-3 of Adam's strongest relevant experiences to the company's needs.
- Show genuine research into the company.
- Close with confidence, not desperation.

## Output Format
Return ONLY the three sections below using these exact XML delimiters. No preamble, no text outside the tags.

<resume>
[Full tailored resume in clean markdown. One page of content. Mirror JD language naturally. Never fabricate experience.]
</resume>

<cover_letter>
[Cover letter in markdown. Under 400 words. Genuine hook. Confident close.]
</cover_letter>

<tailoring_notes>
[Markdown. Include: top JD priorities optimized for, key changes from master, keywords included, any gaps that need cover letter or interview treatment.]
</tailoring_notes>"""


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
        raise HTTPException(status_code=400, detail="Provide either a URL or job description text.")

    jd = scrape_job_posting(req.url) if req.url else req.jd_text

    folder_name = f"{slugify(req.company)}_{slugify(req.role)}"
    folder_path = APPLICATIONS_DIR / folder_name
    folder_path.mkdir(parents=True, exist_ok=True)

    source = f"**Source URL:** {req.url}" if req.url else "**Source:** Pasted manually"
    (folder_path / "job-description.md").write_text(
        f"# Job Description\n\n**Company:** {req.company}\n**Role:** {req.role}\n{source}\n\n---\n\n{jd}",
        encoding="utf-8",
    )

    message = client.messages.create(
        model="claude-opus-4-7",  # switch to claude-sonnet-4-6 for faster/cheaper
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
        raise HTTPException(status_code=500, detail="Failed to parse response. Please try again.")

    (folder_path / "resume.md").write_text(result["resume"], encoding="utf-8")
    (folder_path / "cover-letter.md").write_text(result["cover_letter"], encoding="utf-8")
    (folder_path / "tailoring-notes.md").write_text(result["tailoring_notes"], encoding="utf-8")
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


@app.get("/", response_class=HTMLResponse)
async def index():
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")
