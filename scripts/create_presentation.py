from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "SearchPilot_AI_Project_Presentation.pptx"
SCREENSHOTS = ROOT / "docs" / "screenshots"

NAVY = RGBColor(23, 25, 54)
PURPLE = RGBColor(91, 95, 239)
BLUE = RGBColor(52, 139, 196)
WHITE = RGBColor(255, 255, 255)
TEXT = RGBColor(32, 35, 58)
MUTED = RGBColor(103, 111, 139)


def add_text(slide, text, left, top, width, height, size=20, color=TEXT, bold=False):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    frame = box.text_frame
    frame.word_wrap = True
    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.font.size = Pt(size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = color
    return box


def add_title(slide, title, subtitle=None):
    add_text(slide, title, 0.7, 0.45, 11.8, 0.7, 28, NAVY, True)
    if subtitle:
        add_text(slide, subtitle, 0.72, 1.12, 11.5, 0.45, 12, MUTED)


def add_footer(slide, number):
    add_text(slide, "SearchPilot AI | Autonomous SEO & AEO Agency", 0.7, 7.15, 8.5, 0.25, 9, MUTED)
    add_text(slide, str(number), 12.0, 7.15, 0.3, 0.25, 9, MUTED, True)


def add_bullets(slide, items, left=0.85, top=1.65, width=11.5, height=5.1, size=19):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    frame = box.text_frame
    frame.word_wrap = True
    for index, item in enumerate(items):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = item
        paragraph.level = 0
        paragraph.font.size = Pt(size)
        paragraph.font.color.rgb = TEXT
        paragraph.space_after = Pt(12)
    return box


def add_image(slide, path, left, top, width, height):
    if path.exists():
        slide.shapes.add_picture(str(path), Inches(left), Inches(top), Inches(width), Inches(height))


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = NAVY
add_text(slide, "SearchPilot AI", 0.85, 1.55, 11.6, 0.9, 36, WHITE, True)
add_text(slide, "Design, Deploy & Manage an Autonomous AI Agency", 0.88, 2.55, 11.3, 0.8, 26, WHITE)
add_text(slide, "Boss Command Center | 7+1 AI Employees | Live Operations", 0.9, 3.45, 11, 0.5, 16, RGBColor(199, 210, 254))
add_text(slide, "Course Assignment Presentation", 0.9, 5.85, 8, 0.4, 14, RGBColor(199, 210, 254))

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Agency proposal", "A specialized SEO and AEO operating agency")
add_bullets(slide, [
    "Client: small businesses, startups, and marketing departments.",
    "Problem: fragmented SEO/AEO work without coordinated specialist capacity.",
    "Services: keyword research, content, technical audits, AEO, competitor analysis, performance, and QA.",
    "Operating model: one Project Manager, six specialists, and one independent Quality Auditor.",
    "Approval status: proposal is ready for lecturer review; final submission must use the approved version.",
])
add_footer(slide, 2)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "The 7+1 team", "Clear responsibilities, measurable KPIs, and explicit hand-offs")
add_bullets(slide, [
    "Project Manager: coordination, task ledger, daily reporting, and Boss chat.",
    "Keyword Researcher: intent and opportunity mapping.",
    "SEO Content Writer: briefs, drafts, and campaign assets.",
    "Technical SEO Auditor: crawlability, structure, metadata, and remediation.",
    "AEO Specialist: answer visibility and structured-data opportunities.",
    "Competitor Analyst: competitor matrix and content-gap analysis.",
    "Performance Analyst: KPI reporting and bottleneck detection.",
    "Quality Auditor: independent approval and revision feedback.",
], size=17)
add_footer(slide, 3)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "System architecture", "Live data flows through the dashboard, database, and ledger")
add_bullets(slide, [
    "Streamlit Boss Command Center.",
    "SQLite persistent task, project, chat, and activity data.",
    "Autonomous worker executes queued tasks and records outputs.",
    "Google Sheets is the required shared assignment ledger.",
    "Gmail sends scheduled daily status bulletins.",
    "OpenRouter provides employee-specific AI execution.",
], size=18)
add_footer(slide, 4)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Task workflow", "Every task is observable from assignment to completion")
add_bullets(slide, [
    "Boss assigns task with title, description, employee, priority, and deadline.",
    "Project Manager records the task in SQLite and Google Sheets.",
    "Worker changes status to In Progress and executes the employee instructions.",
    "Output or failure is saved and synchronized to the ledger.",
    "Quality Auditor verifies specialist work and requests revisions when necessary.",
    "Boss receives live board updates, reports, and ledger-backed chat answers.",
], size=18)
add_footer(slide, 5)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Boss Command Center", "Login, live operations, reports, and chat")
add_image(slide, SCREENSHOTS / "dashboard-overview.png", 0.45, 1.55, 6.1, 4.7)
add_image(slide, SCREENSHOTS / "task-board.png", 6.75, 1.55, 6.1, 4.7)
add_footer(slide, 6)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Reports and chat", "Answers are generated from the live task ledger")
add_image(slide, SCREENSHOTS / "reports.png", 0.45, 1.55, 6.1, 4.7)
add_image(slide, SCREENSHOTS / "chat.png", 6.75, 1.55, 6.1, 4.7)
add_footer(slide, 7)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Integrations", "Sheets and email are connected to live task data")
add_bullets(slide, [
    "Google Sheets ledger: Task ID, timestamp, assignee, employee, description, priority, status, output link, completion time, deadline.",
    "One row per task: existing rows are updated instead of duplicated.",
    "Daily email: completed, in-progress, blocked, queued, and employee KPIs.",
    "GitHub Actions runs the report daily and supports manual execution.",
    "Credentials are stored as deployment secrets and never committed.",
], top=1.55, height=2.7, size=16)
add_image(slide, SCREENSHOTS / "google-sheet-ledger.png", 0.5, 4.15, 6.1, 2.7)
add_image(slide, SCREENSHOTS / "email-evidence.png", 6.75, 4.15, 6.1, 2.7)
add_footer(slide, 8)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Hosting and setup", "Public deployment is prepared for Render or Streamlit Community Cloud")
add_bullets(slide, [
    "Install dependencies from requirements.txt.",
    "Configure Boss login, Google Sheets, service account, Gmail, and OpenRouter secrets.",
    "Run database initialization automatically at app startup.",
    "Deploy with render.yaml or Streamlit Community Cloud.",
    "Use a persistent disk or external database for durable production data.",
    "Share the public URL and test credentials only with the lecturer.",
], size=18)
add_footer(slide, 9)

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Challenges, outcomes, and improvements", "What worked and what comes next")
add_bullets(slide, [
    "Challenge: keeping dashboard, database, Sheets, email, and chat synchronized.",
    "Solution: one normalized task model and shared ledger synchronization.",
    "Outcome: live task assignment, status tracking, reports, employee views, and chat.",
    "Remaining evidence: collect three daily email screenshots on separate days.",
    "Future: real OIDC login, external database, production queues, and richer employee outputs.",
    "Future: PDF export, notification alerts, and role-based access.",
], size=18)
add_footer(slide, 10)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUTPUT)
print(OUTPUT)
