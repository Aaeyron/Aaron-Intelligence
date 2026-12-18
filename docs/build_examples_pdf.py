#!/usr/bin/env python3
"""Build docs/Aaron-Intelligence-Prompt-Examples.pdf, the prompt examples guide.

  pip install reportlab
  python docs/build_examples_pdf.py

Edit the SECTIONS list below to add or change examples, then run it again.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (Flowable, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

OUT = Path(__file__).resolve().parent / "Aaron-Intelligence-Prompt-Examples.pdf"
REPO = "https://github.com/Aaeyron/Aaron-Intelligence"

PRIMARY = colors.HexColor("#1F4E99")
INK = colors.HexColor("#1B1F24")
MUTED = colors.HexColor("#5A6270")
LINE = colors.HexColor("#D5DAE1")
CODE_BG = colors.HexColor("#F1F4F8")
HEAD_BG = colors.HexColor("#E6EDF7")

# (anchor, title, intro, [(skill or None, what it does, [(type this, what you get)])])
SECTIONS = [
    ("build", "1. Start, build and continue",
     "Use these for anything you want built, changed or finished. If you are not sure which "
     "skill to use, start with /aaeyron-start: it picks the rest for you.",
     [
         ("aaeyron-start", "The starting point. Sorts your request and runs the right skills in order.", [
             ("/aaeyron-start build me the navbar part",
              "A small feature plan: the links, the look from your design tokens, phone and desktop "
              "layouts. You approve, then it builds and tests it."),
             ("/aaeyron-start build me a canteen pre-order app for our school",
              "A Classification, about 7 short questions, and a full plan to approve before any code."),
             ("/aaeyron-start add a login page with Google sign-in",
              "Feature path: scope check, a short plan, safe login code, tests, then a review."),
             ("/aaeyron-start fix the typo on the checkout button",
              "Tiny path: no questions. It fixes it and checks it works."),
         ]),
         ("resume-build", "Picks up a project that is already partly built.", [
             ("/resume-build continue building this app, check what works first",
              "Runs the build, tests and app; writes PROGRESS.md; shows one next step to approve."),
             ("/resume-build I stopped halfway last week. Where did we leave off?",
              "A status of what is done, broken, half done and not started."),
             ("/resume-build take over this repo and finish the payments page",
              "Fixes broken things first, then finishes the payments page in small steps."),
         ]),
         ("stack-decider", "Picks the simplest, safest tools and writes down why.", [
             ("/stack-decider what stack should I use for a booking web app with 200 users?",
              "One recommended stack (framework, database, login, hosting) with the reason."),
             ("/stack-decider should I use Firebase or Supabase for this?",
              "A clear pick for your case, saved in DECISIONS.md."),
         ]),
         ("ai-ladder", "Decides how much AI a feature really needs (L0 to L6).", [
             ("/ai-ladder I want AI menu suggestions. How much AI do I really need?",
              "The lowest level that works, starting with plain code, and the test that proves it."),
             ("/ai-ladder should we fine-tune a model for our FAQ chatbot?",
              "Usually no: it shows the simpler step to try first and when training would be worth it."),
         ]),
         ("scope-guard", "Stops the project from getting more complicated than it needs to be.", [
             ("/scope-guard check this plan: Next.js, a separate Express API, Redis and Kubernetes for 50 users",
              "APPROVE, APPROVE WITH CUTS or BLOCK, with a simpler replacement for each cut."),
             ("/scope-guard is this microservices setup too much for our MVP?",
              "What to cut now and what to move to a Later list."),
         ]),
         ("output-auditor", "Checks that what was built matches what you asked for.", [
             ("/output-auditor did we build everything I asked for in SPEC.md?",
              "A list of what matches, what is missing and what was added without being asked."),
             ("/output-auditor explain what changed in this feature in plain words",
              "A short, plain summary you can trust or question."),
         ]),
         ("ship-check", "The final checklist before launch. Says GO or NO-GO.", [
             ("/ship-check are we ready to launch on Friday?",
              "GO or NO-GO, the problems that block it, and the ones that can wait."),
             ("/ship-check go or no-go for the demo tomorrow",
              "A quick check of tests, secrets, user data, design and a way to undo the release."),
         ]),
     ]),
    ("plan", "2. Plan and quality checks",
     "Use these before you build, and before real users arrive: is it worth it, can we build "
     "it, can we afford it, will it keep working, and is personal data handled lawfully.",
     [
         ("viability-check", "Is the idea worth building? Demand, competitors, the reason to switch.", [
             ("/viability-check is a QR attendance app for our school a good capstone idea?",
              "The problem in one sentence, real competitors with links, the one reason to "
              "switch, and a cheap test to run before coding."),
             ("/viability-check who are the competitors of our clinic appointment system?",
              "3 to 6 real related systems with sources, ready for the RRL and significance."),
             ("/viability-check will students actually use our canteen pre-order app?",
              "A plan to prove it: 5 short user talks or a sign-up count, with a pass mark."),
         ]),
         ("feasibility-check", "Can it be built with your time, people and budget?", [
             ("/feasibility-check can 3 students build a food delivery app in 8 weeks?",
              "Five risk ratings and a cut-down MVP that fits the deadline."),
             ("/feasibility-check cut this idea down to an MVP",
              "The must-have features for version 1 and what can wait."),
         ]),
         ("sustainability-check", "Monthly cost, upkeep and environmental impact.", [
             ("/sustainability-check how much will this app cost per month with 1,000 users?",
              "A monthly cost estimate per service, and cheaper options."),
             ("/sustainability-check who will maintain this after we graduate?",
              "An upkeep plan: what needs care, how often, and how to make it easier."),
             ("/sustainability-check is our code easy for the next team to maintain?",
              "Code health and handover check: linter, tests on main flows, README, decisions."),
         ]),
         ("reliability-check", "Keeps working: errors, backups, offline, growth, moving hosts.", [
             ("/reliability-check we launch next week. What if it crashes?",
              "READY or NOT READY: error handling, backups with a tested restore, alerts, "
              "tests before deploy, and a rollback plan."),
             ("/reliability-check our app is used where the signal is weak",
              "Time limits, offline data, saving actions to send later, no double submits."),
             ("/reliability-check will our app handle 10,000 users?",
              "A growth plan: the first limit you will hit, the sign to watch, what to do then."),
         ]),
         ("privacy-check", "Personal data and the Data Privacy Act of 2012 (RA 10173).", [
             ("/privacy-check our app collects student names, ID numbers and grades",
              "A data map, fields to cut, consent and privacy notice, access control, "
              "how long to keep it, and a breach plan."),
             ("/privacy-check make a consent form for our survey of senior high students",
              "An informed consent form, with parent or guardian consent for minors."),
             ("/privacy-check write the privacy notice for our app",
              "A plain-words privacy notice from the template, filled in for your app."),
         ]),
     ]),
    ("design", "3. Design and users", "Use these for screens, parts of screens, and the people who use them.",
     [
         ("ui-ux-design", "Clean, consistent screens using Material 3, Apple HIG and WCAG 2.2.", [
             ("/ui-ux-design build me the navbar part",
              "A navbar that uses your design tokens: active state, mobile menu, keyboard focus, "
              "and the right layout on phone, tablet and desktop."),
             ("/ui-ux-design create a design system for my app with a blue brand color",
              "Colors for light and dark mode, fonts, spacing and shapes, saved as tokens in code."),
             ("/ui-ux-design design the dashboard with empty, loading and error states",
              "A screen plan with every state and the exact wording for each."),
             ("/ui-ux-design make the login page look clean on phone and desktop",
              "A cleaner layout, one main button, clear errors, and good contrast."),
             ("/ui-ux-design review my app screens for consistency and accessibility",
              "A checklist review. Items marked [B] block the launch until fixed."),
             ("/ui-ux-design check it works on Safari, old Android phones and slow internet",
              "The compatibility part of the review, with what to fix."),
             ("/ui-ux-design make the app support Filipino and English",
              "All words moved to one strings file, local date and money formats, room for longer text."),
         ]),
         ("behavior-insights", "Who your users are and what to measure.", [
             ("/behavior-insights who are the users of this app and what should we measure?",
              "2 or 3 short personas and the few events that show if the app works."),
             ("/behavior-insights what analytics events should the checkout track?",
              "A short event list with names and when each one fires."),
         ]),
     ]),
    ("ai", "4. AI features", "Use these whenever your app uses an LLM, chatbot or model.",
     [
         ("llm-feature-safety", "Safety checks for any LLM feature.", [
             ("/llm-feature-safety check our chatbot for prompt injection and data leaks",
              "A safety list with what passes, what fails and how to fix it."),
             ("/llm-feature-safety is it safe to send student records to the AI?",
              "What data must never be sent, and a safer setup."),
             ("/llm-feature-safety is our AI grader fair to every student?",
              "Fairness tests across names, gender and language, and a rule that a teacher "
              "makes the final grade, with a way to appeal."),
         ]),
         ("llm-eval", "Tests that measure if the AI is good enough.", [
             ("/llm-eval make a test set for our AI menu suggestions",
              "Test cases, how each one is scored, and the pass mark."),
             ("/llm-eval is the new prompt better than the old one?",
              "Both prompts run on the same tests, with the scores side by side."),
         ]),
     ]),
    ("mobile", "5. Mobile apps", "Use this for Flutter apps. Expo apps use the open source expo-native-ui skill.",
     [
         ("flutter-app", "Builds, tests and releases Flutter apps with simple defaults.", [
             ("/flutter-app create a Flutter attendance app with Supabase login",
              "A clean folder layout, login, a Material 3 theme and the first tests."),
             ("/flutter-app add a profile screen with widget tests",
              "The screen built with your tokens, plus widget tests."),
             ("/flutter-app prepare the Android release",
              "The release checklist: icons, signing, permissions, version and store details."),
         ]),
     ]),
    ("research", "6. Research and capstone papers",
     "These use scite for checked citations. Connect scite first (see the README, 'Connect scite').",
     [
         ("literature-review", "Deep research and RRL with checked citations.", [
             ("/literature-review make the RRL for an AI study planner app for senior high students",
              "An RRL grouped by theme, with real, checked sources in APA 7."),
             ("/literature-review find 10 recent studies on mobile attendance systems",
              "A source list with what each study found and how it was cited by others."),
             ("/literature-review what is the research gap on QR code attendance?",
              "The gap, backed by the studies that show it."),
         ]),
         ("capstone-paper", "BSIT capstone or thesis, from title to defense.", [
             ("/capstone-paper make 3 title proposals for a clinic appointment system",
              "3 titles, each with a short problem, objectives and scope."),
             ("/capstone-paper write Chapter 3 based on our system",
              "Methods that match the system you really built."),
             ("/capstone-paper make the SUS and ISO 25010 survey for Chapter 4",
              "The survey, the scoring and the interpretation table."),
             ("/capstone-paper prepare us for the defense",
              "Likely panel questions and short, honest answers."),
         ]),
         ("plain-writing", "Wording that does not read as AI written.", [
             ("/plain-writing check Chapter 2 for words that sound like AI",
              "Each flagged line with a plainer way to say it."),
             ("/plain-writing rewrite this paragraph in simple words",
              "The same meaning in basic, common words."),
         ]),
         (None, "The capstone-researcher agent: ask for it in words (it is not a / command).", [
             ("Use the capstone-researcher agent to write our Chapter 2 RRL",
              "The agent runs literature-review, capstone-paper and plain-writing together."),
             ("Use the capstone-researcher agent to check our whole paper before submission",
              "A full check of citations, chapter format and wording."),
         ]),
     ]),
    ("helpers", "7. Open source helpers you can also call",
     "These come with the one-command install. Aaron Intelligence calls them for you, but you can "
     "also name them yourself.",
     [
         (None, "Building, fixing and checking", [
             ("/systematic-debugging the login page crashes after I press submit",
              "Finds the real cause before changing any code."),
             ("/performance-optimization my dashboard takes 6 seconds to load",
              "Measures first, then fixes the slowest part."),
             ("/security-and-hardening check my signup form and API",
              "Input checks, login, sessions, secrets and package problems."),
             ("/webapp-testing test the checkout flow in the browser",
              "Clicks through the real app and reports what breaks."),
             ("/statistical-analysis which test compares two groups' SUS scores?",
              "The right test, the steps to run it, and how to report it."),
             ("/idea-refine I want to make something for tricycle drivers",
              "Many options first, then the sharpest few, ready for viability-check."),
             ("/documentation-and-adrs write the handover docs for this project",
              "Setup, deploy and decision notes the next team can follow."),
         ]),
         (None, "Commands only you can type (the assistant cannot start these)", [
             ("/grill-me", "A deep interview about your app idea before planning."),
             ("/to-spec", "Turns the plan into a SPEC.md."),
             ("/to-tickets", "Turns the spec into tickets for your issue tracker."),
         ]),
     ]),
]

MANY_JOBS = [
    ("Finish my booking app, make it faster, check it's secure, then write Chapter 4 about it.",
     "resume-build, then performance-optimization, then security-and-hardening and ship-check, "
     "then capstone-paper with statistical-analysis."),
    ("Build me the navbar and the footer, then check both on phone and desktop.",
     "ui-ux-design tokens, the build loop for each part, then the ui-ux-design review."),
    ("Add AI recommendations to my store and make sure they are safe.",
     "ai-ladder, the build loop, then llm-feature-safety and llm-eval."),
    ("Our clinic app stores health records. Is it safe, legal and ready for real patients?",
     "privacy-check (health records are sensitive), security-and-hardening, reliability-check, "
     "then ship-check."),
    ("Review my whole app before the demo and tell me what to fix first.",
     "ui-ux-design review, output-auditor, then ship-check, sorted by what blocks the demo."),
]

TIPS = [
    "<b>Say what, for whom, and where.</b> \"Build the navbar for the admin dashboard with links to "
    "Orders, Menu and Reports\" works better than \"make a navbar\".",
    "<b>Mention your limits.</b> A deadline, team size, budget or school rule changes the plan.",
    "<b>You can skip the skill name.</b> Plain words work: the starting skill picks the rest.",
    "<b>Approve the plan.</b> Every path that writes code stops once so you can say yes or change it.",
    "<b>Start a new chat after installing or updating</b>, so the skills are loaded.",
    "<b>Installed with the Claude Code plugins?</b> Add the plugin name in front: "
    "/aaeyron-core:aaeyron-start, /aaeyron-behavior:ui-ux-design, and so on.",
]


def styles():
    s = {}
    s["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=26, leading=31,
                                textColor=PRIMARY, alignment=TA_CENTER, spaceAfter=8)
    s["subtitle"] = ParagraphStyle("subtitle", fontName="Helvetica", fontSize=13, leading=18,
                                   textColor=MUTED, alignment=TA_CENTER, spaceAfter=4)
    s["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=17, leading=22,
                             textColor=PRIMARY, spaceBefore=4, spaceAfter=6)
    s["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12, leading=16,
                             textColor=INK, spaceBefore=10, spaceAfter=2)
    s["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14.5,
                               textColor=INK, spaceAfter=6)
    s["muted"] = ParagraphStyle("muted", parent=s["body"], textColor=MUTED, fontSize=9.5)
    s["cell"] = ParagraphStyle("cell", fontName="Helvetica", fontSize=9.3, leading=12.8, textColor=INK)
    s["code"] = ParagraphStyle("code", fontName="Courier-Bold", fontSize=9, leading=12.3, textColor=PRIMARY)
    s["head"] = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=9.3, leading=12, textColor=INK)
    s["bullet"] = ParagraphStyle("bullet", parent=s["body"], leftIndent=12, bulletIndent=0)
    return s


def table(rows, st, widths, header):
    data = [[Paragraph(header[0], st["head"]), Paragraph(header[1], st["head"])]]
    for a, b in rows:
        data.append([Paragraph(escape(a), st["code"]), Paragraph(escape(b), st["cell"])])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("BACKGROUND", (0, 1), (0, -1), CODE_BG),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


class TocLine(Flowable):
    """One Contents line that jumps to its section when clicked."""

    def __init__(self, text, key, width):
        super().__init__()
        self.text, self.key, self.width, self.height = text, key, width, 19

    def draw(self):
        c = self.canv
        c.setFont("Helvetica", 11)
        c.setFillColor(PRIMARY)
        c.drawString(0, 5, self.text)
        c.linkRect("", self.key, (0, 0, self.width, self.height), relative=1, thickness=0)


class Doc(SimpleDocTemplate):
    def afterFlowable(self, f):  # PDF bookmarks for the sidebar
        key = getattr(f, "_bookmark", None)
        if key:
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(f._bookmark_title, key, level=0)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 10 * mm, "Aaron Intelligence (AI): Prompt Examples")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def heading(text, key, st):
    p = Paragraph(f'<a name="{key}"/>{escape(text)}', st["h1"])
    p._bookmark, p._bookmark_title = key, text
    return p


def build():
    st = styles()
    width = A4[0] - 36 * mm
    widths = [width * 0.47, width * 0.53]
    story = [Spacer(1, 45 * mm),
             Paragraph("Aaron Intelligence (AI)", st["title"]),
             Paragraph("Prompt Examples: what to type after you install the skills", st["subtitle"]),
             Spacer(1, 6 * mm),
             Paragraph(f'By Aaeyron | <a href="{REPO}" color="#1F4E99">{REPO}</a>', st["subtitle"]),
             Spacer(1, 18 * mm)]

    story.append(Paragraph("<b>Contents</b> (click to jump)", st["body"]))
    toc = [("how", "How to use a skill"), *[(k, t) for k, t, _, _ in SECTIONS],
           ("many", "8. Many jobs in one prompt"), ("tips", "9. Tips for better results")]
    for key, title in toc:
        story.append(TocLine(title, key, width))
    story.append(PageBreak())

    story.append(heading("How to use a skill", "how", st))
    story.append(Paragraph(
        "After you install everything (see the README, <b>How to install</b>) and start a new chat, "
        "you can use a skill in three ways:", st["body"]))
    story.append(table([
        ("Build me the navbar part",
         "Plain words. The starting skill, aaeyron-start, reads it and picks the skills it needs."),
        ("/aaeyron-start build me the navbar part",
         "Type / and the skill name, then your request. Use this when you installed with setup.py."),
        ("/aaeyron-core:aaeyron-start build me the navbar part",
         "The same, when you installed the Claude Code plugins: plugin name, a colon, then the skill."),
    ], st, widths, ("Type this", "How it works")))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "Every example below uses the short form, <font name='Courier-Bold'>/skill-name request</font>. "
        "Change the words after the skill name to fit your own project.", st["muted"]))

    for key, title, intro, groups in SECTIONS:
        story.append(PageBreak() if key in ("build", "research") else Spacer(1, 8))
        story.append(heading(title, key, st))
        story.append(Paragraph(escape(intro), st["body"]))
        for skill, what, rows in groups:
            label = f"<font name='Courier-Bold' color='#1F4E99'>{skill}</font>: {escape(what)}" if skill \
                else f"<b>{escape(what)}</b>"
            story.append(KeepTogether([Paragraph(label, st["h2"]) if skill else Paragraph(label, st["body"]),
                                       table(rows, st, widths, ("Type this", "What you get")),
                                       Spacer(1, 4)]))

    story.append(Spacer(1, 8))
    story.append(heading("8. Many jobs in one prompt", "many", st))
    story.append(Paragraph(
        "You can put several jobs in one prompt. aaeyron-start splits them and runs each job's skills "
        "one at a time: building or fixing first, then checks, then writing about it.", st["body"]))
    story.append(table(MANY_JOBS, st, widths, ("Type this", "Skills it runs, in order")))

    story.append(Spacer(1, 8))
    story.append(heading("9. Tips for better results", "tips", st))
    for tip in TIPS:
        story.append(Paragraph(tip, st["bullet"], bulletText="•"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        f'Full list of skills and what each one does: the README on GitHub, <a href="{REPO}#all-my-skills" '
        f'color="#1F4E99">All my skills</a>.', st["muted"]))

    doc = Doc(str(OUT), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
              topMargin=18 * mm, bottomMargin=18 * mm,
              title="Aaron Intelligence (AI): Prompt Examples", author="Aaeyron",
              subject="What to type after installing the Aaron Intelligence skills")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
