"""
Job Search Agent
Fetches postings from target companies, scores with Claude,
deduplicates, and sends an email digest of matches scoring 7+.
"""
import json
import os
import re
import smtplib
import urllib.parse
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

import anthropic
import requests
from dotenv import load_dotenv

load_dotenv()

REPO_ROOT      = Path(__file__).parent
SEEN_FILE      = REPO_ROOT / "seen_jobs.json"
WATCHLIST_PATH = REPO_ROOT / "watchlist.json"
PREFS_PATH     = REPO_ROOT / "preferences.json"
PROFILE_PATH   = REPO_ROOT / "profile.md"
TARGET_ROLES   = REPO_ROOT / "target-roles.md"
APP_URL        = "http://localhost:8000"

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def load_prefs() -> dict:
    return json.loads(PREFS_PATH.read_text())


# ── Deduplication ─────────────────────────────────────────────────────────────

def load_seen() -> set:
    return set(json.loads(SEEN_FILE.read_text())) if SEEN_FILE.exists() else set()

def save_seen(seen: set):
    SEEN_FILE.write_text(json.dumps(sorted(seen), indent=2))


# ── Fetchers ──────────────────────────────────────────────────────────────────

def fetch_greenhouse(display_name: str, slug: str) -> list[dict]:
    url = f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true"
    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        return [
            {
                "id": f"gh:{slug}:{j['id']}",
                "title": j["title"],
                "company": display_name,
                "url": j.get("absolute_url", ""),
                "location": ", ".join(o.get("name", "") for o in j.get("offices", [])) or "Unknown",
                "description": j.get("content", "")[:3000],
                "posted_at": j.get("updated_at"),
            }
            for j in r.json().get("jobs", [])
        ]
    except Exception as e:
        print(f"  [skip] Greenhouse/{slug}: {e}")
        return []


def fetch_lever(display_name: str, slug: str) -> list[dict]:
    url = f"https://api.lever.co/v0/postings/{slug}?mode=json"
    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        return [
            {
                "id": f"lv:{slug}:{j['id']}",
                "title": j["text"],
                "company": display_name,
                "url": j.get("hostedUrl", ""),
                "location": j.get("categories", {}).get("location", "Unknown"),
                "description": (j.get("descriptionPlain") or j.get("description", ""))[:3000],
                # Lever returns Unix ms; convert to ISO string for consistency
                "posted_at": datetime.fromtimestamp(
                    j["createdAt"] / 1000, tz=timezone.utc
                ).isoformat() if j.get("createdAt") else None,
            }
            for j in r.json()
        ]
    except Exception as e:
        print(f"  [skip] Lever/{slug}: {e}")
        return []


def fetch_all(watchlist: list[dict]) -> list[dict]:
    jobs = []
    for co in watchlist:
        name = co["name"]
        before = len(jobs)
        if slug := co.get("greenhouse"):
            jobs.extend(fetch_greenhouse(name, slug))
        if slug := co.get("lever"):
            jobs.extend(fetch_lever(name, slug))
        print(f"  {name}: {len(jobs) - before} postings")
    return jobs


# ── Date filtering ───────────────────────────────────────────────────────────

RECENCY_DAYS = {"3d": 3, "7d": 7, "14d": 14, "30d": 30}

def within_recency(job: dict, window: str) -> bool:
    """Return True if the job was posted within the given window, or if date is unavailable."""
    days = RECENCY_DAYS.get(window)
    if not days or not job.get("posted_at"):
        return True  # no filter or no date — let it through
    try:
        posted = datetime.fromisoformat(job["posted_at"])
        if posted.tzinfo is None:
            posted = posted.replace(tzinfo=timezone.utc)
        cutoff = datetime.now(tz=timezone.utc) - timedelta(days=days)
        return posted >= cutoff
    except (ValueError, TypeError):
        return True  # unparseable date — let it through


# ── Scoring ───────────────────────────────────────────────────────────────────

def _load_score_system() -> str:
    if not PROFILE_PATH.exists():
        raise FileNotFoundError(
            f"profile.md not found. Copy profile.example.md to profile.md and fill in your details."
        )
    profile = PROFILE_PATH.read_text().strip()
    return f"""You score job postings against a candidate's search criteria.

{profile}

Return ONLY valid JSON, no other text:
{{
  "score": <integer 1-10>,
  "fit_summary": "<2 sentences: be specific about why this fits or doesn't fit the candidate's background>",
  "role_category": "<solutions-engineer | csm | implementation | tam | pm | sales | engineering | other>",
  "remote": <true | false>,
  "ai_focus": <true | false>
}}"""

SCORE_SYSTEM = _load_score_system()


def score_job(job: dict, prefs: dict | None = None) -> dict | None:
    context = ""
    if prefs:
        work_types = prefs.get("work_type", [])
        preferred_kw = prefs.get("keywords", {}).get("preferred", [])
        include_roles = prefs.get("role_types", {}).get("include", [])
        locations_ok = prefs.get("locations_allowed", [])
        locations_exc = prefs.get("locations_excluded", [])
        comp = prefs.get("compensation", {})

        if work_types:
            context += f"\nPreferred work type: {', '.join(work_types)}."
        if include_roles:
            context += f"\nTarget role categories: {include_roles}."
        if preferred_kw:
            context += f"\nPreferred keywords (boost score if present): {preferred_kw}."
        if locations_ok:
            context += f"\nPreferred locations: {', '.join(locations_ok)}."
        if locations_exc:
            context += f"\nLocations to avoid (penalize if required): {', '.join(locations_exc)}."
        if comp.get("min_base_usd"):
            context += (
                f"\nMinimum acceptable base salary: ${comp['min_base_usd']:,}/yr. "
                "Penalize roles that appear to pay below this."
            )
        if comp.get("notes"):
            context += f"\nAdditional compensation context: {comp['notes']}."

    prompt = (
        f"Company: {job['company']}\n"
        f"Role: {job['title']}\n"
        f"Location: {job['location']}\n"
        f"{context}\n\n"
        f"Job Description:\n{job['description']}"
    )
    try:
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=300,
            system=SCORE_SYSTEM,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = msg.content[0].text.strip()
        match = re.search(r"\{.*\}", raw, re.DOTALL)
        if match:
            result = json.loads(match.group())
            result["job"] = job
            return result
    except Exception as e:
        print(f"  [score error] {job['title']} @ {job['company']}: {e}")
    return None


# ── Email ─────────────────────────────────────────────────────────────────────

def score_color(s: int) -> str:
    if s >= 9: return "#22c55e"
    if s >= 7: return "#e8a838"
    return "#f87171"


def badge(label: str, bg: str, fg: str, border: str) -> str:
    style = (
        f"display:inline-block;background:{bg};color:{fg};border:1px solid {border};"
        "padding:2px 8px;border-radius:3px;font-family:monospace;font-size:10px;"
        "font-weight:600;letter-spacing:0.08em;text-transform:uppercase;"
    )
    return f'<span style="{style}">{label}</span>'


def build_card(m: dict) -> str:
    job    = m["job"]
    color  = score_color(m["score"])
    params = urllib.parse.urlencode({"url": job["url"], "company": job["company"], "role": job["title"]})
    app_link = f"{APP_URL}?{params}"

    badges = ""
    if m.get("ai_focus"):
        badges += badge("AI", "#0f1f0f", "#4ade80", "#166534") + "&nbsp;"
    if m.get("remote"):
        badges += badge("Remote", "#0f1525", "#60a5fa", "#1e3a5f") + "&nbsp;"

    return f"""
<div style="background:#141414;border:1px solid #222;border-radius:6px;padding:20px 22px;margin-bottom:14px;">
  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:16px;margin-bottom:10px;">
    <div>
      <div style="font-family:monospace;font-size:10px;color:#555;letter-spacing:0.12em;text-transform:uppercase;margin-bottom:5px;">{job['company']}</div>
      <div style="font-size:16px;font-weight:600;color:#e2e2e2;line-height:1.3;">{job['title']}</div>
      <div style="font-family:monospace;font-size:11px;color:#444;margin-top:4px;">{job['location']}</div>
    </div>
    <div style="text-align:right;flex-shrink:0;">
      <div style="font-family:monospace;font-size:30px;font-weight:700;color:{color};line-height:1;">{m['score']}</div>
      <div style="font-family:monospace;font-size:10px;color:#444;">/10</div>
    </div>
  </div>
  <div style="margin-bottom:12px;">{badges}</div>
  <div style="font-size:13px;color:#999;line-height:1.65;border-left:2px solid #252525;padding-left:12px;margin-bottom:18px;">{m['fit_summary']}</div>
  <div style="display:flex;gap:10px;flex-wrap:wrap;">
    <a href="{job['url']}" style="padding:7px 14px;background:transparent;border:1px solid #2a2a2a;border-radius:3px;color:#888;font-family:monospace;font-size:10px;font-weight:600;letter-spacing:0.1em;text-decoration:none;text-transform:uppercase;">View Posting ↗</a>
    <a href="{app_link}" style="padding:7px 14px;background:#e8a838;border:1px solid #e8a838;border-radius:3px;color:#000;font-family:monospace;font-size:10px;font-weight:700;letter-spacing:0.1em;text-decoration:none;text-transform:uppercase;">Generate Assets →</a>
  </div>
</div>"""


def build_email(matches: list[dict]) -> str:
    date_str = datetime.now().strftime("%B %d, %Y")
    n = len(matches)
    cards = "".join(build_card(m) for m in matches)
    return f"""<!DOCTYPE html><html><head><meta charset="UTF-8"></head>
<body style="margin:0;padding:0;background:#0a0a0a;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;">
<div style="max-width:640px;margin:0 auto;padding:36px 20px;">
  <div style="margin-bottom:28px;padding-bottom:20px;border-bottom:1px solid #1a1a1a;">
    <div style="font-family:monospace;font-size:10px;color:#444;letter-spacing:0.15em;text-transform:uppercase;margin-bottom:8px;">Adam.AJG · Job Digest</div>
    <div style="font-size:24px;font-weight:600;color:#e2e2e2;">{n} match{'es' if n != 1 else ''} · {date_str}</div>
    <div style="font-family:monospace;font-size:11px;color:#444;margin-top:5px;">Scored {SCORE_THRESHOLD}+ / 10 · sorted by fit</div>
  </div>
  {cards}
  <div style="margin-top:28px;padding-top:18px;border-top:1px solid #161616;font-family:monospace;font-size:10px;color:#2a2a2a;text-align:center;letter-spacing:0.1em;">
    ADAM.AJG · LOCAL AGENT · {date_str.upper()}
  </div>
</div>
</body></html>"""


def send_email(matches: list[dict]):
    smtp_user = os.getenv("GMAIL_USER")
    smtp_pass = os.getenv("GMAIL_APP_PASSWORD")
    to_addr   = os.getenv("NOTIFY_EMAIL", smtp_user)

    if not smtp_user or not smtp_pass:
        print("\n[!] Email not configured. Add GMAIL_USER and GMAIL_APP_PASSWORD to .env")
        print(f"    Would have sent {len(matches)} matches.")
        return

    date_str = datetime.now().strftime("%b %d, %Y")
    n = len(matches)
    subject = f"Job Digest — {n} match{'es' if n != 1 else ''} · {date_str}"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"]    = smtp_user
    msg["To"]      = to_addr
    msg.attach(MIMEText(build_email(matches), "html"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(smtp_user, smtp_pass)
        server.sendmail(smtp_user, to_addr, msg.as_string())

    print(f"  Email sent → {to_addr}")


# ── Entry point ───────────────────────────────────────────────────────────────

def run():
    print(f"\n{'─'*52}")
    print(f"  Job Agent  ·  {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"{'─'*52}")

    prefs     = load_prefs()
    watchlist = json.loads(WATCHLIST_PATH.read_text())
    seen      = load_seen()

    threshold   = prefs.get("score_threshold", 7)
    max_matches = prefs.get("max_matches_per_digest", 10)
    excluded_co = {c.lower() for c in prefs.get("excluded_companies", [])}

    # Filter watchlist against excluded companies
    watchlist = [c for c in watchlist if c["name"].lower() not in excluded_co]

    print(f"\nFetching from {len(watchlist)} companies...")
    all_jobs = fetch_all(watchlist)

    # Pre-filter: excluded keywords in title
    kw_exclude = [k.lower() for k in prefs.get("keywords", {}).get("excluded", [])]
    all_jobs = [
        j for j in all_jobs
        if not any(kw in j["title"].lower() for kw in kw_exclude)
    ]

    # Pre-filter: recency
    recency = prefs.get("date_posted")
    if recency and recency != "all":
        before = len(all_jobs)
        all_jobs = [j for j in all_jobs if within_recency(j, recency)]
        print(f"  Recency filter ({recency}): {before} → {len(all_jobs)} postings")

    new_jobs = [j for j in all_jobs if j["id"] not in seen]
    print(f"\nTotal: {len(all_jobs)}  ·  New: {len(new_jobs)}")

    if not new_jobs:
        print("Nothing new to score — done.")
        return

    print(f"\nScoring {len(new_jobs)} postings with Claude Haiku...")
    matches = []
    for job in new_jobs:
        result = score_job(job, prefs)
        seen.add(job["id"])
        if result:
            s = result["score"]
            flag = "✓" if s >= threshold else "·"
            print(f"  {flag} [{s}/10] {job['title']} @ {job['company']}")
            if s >= threshold:
                matches.append(result)

    save_seen(seen)

    matches = sorted(matches, key=lambda x: x["score"], reverse=True)[:max_matches]
    print(f"\nMatches {threshold}+: {len(matches)}")

    if not matches:
        print("No matches above threshold — no email sent.")
        return

    print("Sending email digest...")
    send_email(matches)
    print("\nDone.")


if __name__ == "__main__":
    run()
