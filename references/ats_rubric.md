# ATS Scoring Rubric — Amplified
Combines real-world ATS system behavior with the HackerRank Hiring Agent rubric.

---

## PART 1 — Real-World ATS Scoring (How Recruiters' Systems Actually Score)

Modern ATS systems score resumes across three weighted dimensions before a human ever sees the file.

---

### Dimension 1 — Formatting & Parsing (30% of ATS score)

If the software cannot read the file, it awards zero points for your experience regardless of how strong your background is.

| Rule | Requirement | Risk if Violated |
|------|-------------|-----------------|
| **Layout** | Single-column design, strict top-to-bottom / left-to-right reading order | Multi-column layouts cause the ATS to scramble content across sections |
| **File type** | Submit as `.docx` or a highlightable/text-based PDF | Image-based PDFs or scanned docs score 0 on parsing |
| **Section titles** | Use standard headings: `Work Experience`, `Education`, `Skills`, `Certifications`, `Projects` | Non-standard headings (e.g., "My Journey", "What I Know") are often ignored |
| **Clean elements** | No text boxes, tables, columns, charts, icons, or page numbers | These confuse parsers and cause content to be misread or dropped |
| **Fonts** | Standard legible fonts (Arial, Calibri, Helvetica, Times New Roman) | Decorative fonts may render as symbols |

**Formatting checklist before submitting:**
- [ ] Single-column layout
- [ ] Text-based (not image-based) PDF or .docx
- [ ] Standard section headings
- [ ] No tables, text boxes, or decorative icons
- [ ] Standard font throughout

---

### Dimension 2 — Keyword Match (50% of ATS score — the most important dimension)

ATS software compares the exact words and phrases in the job posting against the resume. This is the single highest-leverage area.

#### Keyword Weight Tiers

| Tier | What Counts | Impact |
|------|-------------|--------|
| **High-weight (must-haves)** | Required hard skills, specific software/tools, programming languages, required certifications explicitly named in JD | Missing even one can drop score 10–15 points |
| **Medium-weight (preferred)** | Preferred qualifications, industry-standard terms, soft skills named in JD | Each missing preferred keyword costs 3–7 points |
| **Title Match Bonus** | If the exact job title from the posting appears in Summary or an Experience section | Triggers bonus matching algorithms — high value |
| **Verb/Responsibility Match** | Action verbs from JD responsibilities (e.g., "design", "develop", "maintain", "troubleshoot") | Used to assess role alignment beyond raw skill match |

#### Keyword Placement Rules
- **Weave keywords naturally** into bullet points, profile/summary, and skills sections — do not create a "keyword dump" block
- **Repeat prominent keywords 2–3 times** across different sections (summary, experience bullet, skills list)
- **Exact match > partial match**: if the JD says "RESTful APIs", write "RESTful APIs" not just "APIs"
- **Avoid abbreviation-only usage**: write "Structured Query Language (SQL)" at least once if SQL is a key requirement

#### How to extract keywords from a JD
1. Copy the JD text
2. Identify: required skills, preferred skills, exact job title, responsibility verbs, industry terms
3. Flag any that appear 2+ times in the JD — these carry extra weight
4. Check which are already in the resume (natural occurrences) vs. missing
5. Add missing high/medium-weight keywords to the tailored resume naturally

---

### Dimension 3 — Experience & Details (20% of ATS score)

The system checks objective data points to confirm minimum baseline requirements are met.

| Check | Requirement | Notes |
|-------|-------------|-------|
| **Work history format** | Chronological: Company Name → Title → Dates (Month Year – Month Year) | Gaps or missing dates reduce confidence score |
| **Recency** | Most recent role first | Reverse-chronological is the expected order |
| **Quantifiable results** | Bullet points with measurable metrics are prioritized | "Reduced latency by 30%" ranks higher than "improved performance" |
| **Years of experience** | Must meet or exceed stated minimum | Knockout disqualifier if below minimum |
| **Degree / certification** | Required education must be present and clearly formatted | Missing or ambiguously formatted degrees may trigger auto-rejection |
| **Job title alignment** | Prior titles that map to the role signal direct experience | "Programmer Analyst" → "Software Developer" = strong match |

#### Quantification guide (XYZ format)
Every bullet should answer: **"Accomplished X (result), measured by Y (metric), by doing Z (method)."**

Strong: `"Reduced API response latency 30% and query execution time 25% by optimizing MySQL schemas with stored procedures and partition-aware indexing."`
Weak: `"Worked on improving database performance."`

---

## PART 2 — HackerRank Hiring Agent Rubric (Holistic Technical Evaluation)

Source: interviewstreet/hiring-agent
Max base score: 100 | Max bonus: 20 | Max total: 120

---

### 1. Open Source (0–35 points)

| Range | Criteria |
|-------|----------|
| 25–35 | Contributions to popular repos (1,000+ stars), GSoC participation, substantial community involvement |
| 15–24 | Contributions to smaller repos, meaningful PRs to other people's projects |
| 5–10  | Only personal repos, minimal open source activity |
| 0–4   | No GitHub, only tutorial repos, no community involvement |

**CRITICAL:** When all GitHub projects are personal/self-authored, score MUST be ≤10. Personal repos are not open source contributions.

---

### 2. Self Projects (0–30 points)

| Range | Criteria |
|-------|----------|
| 20–30 | Complex projects with real-world impact, advanced architecture, multiple technologies, live demo with active URL |
| 10–19 | Moderate complexity, good documentation, multiple features |
| 1–9   | Tutorial projects (todo lists, calculators, basic CRUD, basic sentiment analysis) |
| 0     | No projects or trivially basic ones |

**Live demo bonus:** +10–20% for working live demos  
**No link penalty:** -30–50% for projects without any URL/GitHub link

---

### 3. Production Experience (0–25 points)

Analyze work history for real-world, internship, or production experience.  
Extra points for: startup founder/co-founder, early-stage engineer (first 10–20 employees).

---

### 4. Technical Skills (0–10 points)

Assess breadth and depth: languages, frameworks, cloud, evidence of problem-solving across projects and work history.

---

### Bonus Points (max 20 total)

| Bonus | Points |
|-------|--------|
| Google Summer of Code (GSoC) | +5 |
| Girl Script Summer of Code | +3 |
| Startup founder/co-founder | +3–5 |
| Early-stage startup engineer (<20 employees) | +2–3 |
| Portfolio website (URL in resume) | +2 |
| LinkedIn profile in resume | +1 |
| High-quality technical blogs | +1–3 |

### Deductions

| Deduction | Points |
|-----------|--------|
| All repos are self_project type (no external OSS) | -3 to -5 |
| Projects without any URL or live demo | -3 to -5 each |
| Projects with broken links | -2 to -3 each |
| Only classroom/tutorial projects | -2 |

---

### Fairness Rules — NEVER factor in:
Name, gender, university name, GPA, city, or any personal characteristic unrelated to technical work.

---

## PART 3 — Combined ATS Assessment Workflow

When evaluating a tailored resume, score across **both** systems and report both:

### Report Format

```
## ATS Assessment

### Real-World ATS Score (how recruiter systems rank you)
| Dimension              | Score | Weight | Weighted Score |
|------------------------|-------|--------|----------------|
| Formatting & Parsing   |  X/10 |  30%   |      X         |
| Keyword Match          |  X/10 |  50%   |      X         |
| Experience & Details   |  X/10 |  20%   |      X         |
| **ATS TOTAL**          |       |        |   **X/10**     |

Missing high-weight keywords: [list any]
Title match: ✅ / ❌

### HackerRank Hiring Agent Score (holistic technical depth)
| Category         | Score | Max |
|------------------|-------|-----|
| Open Source      |   X   |  35 |
| Self Projects    |   X   |  30 |
| Production Exp.  |   X   |  25 |
| Technical Skills |   X   |  10 |
| Bonus            |  +X   | +20 |
| Deductions       |  -X   |  —  |
| **TOTAL**        | **X** | 100 |

**Hiring Agent Score: X.X / 10**

### Summary
- Biggest strength: [one line]
- Biggest gap for ATS: [one line]
- Biggest gap for Hiring Agent: [one line]
- What would most improve the ATS score: [one actionable recommendation]
- What would most improve the Hiring Agent score: [one actionable recommendation]
```

---

## PART 4 — Vinay's Known Profile Benchmarks

Use these as starting-point estimates; adjust based on actual resume content for the specific role.

| Dimension | Typical Score | Notes |
|-----------|--------------|-------|
| Formatting & Parsing | 9/10 | Clean single-column PDF; standard headings; no tables |
| Keyword Match | 7–9/10 | Depends heavily on how well JD keywords are woven in |
| Experience & Details | 8/10 | Chronological, quantified metrics throughout |
| **Real-World ATS** | **~7.5–8.5/10** | Strong if keywords are properly tailored |
| Open Source | 8/35 | All self-authored repos; hard-capped at ≤10 |
| Self Projects | 24–27/30 | Multiple complex deployed projects with live demos |
| Production | 19–21/25 | ~3.5 years total (Cognizant + Graduate RA) |
| Technical Skills | 9/10 | Exceptional breadth |
| **Hiring Agent** | **~60–65/100** | Structural GitHub gap is the ceiling |

**Path to 9.0+ Hiring Agent score:** Requires open source contributions (PRs to external repos). This is a structural gap unrelated to resume quality.  
**Path to 9.0+ real-world ATS score:** Achievable through precise keyword matching — include exact JD phrases, repeat high-weight keywords 2–3× across sections, and match the job title in the summary.
