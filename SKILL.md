---
name: resume-tailor
description: >-
  Vinay's personal resume tailoring assistant. Given a job posting URL and/or
  job description text, this skill automatically scans Vinay's GitHub
  repositories, portfolio, and LinkedIn profile, runs a gap analysis against
  the JD requirements, then produces a tailored XYZ-format resume (PDF +
  Markdown) with an ATS score breakdown. Trigger this skill whenever the user
  pastes a job posting URL, provides job description text, says "apply to this
  job", "tailor my resume for X", "create a resume for a role or company",
  "help me apply", or pastes any block of text that looks like a job
  description. Do not wait for an explicit "use the skill" — if there is a JD
  or job link anywhere in the message, use this skill immediately.
---

# Resume Tailor — Vinay Devabhaktuni

Personal skill for producing tailored, ATS-optimized resumes from a job description.

## Profile Constants

| Source    | URL |
|-----------|-----|
| GitHub    | https://github.com/VinayD2028?tab=repositories |
| LinkedIn  | https://www.linkedin.com/in/vinay-devabhaktuni-b974162b0/ |
| Portfolio | https://vinay-devabhaktuni-portfolio-react.vercel.app/#projects |

Base resumes live in this skill's `assets/` folder:
- `assets/resume_software_developer.md` — for SW Dev / Full-stack / Backend roles
- `assets/resume_data_engineer.md` — for Data Engineering / Analytics / ML Infra roles

---

## Step 1 — Gather Inputs

You need at minimum **one** of:
- A job posting URL → fetch with `mcp__Apify__apify--rag-web-browser`
- Pasted job description text

From the JD, extract and note:
- Job title and company name
- Required skills / technologies (must-haves)
- Preferred / nice-to-have skills
- Key responsibilities (verb phrases that reveal what the role actually does)
- Repeated or emphasized keywords (strong ATS signals)

---

## Step 2 — Classify Role Type

Determine which base resume fits better:

| Signal | Points to |
|--------|-----------|
| Web apps, REST APIs, OOP, Java/JS/PHP, Spring Boot, frontend, testing, SDLC, software architecture | **SW Dev** |
| ETL/ELT, pipelines, Spark/PySpark, Airflow, data warehousing, streaming, data quality, dbt | **Data Eng** |

If genuinely 50/50 after reading the JD, ask the user — one question only.

---

## Step 3 — Ask Clarifying Questions (only if needed)

Pause only if:
- Role type is still ambiguous
- JD requires a domain you haven't seen evidence of
- You need a fact only the user knows

Use `AskUserQuestion` tool. Max 2 questions. Then proceed.

---

## Step 4 — Scan Profile Sources (run in parallel)

Use `mcp__Apify__apify--rag-web-browser` for all sources.

### GitHub
Fetch: `https://github.com/VinayD2028?tab=repositories`

Then fetch READMEs for 4–5 JD-relevant repos:

**SW Dev priority:** manhua-matchmaker, aws-serverless-data-pipeline, job-search-automation, HUD-FMR-Dashboard, ITCS-6010---Test

**Data Eng priority:** aws-serverless-data-pipeline, social-media-analytics-pyspark-spark, SparkStream-Music-Analytics, iot-spark-sensor-analytics, customer-churn-mlops-spark, Fake-News-Detection

### Portfolio
Fetch `https://vinay-devabhaktuni-portfolio-react.vercel.app/#projects` — React SPA, content may be minimal, use what loads.

### LinkedIn
Often blocked (HTTP 999). One attempt only; fall back to base resume data if it fails.

---

## Step 5 — Gap Analysis (PAUSE — wait for user confirmation)

Show the gap analysis table, then **stop and wait** before writing anything.

```
## Gap Analysis — [Job Title] at [Company]

| JD Requirement | Evidence from Your Background | Status |
|----------------|-------------------------------|--------|
| [requirement]  | [specific evidence]           | ✅ Strong match |
| [requirement]  | [partial evidence]            | ⚠️ Partial — [note] |
| [requirement]  | No evidence found             | ❌ Gap |

### ATS Keywords to Incorporate
[comma-separated list of JD keywords not yet in the resume]

### Questions / Ambiguities
[anything you're unsure about, or "None"]
```

End with: **"Does this look right? Any corrections before I write the resume?"**

---

## Step 6 — Write Tailored Resume

Read the appropriate base resume from `assets/`. Rewrite it for this specific JD.

### XYZ Bullet Format
Every bullet: **"Accomplished [X — result], as measured by [Y — metric], by doing [Z — method]."**
The order can vary for flow, but all three elements must be present. Never invent metrics.

Good: `"Reduced **API response latency 30%** and **query execution time 25%** by engineering Java Spring Boot REST APIs backed by optimized MySQL/PostgreSQL schemas."`

### Bold Formatting
Bold all of:
- Percentages and outcome numbers: `**30%**`, `**15 hrs/week**`, `**600× speedup**`
- Credentials when mentioned: `**Co-authored IEEE article**`, `**AWS Academy**`
- JD-specific keywords appearing naturally: `**functional specifications**`, `**user acceptance testing**`

### Reordering
- Move bullets matching JD responsibilities to the top of each role
- Swap in GitHub projects more relevant than current resume projects
- Skills: list JD-matching tech first within each category

### Required Sections (in order)
1. Header (name, phone, email, LinkedIn, GitHub)
2. Professional Summary (rewritten for this role and company)
3. Technical Skills (reordered, JD-relevant first)
4. Professional Experience (XYZ bullets, bold metrics)
5. Projects (2–3 most relevant, with URLs)
6. Education
7. Certifications

### Known Facts — Never Change These
- MS CS, UNC Charlotte — **GPA 3.90/4.0, completed May 2026**
- Graduate Research & Teaching Assistant — **Aug 2024 – May 2026** (also included TA duties: taught class, designed labs/assignments, graded)
- Cognizant Programmer Analyst — Jun 2023 – Jun 2024 (Toyota project: wireframes, mockups, technical specs)
- Cognizant PAT — Aug 2022 – Jun 2023
- BTech CSE, CMR Technical Campus — GPA 7.24/10, 2018–2022
- PHP used in high school and B.Tech web projects
- Flowcharts created in coursework (Software System Design, Cloud Computing, Big Data, etc.)

---

## Step 7 — Generate PDF

Read `scripts/make_pdf.py` for the reportlab pattern, then write an adapted version for the current resume and run it in bash.

Install if needed: `pip install reportlab --break-system-packages -q`

Filename convention: `Vinay_Devabhaktuni_Resume_<CompanyName>.pdf`
Use a clean capitalised company name, spaces replaced with underscores (e.g. `Texas_AM`, `Google`, `JPMorgan_Chase`).
Save both `Vinay_Devabhaktuni_Resume_<CompanyName>.pdf` and `Vinay_Devabhaktuni_Resume_<CompanyName>.md` to the outputs folder.

---

## Step 8 — ATS Evaluation

Apply the rubric from `references/ats_rubric.md`. Present:

```
| Category         | Score | Max |
|------------------|-------|-----|
| Open Source      |   X   |  35 |
| Self Projects    |   X   |  30 |
| Production Exp.  |   X   |  25 |
| Technical Skills |   X   |  10 |
| Bonus            |  +X   | +20 |
| Deductions       |  -X   |  —  |
| TOTAL            |   X   | 100 |

Score: X.X / 10
```

3 key strengths, then honest gaps (don't soften).

---

## Step 9 — Deliver

Use `mcp__cowork__present_files` to present **both** files to the user:
- `Vinay_Devabhaktuni_Resume_<CompanyName>.pdf`
- `Vinay_Devabhaktuni_Resume_<CompanyName>.md`

Always call `mcp__cowork__present_files` — do not skip this step. The user needs to be able to open and download the files directly from the chat.

Close with one sentence: score, biggest strength, top gap.

---

## Hard Rules
- Never invent metrics, skills, or experience not in the source material
- Gap analysis is a hard pause — do not skip to writing
- If unsure about a detail, flag it and ask
- 1 page preferred; 2 pages only if role and experience clearly warrant it
