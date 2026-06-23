# resume-tailor

A personal Claude Cowork skill for Vinay Devabhaktuni that auto-tailors resumes to job descriptions.

## What it does

1. Accepts a job posting URL or pasted JD text
2. Scrapes GitHub repos, portfolio, and LinkedIn for relevant evidence
3. Shows a gap analysis and waits for your confirmation
4. Writes a tailored XYZ-format resume (bold metrics, JD-matched keywords)
5. Generates a PDF named `Vinay_Devabhaktuni_Resume_<Company>.pdf`
6. Reports a dual ATS score: real-world ATS (Formatting 30% / Keywords 50% / Experience 20%) + HackerRank hiring-agent rubric

## Repo structure

```
resume-tailor/
├── SKILL.md                          # Skill definition & 9-step workflow
├── assets/
│   ├── resume_software_developer.md  # Base resume for SW Dev / Full-stack roles
│   └── resume_data_engineer.md       # Base resume for Data Eng / ML Infra roles
├── scripts/
│   └── make_pdf.py                   # ReportLab PDF template
└── references/
    └── ats_rubric.md                 # Amplified ATS scoring rubric
```

## Installing the skill in Claude Cowork

### Option A — Install from .skill file (easiest)

1. Zip this folder with a `.skill` extension:
   ```bash
   # Windows (PowerShell)
   Compress-Archive -Path resume-tailor\* -DestinationPath resume-tailor.skill

   # Mac / Linux
   cd resume-tailor && zip -r ../resume-tailor.skill .
   ```
2. In Claude Cowork, drag-and-drop the `.skill` file into the chat — a **Save skill** button appears.
3. Click **Save skill**. Done.

### Option B — Point Cowork at this folder directly (for active development)

In Claude Cowork settings → Skills → Add local skill → select this folder.

## Using the skill

Just paste a job posting link or description into Claude Cowork. The skill triggers automatically — no slash command needed.

Example triggers:
- Paste any job posting URL
- "Tailor my resume for [role] at [company]"
- "Help me apply to this job: [JD text]"

## Updating the skill

Edit files in this repo, then re-zip and re-install via the `.skill` button, or update the local folder reference.

Key files to edit:
- `SKILL.md` — workflow logic, hard rules, known facts
- `assets/resume_*.md` — base resume content (GPA, dates, bullets, projects)
- `references/ats_rubric.md` — scoring criteria
- `scripts/make_pdf.py` — PDF layout and styles

## Pushing to GitHub

```bash
cd C:\Users\vinay\Downloads\resume-tailor

git init
git add .
git commit -m "Initial commit — resume-tailor skill"

# Create a repo on github.com first, then:
git remote add origin https://github.com/VinayD2028/resume-tailor.git
git branch -M main
git push -u origin main
```

## Requirements (auto-installed by the skill at runtime)

- `reportlab` — PDF generation (`pip install reportlab`)
- Apify MCP connector — web scraping (configured in Claude Cowork)
