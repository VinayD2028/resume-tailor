"""
make_pdf.py — ReportLab resume PDF generator for Vinay Devabhaktuni
Usage: adapt this template for each resume by filling in the content dicts below.

Run: python3 make_pdf.py
Output: saves PDF to the path set in OUT variable
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib import colors

# ── CONFIG — set these per resume ────────────────────────────────────────────
OUT = "vinay_devabhaktuni_resume.pdf"   # output path

HEADER_NAME = "VINAY DEVABHAKTUNI"
HEADER_CONTACT = (
    "Charlotte, NC &nbsp;|&nbsp; +1 (509) 338-8387 &nbsp;|&nbsp; "
    "vinaydevabhaktuni2028@gmail.com &nbsp;|&nbsp; "
    "<a href='https://linkedin.com/in/vinay-devabhaktuni-b974162b0'>LinkedIn</a> "
    "&nbsp;|&nbsp; <a href='https://github.com/VinayD2028'>GitHub</a>"
)

SUMMARY = (
    # Fill in the tailored summary here. HTML tags supported: <b>, <i>, <a href=''>
    "Full-stack software engineer with <b>2+ years of industry experience</b> ..."
)

# List of (label_html, value_string) tuples — label should be <b>...</b>
SKILLS = [
    ("<b>Programming Languages:</b>", "Java, JavaScript, PHP, Python, SQL, PySpark"),
    ("<b>Web Development:</b>", "Spring Boot, RESTful APIs, Flask, Node.js, Angular, React.js"),
    # ... add remaining skill lines
]

# List of experience dicts
EXPERIENCE = [
    {
        "company": "University of North Carolina at Charlotte",
        "title": "Graduate Research &amp; Teaching Assistant",
        "location": "Charlotte, NC",
        "dates": "Aug 2024 – May 2026",
        "bullets": [
            # HTML supported in bullets — use <b>metric</b> for bold
            "Eliminated <b>~15 hrs/week of manual research operations</b> by ...",
        ],
    },
    # ... add more roles
]

# List of project dicts
PROJECTS = [
    {
        "name": "Manhua Matchmaker",
        "url": "manhua-matchmaker.streamlit.app",
        "dates": "Jan 2026 – Mar 2026",
        "bullets": [
            "Achieved <b>600× speedup</b> in entity resolution ...",
        ],
        "tech": "Python, FAISS, Flask, SQL, GitHub Actions",
    },
    # ... add more projects
]

# List of (institution, degree_gpa_dates) tuples
EDUCATION = [
    (
        "<b>University of North Carolina at Charlotte</b>",
        "Master of Science, Computer Science &nbsp;|&nbsp; <b>GPA: 3.90/4.0</b> &nbsp;|&nbsp; Aug 2024 – May 2026 &nbsp;|&nbsp; Charlotte, NC",
    ),
    (
        "<b>CMR Technical Campus</b>",
        "Bachelor of Technology, Computer Science Engineering &nbsp;|&nbsp; GPA: 7.24/10.0 &nbsp;|&nbsp; Aug 2018 – Jul 2022 &nbsp;|&nbsp; Hyderabad, India",
    ),
]

# List of certification strings (HTML supported)
CERTIFICATIONS = [
    "<b>AWS Academy Graduate – Data Engineering</b> | Amazon Web Services | Dec 2025",
    "PHP and MySQL | Spoken Tutorial / IIT Bombay",
    "Introduction to Programming Using JavaScript | Udemy",
    "Generative AI: Enhance Your Data Analytics Career | IBM",
    "Python Data Analytics | Meta",
]

# ── STYLES ───────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(OUT, pagesize=letter,
    leftMargin=0.55*inch, rightMargin=0.55*inch,
    topMargin=0.45*inch, bottomMargin=0.45*inch)

NAME_S  = ParagraphStyle("name",   fontSize=16, leading=19, alignment=TA_CENTER, spaceAfter=1, fontName="Helvetica-Bold")
CONT_S  = ParagraphStyle("cont",   fontSize=8.5, leading=11, alignment=TA_CENTER, spaceAfter=4)
SEC_S   = ParagraphStyle("sec",    fontSize=10, leading=12, fontName="Helvetica-Bold", spaceBefore=6, spaceAfter=2)
JOBT_S  = ParagraphStyle("jobt",   fontSize=9.2, leading=11, fontName="Helvetica-Bold", spaceBefore=4, spaceAfter=0)
JOBS_S  = ParagraphStyle("jobsub", fontSize=8.5, leading=10.5, fontName="Helvetica-Oblique", spaceAfter=2)
BULL_S  = ParagraphStyle("bull",   fontSize=8.5, leading=12, leftIndent=10, firstLineIndent=-8, spaceAfter=1.5)
SKILL_S = ParagraphStyle("skill",  fontSize=8.5, leading=11, spaceAfter=2)
NORM_S  = ParagraphStyle("normal", fontSize=8.5, leading=11.5, spaceAfter=1)
PROJ_S  = ParagraphStyle("proj",   fontSize=9,   leading=11, fontName="Helvetica-Bold", spaceBefore=3, spaceAfter=0)
PSUB_S  = ParagraphStyle("projsub",fontSize=8.3, leading=10.5, fontName="Helvetica-Oblique", spaceAfter=1)

def hr():
    return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#555555"), spaceAfter=3, spaceBefore=1)

def section(title):
    return [Paragraph(title.upper(), SEC_S), hr()]

def bullet(text):
    return Paragraph(f"• {text}", BULL_S)

# ── BUILD ─────────────────────────────────────────────────────────────────────
story = []

story.append(Paragraph(HEADER_NAME, NAME_S))
story.append(Paragraph(HEADER_CONTACT, CONT_S))

story += section("Professional Summary")
story.append(Paragraph(SUMMARY, NORM_S))

story += section("Technical Skills")
for label, val in SKILLS:
    story.append(Paragraph(f"{label} {val}", SKILL_S))

story += section("Professional Experience")
for i, role in enumerate(EXPERIENCE):
    if i > 0:
        story.append(Spacer(1, 4))
    story.append(Paragraph(role["company"], JOBT_S))
    story.append(Paragraph(
        f"{role['title']}  |  {role['location']}  |  {role['dates']}", JOBS_S))
    for b in role["bullets"]:
        story.append(bullet(b))

story += section("Projects")
for proj in PROJECTS:
    story.append(Paragraph(proj["name"], PROJ_S))
    story.append(Paragraph(f"{proj['url']}  |  {proj['dates']}", PSUB_S))
    for b in proj["bullets"]:
        story.append(bullet(b))
    story.append(Paragraph(f"<i>Technologies: {proj['tech']}</i>", PSUB_S))

story += section("Education")
for inst, detail in EDUCATION:
    story.append(Paragraph(f"{inst} — {detail}", NORM_S))

story += section("Certifications")
for cert in CERTIFICATIONS:
    story.append(Paragraph(f"• {cert}", SKILL_S))

doc.build(story)
print(f"PDF saved: {OUT}")
