# Aaron Intelligence (AI)

**Aaeyron's Skills: turn a one-line idea into a web, mobile or AI app that is ready to launch.**

> **This is the generative and agentic AI workflow set that I, Aaron, use** to plan, build,
> check and launch my own apps and research. It's the same set of skills and steps I
> follow in my own projects, shared so you can use it too.

By [Aaron Seth Nagtalon (Aaeyron)](https://github.com/Aaeyron).

**Quick navigation:** [Start here](#start-here-find-what-you-need) · [How it works](#how-it-works-the-brain-and-the-hands) · [Workflow](#my-workflow-step-by-step) · [All skills](#all-my-skills) · [Install](#one-line-copy-paste-done) · [VS Code guide](#step-by-step-set-it-up-in-vs-code-using-the-terminal) · [Prompt examples (PDF)](#prompt-examples-pdf) · [How to use it](#how-to-use-it) · [Research](#research-and-capstone-papers-with-scite) · [Quality checks](#quality-checks-everything-it-checks) · [Files](#whats-in-this-repo)

You type a short request like *"build a booking app"* or *"add an AI chatbot to my school
portal"*. Aaron Intelligence then guides your AI coding assistant through the whole job,
step by step, the way an experienced developer would:

1. understand what you really want,
2. check if it's worth building and if it can be built in your time and budget,
3. pick simple, proven tools,
4. use only as much AI as the feature truly needs,
5. stop the project from growing too big or too complicated,
6. design clean, consistent screens using Google's Material 3, Apple's design rules and
   accessibility standards,
7. build it in small, tested pieces,
8. check the finished work before it reaches real users: speed, security, privacy
   (Data Privacy Act), reliability, cost and every other quality in
   [Quality checks](#quality-checks-everything-it-checks).

Already started building? It can also **pick up a project that is partly done**: it checks
what really works, writes down where things stand, fixes what's broken, and continues.

It also helps with **research and BSIT capstone papers**: deep research based on
[scite](https://scite.ai), a Review of Related Literature (RRL) with checked citations,
a paper from title proposal to defense that matches the system you actually built, and
plain wording that does not read as AI-generated.

It works in **Claude Code**, and in any other AI coding assistant that supports the open
[Agent Skills](https://agentskills.io) format.

---

## Start here: find what you need

| I want to... | Go to |
|---|---|
| Understand what this is in 2 minutes | [How it works](#how-it-works-the-brain-and-the-hands) |
| See example prompts for every skill (downloadable PDF) | [Prompt examples (PDF)](#prompt-examples-pdf) |
| Install everything with one line (copy and paste) | [One line install](#one-line-copy-paste-done) |
| Set it up in VS Code, step by step | [VS Code guide](#step-by-step-set-it-up-in-vs-code-using-the-terminal) |
| Install everything with one command | [The quick way](#the-quick-way-one-command-for-everything): `python setup.py` |
| Use only some of the skills in my own workflow | [Use only the parts you want](#use-only-the-parts-you-want) |
| See how it designs clean, consistent screens | [How it designs](#how-it-designs-clean-and-consistent-screens) |
| See every quality it checks (ISO/IEC 25010, privacy, AI) | [Quality checks](#quality-checks-everything-it-checks) |
| Get a privacy notice or capstone consent form template | [ra10173-checklist.md](plugins/aaeyron-strategy/skills/privacy-check/references/ra10173-checklist.md) |
| See every skill and what it does | [All my skills](#all-my-skills) |
| Read the exact instructions a skill gives the AI | the skill's `SKILL.md`, linked in [All my skills](#all-my-skills) |
| See the full step-by-step workflow | [My workflow, step by step](#my-workflow-step-by-step) |
| Continue a project I already started | [`resume-build`](plugins/aaeyron-core/skills/resume-build/SKILL.md): say *"Continue building this app. Check what works first."* |
| Know which skill handles which job | [skill-map.md](plugins/aaeyron-core/skills/aaeyron-start/references/skill-map.md) |
| See which skills run for a prompt like mine | [One prompt, many jobs](plugins/aaeyron-core/skills/aaeyron-start/references/skill-map.md#one-prompt-many-jobs) |
| See the questions asked for a new product | [core-questions.md](plugins/aaeyron-core/skills/aaeyron-start/references/core-questions.md) |
| See the decision record it creates in my project | [DECISIONS.md template](plugins/aaeyron-core/skills/aaeyron-start/assets/DECISIONS.md) |
| See the progress file it keeps when continuing a project | [PROGRESS.md template](plugins/aaeyron-core/skills/resume-build/assets/PROGRESS.md) |
| See the AI safety checklist | [checklist.md](plugins/aaeyron-llm/skills/llm-feature-safety/references/checklist.md) |
| See the design rules: colors, fonts, spacing, shapes, motion | [design-tokens.md](plugins/aaeyron-behavior/skills/ui-ux-design/references/design-tokens.md) |
| Do deep research or an RRL with checked citations | [Research and capstone papers](#research-and-capstone-papers-with-scite) |
| Write my capstone or thesis paper | [capstone-paper](plugins/aaeyron-research/skills/capstone-paper/SKILL.md) and the [capstone-researcher agent](plugins/aaeyron-research/agents/capstone-researcher.md) |
| Make my paper sound less like AI | [plain-writing](plugins/aaeyron-research/skills/plain-writing/SKILL.md) and its [word list](plugins/aaeyron-research/skills/plain-writing/references/word-list.md) |
| Connect scite | [rrl-guide.md](plugins/aaeyron-research/skills/literature-review/references/rrl-guide.md#connect-scite) |
| See the UI/UX and consistency checklist | [review-checklist.md](plugins/aaeyron-behavior/skills/ui-ux-design/references/review-checklist.md) |
| Use it with Cursor, Codex, Copilot or another assistant that can't load skills | [AGENTS.md](AGENTS.md) |
| See which external skills are used and their exact versions | [external-skills/skills.json](external-skills/skills.json) |
| See who wrote the external skills and their licenses | [CREDITS.md](CREDITS.md) |
| Understand the folders and files | [What's in this repo](#whats-in-this-repo) |

### Contents

1. [First, a few basic terms](#first-a-few-basic-terms)
2. [How it works: the brain and the hands](#how-it-works-the-brain-and-the-hands)
3. [My workflow, step by step](#my-workflow-step-by-step)
4. [The AI ladder](#the-ai-ladder-how-much-ai-does-a-feature-need)
5. [The default tools (stack)](#the-default-tools-stack)
6. [How it designs: clean and consistent screens](#how-it-designs-clean-and-consistent-screens)
7. [Research and capstone papers (with scite)](#research-and-capstone-papers-with-scite)
8. [Quality checks](#quality-checks-everything-it-checks)
9. [All my skills](#all-my-skills)
10. [The external skills it uses](#the-external-skills-it-uses-the-hands)
11. [How to install](#how-to-install) (with a [step by step VS Code guide](#step-by-step-set-it-up-in-vs-code-using-the-terminal))
12. [Use only the parts you want](#use-only-the-parts-you-want)
13. [Prompt examples (PDF)](#prompt-examples-pdf)
14. [How to use it](#how-to-use-it)
15. [Keeping it fast and cheap](#keeping-it-fast-and-cheap-token-budget)
16. [What's in this repo](#whats-in-this-repo)

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## First, a few basic terms

| Term | What it means here |
|---|---|
| **AI coding assistant** (or "agent") | A program like Claude Code that reads your project and writes code for you when you ask. |
| **Skill** | A written set of instructions the assistant follows for one kind of job, like "choose the tech stack" or "check before launch". It is a file called `SKILL.md`. The assistant loads it on its own when the job comes up. |
| **Plugin** | A group of related skills that you install together. |
| **Stack** | The set of tools an app is built with: the language, framework, database and hosting. |
| **LLM** | A large language model, the kind of AI behind chatbots like Claude or ChatGPT. |
| **MVP** | Minimum viable product: the smallest version of your app that is still useful. |
| **Eval** | A small test for an AI feature: sample questions, the expected answers, and a passing score. |
| **Gate** | A check the work must pass before moving to the next step. |
| **Agent (helper agent)** | A ready-made AI helper with one role, like `capstone-researcher`. Your assistant can hand it a whole task. |
| **RRL** | Review of Related Literature: the chapter that summarizes what earlier books and studies say about your topic. |
| **scite** | A research tool ([scite.ai](https://scite.ai)) that shows whether later studies **support**, **contrast** or only **mention** a paper ("Smart Citations"), and checks references for retractions and fake or wrong DOIs. |
| **Capstone** | The final project of a degree: usually an app plus a research paper (Chapters 1 to 5) and a defense. |
| **UI / UX** | UI (user interface) is how the app looks: screens, buttons, colors. UX (user experience) is how easy and pleasant it is to use. |
| **Design system** | One set of rules for colors, fonts, spacing, shapes and components, used the same way on every screen. |
| **Design tokens** | The named values in a design system (like `primary` color or `medium` corner size), used in code instead of raw numbers. |
| **`DECISIONS.md`** | A file Aaron Intelligence creates in your project. It records what was decided and why, so the assistant remembers it next time. |
| **`PROGRESS.md`** | A file `resume-build` keeps in your project. It shows what works, what's broken, what's half done and the next steps, so a new chat can continue where the last one stopped. |

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## How it works: the brain and the hands

Aaron Intelligence is split into two parts.

**The brain** is my own set of skills, in this repo. It does the thinking: it decides
*what* to build, *which* tools to use, *how much* AI to use, and *whether* the result is
good enough to launch.

**The hands** are well-known skills written by other trusted developers (Anthropic,
Vercel, Trail of Bits, Hugging Face, the Flutter team, Addy Osmani and others). They do
the hands-on building: writing tests, fixing bugs, designing screens, making the app safe
and fast. The brain sends each job to the one best skill
for it. These skills are downloaded from their original authors, not copied here, and
are credited in [CREDITS.md](CREDITS.md).

You don't have to name any skill. Write one prompt, even one with several jobs in it, and
`aaeyron-start` works out which brain and hands skills each job needs.

```
            your request
                 │
  ┌──────────────▼───────────────────────────────────────────┐
  │  BRAIN: plan it                                          │
  │  aaeyron-start → stack-decider → ai-ladder → scope-guard │
  │  writes DECISIONS.md in your project                     │
  └──────────────┬───────────────────────────────────────────┘
                 │ sends each job to the one best skill
  ┌──────────────▼───────────────────────────────────────────┐
  │  HANDS: build it                                         │
  │  small steps · tests first · debugging · UI · security   │
  └──────────────┬───────────────────────────────────────────┘
                 │
  ┌──────────────▼───────────────────────────────────────────┐
  │  BRAIN: check it                                         │
  │  ui-ux-design · llm-feature-safety · llm-eval · output-auditor · ship-check │
  └──────────────────────────────────────────────────────────┘
```

### The three rules behind everything

1. **Use the least AI that works.** Plain code first. More AI only when a test proves the
   simpler way is not good enough. (See "The AI ladder" below.)
2. **Keep it simple.** One app, one database, popular tools. Anything bigger needs a
   written reason backed by evidence.
3. **Write every decision down.** Each choice goes into `DECISIONS.md`, together with the
   simpler option that was turned down and when to look at it again.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## My workflow, step by step

Every request starts with the **`aaeyron-start`** skill. It reads your project, sorts the
request, and picks how much process the job needs. A one-line fix shouldn't go through
the same steps as a whole new app.

### Step 1: Sort the request

It looks at five things and writes them down:

| Question | Possible answers |
|---|---|
| What kind of product? | web, mobile, both, or an API only |
| How much AI? | level L0 (none) to L6 (train your own model) |
| What kind of data? | public, personal (names, emails, location), or sensitive (health, money, minors, IDs) |
| How many users? | a demo or hackathon, real users, or a live product run by a team |
| How big is the job? | tiny, one feature, a whole new product, or an unfinished project to continue |

### Step 2: Ask only the questions that matter

It asks a question only if the answer would change the plan. Everything else gets a
sensible default, which it tells you.

- **Tiny job:** no questions.
- **One feature:** 3 questions at most.
- **New product:** about 7 key questions, one at a time.

### Step 3: Follow the right path for the size

**Unfinished project** (you ask it to continue, finish or take over something already
started): `resume-build` runs the build, tests and app to see what really works, sorts
every task into done, broken, half done or not started, and writes it all in
`PROGRESS.md`. Then it fixes broken things first, finishes half-done work next, and only
then starts new tasks, one small step at a time, using the paths below. The next session
reads `PROGRESS.md` and continues from there.

**Tiny job** (one file, an obvious fix): build it, check it works, done.

**One feature** (one new capability in an existing app):
decide the AI level (if AI is involved) → check it isn't too complicated → check personal
data (if any) → short plan →
**you approve the plan** → build → design check (if screens changed) → check the result →
launch check (if real users will see it).

**New product:**

| # | Step | Skill used |
|---|---|---|
| 1 | Is it worth building? Real demand, competitors, the reason to switch. Then: can it be built with your time, people and budget? Cut it down to an MVP. | `viability-check`, `feasibility-check` |
| 2 | Choose the tools (stack). | `stack-decider` |
| 3 | Decide how much AI is needed. | `ai-ladder` |
| 4 | Remove anything too complicated for now. | `scope-guard` |
| 5 | Describe the real users and what to measure. | `behavior-insights` |
| 6 | Create the design system and plan the main screens. | `ui-ux-design` |
| 7 | Write the plan (`SPEC.md`) and a numbered task list. | |
| 8 | **You approve the plan.** | |
| 9 | Build it, one task at a time (see Step 4). | external skills |
| 10 | Make the AI features safe, fair and accurate. Check personal data against the Data Privacy Act. | `llm-feature-safety`, `llm-eval`, `privacy-check` |
| 11 | Check the monthly cost and upkeep, then that it keeps working: backups, errors, offline, growth. | `sustainability-check`, `reliability-check` |
| 12 | Check the design, ease of use and consistency of every screen. | `ui-ux-design` |
| 13 | Compare what was built with what was asked. | `output-auditor` |
| 14 | Final go / no-go before launch. | `ship-check` |

Every path that writes code stops once so **you** can approve the plan, except tiny fixes.

### Step 4: Build in small, tested pieces

For each task in the list:

1. Build one small piece that works end to end (`incremental-implementation`).
2. Write a test first, then the code that passes it (`test-driven-development`).
3. Use the right expert skill for the job: screens built with the design system
   (`ui-ux-design`, plus `frontend-design` and `web-design-guidelines` on the web), React and Next.js (`vercel-react-best-practices`), mobile
   (`flutter-app` or `expo-native-ui`), or model training (`trl-training`, only for AI
   level L5 or L6).
4. Keep it safe and fast: `security-and-hardening` for input, login and data code, and
   `performance-optimization` when something is measured slow.
5. If something breaks, find the real cause before changing code (`systematic-debugging`).
6. Prove it works before calling it done (`verification-before-completion`).

### Step 5: Check before launch

- **`ui-ux-design`** (review) checks every changed screen on a small phone, a tablet and
  a desktop, in dark mode and with large text. It looks for missing loading, empty and
  error states, hard-to-use forms, accessibility problems, and anything that doesn't
  match the rest of the app.
- **`output-auditor`** compares what was built with what you asked for, and explains it
  in plain words so you can trust it or spot what's missing.
- **`ship-check`** is the final gate. It **blocks** the launch if tests fail, secret keys
  are exposed, user data isn't protected, the security review finds a problem, the design
  check found a blocking problem, AI features haven't passed their safety and quality checks,
  personal data has no consent or protection (`privacy-check`), user data has no tested
  backup (`reliability-check`), or there's no way to undo the release. Small cosmetic issues are reported but do not block.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## The AI ladder: how much AI does a feature need?

The `ai-ladder` skill always starts at the bottom and climbs only when a test proves the
lower level isn't enough.

| Level | What it is | Use it only when |
|---|---|---|
| **L0** | No AI: rules, filters, search, sorting | always try this first |
| **L1** | One AI (LLM) call that returns structured data | plain rules can't handle the language or judgement needed |
| **L2** | RAG: look up your own data first, then ask the AI | the answer depends on your own documents or records |
| **L3** | Tool calling: the AI can run functions in your app | it must get live data or take an action |
| **L4** | Agent: the AI plans and runs several steps by itself | the steps can't be known in advance |
| **L5** | Fine-tune a small model | tests show L1 to L3 fail, or cost or speed at scale demand it |
| **L6** | Train your own model | you have labeled data and a goal that prompting can't reach |

Example: "suggest a menu item" may only need L0 (show the best sellers). A chatbot that
answers questions about your school's handbook needs L2.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## The default tools (stack)

The `stack-decider` skill picks proven, popular tools. If you already use other tools,
it keeps yours.

| Need | Default choice |
|---|---|
| Web app | Next.js with TypeScript |
| Database, login and file storage | Supabase (Postgres) |
| Hosting | Vercel |
| Mobile app | Flutter (or Expo if your team only knows React) |
| AI search over your documents | pgvector, inside the same database |
| AI model | a hosted AI service, called only from the server |
| Payments | a hosted checkout such as Stripe or PayMongo |
| Styling | Tailwind with one component library, themed with the design system |
| Design system | Google Material 3 (Apple's rules for iOS-only apps), made by `ui-ux-design` |

**Things it blocks unless there's written proof they're needed:** splitting the app into
many small services, Kubernetes, a second database, message queues, building your own
login system, multi-agent AI, training a model before testing simpler options, and extra
layers of code that serve only one use.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## How it designs: clean and consistent screens

The `ui-ux-design` skill combines four well-known standards:

| Standard | What it brings |
|---|---|
| **Google Material 3** (with the newer **Material 3 Expressive** style where supported) | the base design system: colors, fonts, spacing, shapes, shadows, motion, layouts and components |
| **Apple Human Interface Guidelines** | how iPhone apps should behave: safe areas, back swipe, tab bars, text that grows with the user's settings |
| **WCAG 2.2 (level AA)** | accessibility: readable contrast, keyboard use, big enough tap areas, screen reader labels |
| **Nielsen's 10 usability rules** | ease of use: clear status, plain words, preventing mistakes, easy undo |

**It always checks for the latest first.** Design standards change often, so before
designing, the assistant searches the web for the newest Material Design, Apple and WCAG
updates (and the latest version of your UI library), using official sources first. It
writes down the date and what changed, and repeats the check about every 3 months. If no
web search is available, it uses the built-in values and tells you they weren't checked.

It works in two modes:

**1. Design (before screens are built)**
- Picks the base: Material 3 for Android, Flutter and the web; Apple's rules for iOS-only apps.
- Makes the full color palette from **one brand color**, in light and dark mode.
- Sets up one design system: the Material 3 font sizes, spacing on a 4-point grid,
  one set of corner shapes, shadows and motion, and a layout for phone, tablet and desktop.
- Plans each main screen: its one main action, its layout on each screen size, and every
  state (loading, empty, error, success, offline).
- Follows rules for a clean look: plenty of space, one accent color, one main button per
  screen, one icon set, and short, meaningful motion.

**2. Review (before launch)**
- Opens every changed screen on a small phone, a tablet and a desktop, in dark mode and
  with large text.
- Checks ease of use, forms, accessibility and how fast it feels.
- Checks **consistency** across the whole app: the same colors, sizes, buttons, wording
  and error messages everywhere, with no one-off values.
- Serious problems block the launch through `ship-check`.

The exact values are in [design-tokens.md](plugins/aaeyron-behavior/skills/ui-ux-design/references/design-tokens.md),
and the full checklist is in [review-checklist.md](plugins/aaeyron-behavior/skills/ui-ux-design/references/review-checklist.md).

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## Research and capstone papers (with scite)

The `aaeyron-research` plugin is for the paper side of a project, especially a **BSIT
capstone**. All of its research is based on **scite**, so every source is real and
checked, and all of its writing is in plain words.

**Why scite?** A normal search only finds papers. scite also shows what *later* studies
say about each paper: whether they **support** it, **contrast** it, or only **mention**
it. It also catches retracted papers, wrong DOIs and predatory journals. This makes your
RRL stronger and protects you from citing bad or fake sources.

### `literature-review`: deep research and RRL, based on scite

1. Checks that scite is connected. If not, it stops and shows you how to connect it.
2. Turns your topic into 2 to 4 research questions and a written search plan.
3. **Deep search with scite:** searches papers, screens them, then follows their
   citations (older papers they cite and newer papers that cite them) until new
   searches find mostly the same papers. It logs how many were found and kept.
4. Checks each paper with scite: supporting and contrasting citations, retractions,
   and the journal.
5. Fills a **synthesis matrix** (author, method, findings, scite result, theme).
6. Writes the RRL **by theme**, in the common Philippine format (foreign and local
   literature and studies, synthesis, theoretical and conceptual framework), in APA 7th
   edition, and states the **research gap**.
7. Checks the main claims against the papers and verifies every reference before
   giving it to you.

Facts that scite does not cover (laws, ISO standards, PSA or DepEd statistics, your
client's records) come from the official source and are labeled as such. Never blogs.

### `capstone-paper`: BSIT capstone from title to defense

- **Title proposal:** 3 title ideas in plain words, each checked with scite for similar
  studies and a real gap, plus a feasibility check. Then the concept paper.
- **Chapters 1 to 5**, following your school's template first, and written from your
  project files (`DECISIONS.md`, `SPEC.md`, the code) so the paper describes the system
  you **really** built.
- **The BSIT parts:** requirements, development method, system design diagrams (context
  diagram, DFD, use case, ERD, architecture), tools, and testing (unit, integration,
  system and user acceptance tests).
- **Evaluation:** ISO/IEC 25010 (2011 or 2023 edition), the System Usability Scale (SUS),
  the Technology Acceptance Model (TAM), and `llm-eval` results for AI features, with
  the weighted mean and the usual 5 point interpretation table.
- **Every cited fact** is found and checked through scite, including the original
  sources of the methods and instruments.
- **Appendices** checklist and **defense** preparation: 15 to 25 likely panel questions
  with answers that point to your pages, tables and sources.

### `plain-writing`: text that does not read as AI-generated

Advisers and AI detectors notice the same habits. This skill removes them:
- **fancy words** like "delve", "leverage", "utilize", "robust", "seamless", "crucial"
  (each has a plain choice in the [word list](plugins/aaeyron-research/skills/plain-writing/references/word-list.md)),
- **hyphenated compound words**: "AI-powered app" becomes "app that uses AI",
  "user-friendly" becomes "easy to use", "real-time" becomes "in real time",
- **dashes used as punctuation** (— and –), and filler like "In today's digital age",
- very long sentences.

It keeps a term as it is when it is **the standard term** (ISO/IEC 25010,
quasi-experimental, t-test, e-commerce) or when it **comes from the source** (a direct
quote, a paper title, a term the author defines). A checker script finds every problem
for you:

```
python plugins/aaeyron-research/skills/plain-writing/scripts/check_writing.py paper/chapter-1.md
```

It skips quotes, citations, links and the reference list, and reports each item with a
plain fix.

### The `capstone-researcher` agent

A ready-made helper that uses all three skills. Ask your assistant something like
*"use the capstone-researcher agent to make our RRL"*, and it researches through scite,
writes the files, checks every citation and checks the wording.

**Honesty rules built in:** it never invents a paper, quote, DOI, survey answer, test
result or feature; it shows studies that disagree too; it describes only what you really
built; and it reminds you to follow your school's rules on AI use. You still need to read
the key papers and understand every sentence, because you will defend it.

**Connect scite** (needs a scite paid plan or free trial):
- Claude (web or desktop): open the connectors directory, find **Scite**, and connect.
- Claude Code: `claude mcp add --transport http scite https://api.scite.ai/mcp`, then
  run `/mcp` to sign in.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## Quality checks: everything it checks

A good app is more than "it works". Aaron Intelligence checks every quality below, based
on **ISO/IEC 25010** (the software quality standard BSIT panels use) plus product, privacy
and AI checks. My own skills make the decision; open source skills do the detailed work.

| Quality | The question | My skill | Open source helpers |
|---|---|---|---|
| **Viability** | Is it worth building? Do people want it? Who are the competitors? | `viability-check` | `idea-refine` |
| **Feasibility** | Can it be built with this time, team and budget? | `feasibility-check` | `/grill-me` |
| **Functional suitability** | Does it do what was asked? | `output-auditor` | `code-review-and-quality`, `verification-before-completion` |
| **Usability and consistency** | Is it easy to use, and does every screen match? | `ui-ux-design` | `frontend-design`, `web-design-guidelines` |
| **Accessibility** | Can people with disabilities use it? | `ui-ux-design` | `accessibility-engineering` |
| **Compatibility** | Does it work on other browsers, old phones, slow internet? | `ui-ux-design` (checklist part 9) | `webapp-testing` |
| **Localization** | Filipino or English, local dates and ₱ money formats? | `ui-ux-design` (checklist part 10) | `flutter-setup-localization` |
| **Performance** | Is it fast? | `ship-check`, `sustainability-check` | `performance-optimization` |
| **Reliability** | Does it keep working? Errors, backups that restore, offline use | `reliability-check` | `observability-and-instrumentation`, `ci-cd-and-automation` |
| **Scalability** | Can it handle more users later, and when do we act? | `reliability-check` (growth plan) | `performance-optimization` |
| **Portability** | Can we move to another host without a rewrite? | `reliability-check` (moving out plan) | `documentation-and-adrs` |
| **Security** | Is it safe from attacks and leaks? | `ship-check` | `security-and-hardening`, `differential-review` |
| **Privacy** | Does it follow the Data Privacy Act (RA 10173)? Consent, notice, deletion | `privacy-check` | `security-and-hardening` |
| **Sustainability** | Can we pay for it and keep it running? Is it green? | `sustainability-check` | `performance-optimization` |
| **Maintainability** | Can someone else fix it after we leave? | `sustainability-check` | `documentation-and-adrs`, `code-review-and-quality` |
| **Observability** | Can we see what's wrong when it's live? | `reliability-check` | `observability-and-instrumentation` |
| **Testability** | Can we prove it works? | the build loop | `test-driven-development`, `verification-before-completion` |
| **AI quality** | Is the AI accurate enough? | `llm-eval` | |
| **Responsible AI** | Is the AI safe, fair to every group, and honest about being AI? | `llm-feature-safety` | `security-and-hardening` |

For a capstone, these checks also give evidence for each ISO/IEC 25010 characteristic in
Chapter 4 (see `capstone-paper`).

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## All my skills

| Plugin | Skill | What it does, in plain words |
|---|---|---|
| **aaeyron-core** (install this first) | [`aaeyron-start`](plugins/aaeyron-core/skills/aaeyron-start/SKILL.md) | The starting point. Reads your request, sorts it, and decides which steps and skills to use. |
| | [`resume-build`](plugins/aaeyron-core/skills/resume-build/SKILL.md) | Picks up a project that is already partly built. Runs it to see what really works, writes `PROGRESS.md`, fixes what is broken first, then continues one small step at a time. |
| | [`stack-decider`](plugins/aaeyron-core/skills/stack-decider/SKILL.md) | Picks the simplest, safest tools for your app and writes down why. |
| | [`ai-ladder`](plugins/aaeyron-core/skills/ai-ladder/SKILL.md) | Decides how much AI a feature really needs, from none (L0) to a custom model (L6). |
| | [`scope-guard`](plugins/aaeyron-core/skills/scope-guard/SKILL.md) | Stops the project from becoming more complicated than it needs to be. |
| | [`output-auditor`](plugins/aaeyron-core/skills/output-auditor/SKILL.md) | Checks that what the AI built matches what you asked for, and explains it simply. |
| | [`ship-check`](plugins/aaeyron-core/skills/ship-check/SKILL.md) | The final checklist before launch. Says GO or NO-GO. |
| **aaeyron-strategy** | [`viability-check`](plugins/aaeyron-strategy/skills/viability-check/SKILL.md) | Is the idea worth building? Real demand, competitors with sources, the one reason users would switch, and a cheap test before coding. |
| | [`feasibility-check`](plugins/aaeyron-strategy/skills/feasibility-check/SKILL.md) | Can this be built by these people, by this date, for this budget? Cuts it down to an MVP. |
| | [`sustainability-check`](plugins/aaeyron-strategy/skills/sustainability-check/SKILL.md) | Estimates the monthly running cost and upkeep, checks that others can maintain it, and suggests cheaper and greener options. |
| | [`reliability-check`](plugins/aaeyron-strategy/skills/reliability-check/SKILL.md) | Checks that the app keeps working: errors, backups that really restore, offline use, outside services failing, alerts, plus a growth plan and a moving-out plan. |
| | [`privacy-check`](plugins/aaeyron-strategy/skills/privacy-check/SKILL.md) | Checks personal data against the Philippine Data Privacy Act (RA 10173): consent, privacy notice, keeping only what's needed, deletion, breach plan. Includes a privacy notice and a capstone consent form template. |
| **aaeyron-llm** | [`llm-feature-safety`](plugins/aaeyron-llm/skills/llm-feature-safety/SKILL.md) | A safety checklist for any AI feature: protects against tricky inputs, data leaks and wrong answers. |
| | [`llm-eval`](plugins/aaeyron-llm/skills/llm-eval/SKILL.md) | Builds a small test set for an AI feature and sets the score it must reach before launch. |
| **aaeyron-behavior** | [`behavior-insights`](plugins/aaeyron-behavior/skills/behavior-insights/SKILL.md) | Describes who will use the app, predicts how they'll really behave, and decides what to measure. |
| | [`ui-ux-design`](plugins/aaeyron-behavior/skills/ui-ux-design/SKILL.md) | Designs clean, consistent screens for web and mobile (Google Material 3, Apple design rules, WCAG 2.2 accessibility), then checks every screen before launch. |
| **aaeyron-mobile** | [`flutter-app`](plugins/aaeyron-mobile/skills/flutter-app/SKILL.md) | How to structure, test and release a Flutter mobile app, including AI features inside it. |
| **aaeyron-research** | [`literature-review`](plugins/aaeyron-research/skills/literature-review/SKILL.md) | Deep research and an RRL, all based on scite, with every source and claim checked. |
| | [`capstone-paper`](plugins/aaeyron-research/skills/capstone-paper/SKILL.md) | A BSIT capstone paper from title proposal to defense that matches the system you built. |
| | [`plain-writing`](plugins/aaeyron-research/skills/plain-writing/SKILL.md) | Plain wording that does not read as AI-generated, with a checker script. |
| | agent: [`capstone-researcher`](plugins/aaeyron-research/agents/capstone-researcher.md) | A ready-made research helper for capstone teams that uses all three skills above. |

## The external skills it uses (the hands)

These are installed from their original authors by `external-skills/install.py`.
Each of my skills has an **Open source helpers** section. It names the external skills that do
the detailed work for it, and what my skill adds on top. So nothing is built twice: the
open source skills do what they already do well, and Aaron Intelligence adds the
decisions, the checks and the parts nobody else covers.
The full list, with exact versions, is in [`external-skills/skills.json`](external-skills/skills.json).

| Job | Skill | Author |
|---|---|---|
| Interview you about a new idea | `grill-me` | mattpocock |
| Write the plan and task list | `to-spec`, `to-tickets` | mattpocock |
| Build in small pieces | `incremental-implementation` | addyosmani |
| Write tests first | `test-driven-development` | obra (superpowers) |
| Find the cause of bugs | `systematic-debugging` | obra (superpowers) |
| Prove it works before saying done | `verification-before-completion` | obra (superpowers) |
| Review code changes for security | `differential-review` | Trail of Bits |
| Launch checklist | `shipping-and-launch` | addyosmani |
| Screen design | `frontend-design` | Anthropic |
| Design and accessibility review | `web-design-guidelines` | Vercel |
| React and Next.js best practices | `vercel-react-best-practices` | Vercel |
| Test the web app in a browser | `webapp-testing` | Anthropic |
| Expo mobile screens | `expo-native-ui` | Expo |
| Deeper security review | `audit-context-building` | Trail of Bits |
| Train or fine-tune a model | `trl-training` | Hugging Face |
| Make the whole app safe: input, login, sessions, secrets, packages | `security-and-hardening` | addyosmani |
| Make it faster: load time, Core Web Vitals, slow queries | `performance-optimization` | addyosmani |
| Review code quality | `code-review-and-quality` | addyosmani |
| Design clean APIs | `api-and-interface-design` | addyosmani |
| Fix accessibility problems (WCAG 2.2 AA) | `accessibility-engineering` | addyosmani |
| Logs, metrics and alerts for a live app | `observability-and-instrumentation` | addyosmani |
| Flutter app structure | `flutter-apply-architecture-best-practices` | Flutter team |
| Flutter widget tests | `flutter-add-widget-test` | Flutter team |
| Flutter layouts for phone, tablet and desktop | `flutter-build-responsive-layout` | Flutter team |
| Statistics for Chapter 4 | `statistical-analysis` | K-Dense |
| Critique the paper before the defense | `peer-review` | K-Dense |
| Source details scite doesn't have (books, local theses) | `citation-management` | K-Dense |
| Widen and sharpen a vague idea | `idea-refine` | addyosmani |
| Decision records and handover docs | `documentation-and-adrs` | addyosmani |
| Tests before every deploy, rollbacks | `ci-cd-and-automation` | addyosmani |
| Add a second language to a Flutter app | `flutter-setup-localization` | Flutter team |
| Write new skills | `skill-creator` | Anthropic |

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## How to install

### One line: copy, paste, done

You need [Python](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads).
Open the terminal in VS Code (`` Ctrl+` ``), paste one line, and press Enter. It downloads
Aaron Intelligence and installs **every skill, the agent and the open source skills** at
once, for all your projects. You never add skills one at a time.

**Windows (PowerShell):**

```powershell
git clone https://github.com/Aaeyron/Aaron-Intelligence $HOME\Aaron-Intelligence; cd $HOME\Aaron-Intelligence; python setup.py
```

**Mac / Linux:**

```bash
git clone https://github.com/Aaeyron/Aaron-Intelligence ~/Aaron-Intelligence && cd ~/Aaron-Intelligence && python3 setup.py
```

Then start a new chat or reload VS Code. That's it: just type what you want in plain words.

| Later, to... | Run from the `Aaron-Intelligence` folder |
|---|---|
| Update | `git pull`, then `python setup.py` |
| Remove everything | `python setup.py --uninstall` |
| Install for one project only | `python setup.py --project "PATH/TO/PROJECT"` |
| Use Copilot, Cursor or Codex | `python setup.py --agents-md "PATH/TO/PROJECT"` |

### Step by step: set it up in VS Code using the terminal

Follow these steps once. After that, the skills work in every project you open.

**1. Open the terminal in VS Code.**
Menu **Terminal → New Terminal**, or press `` Ctrl+` `` (`` Cmd+` `` on Mac).

**2. Check that Python and Git are installed.**

```
python --version
git --version
```

Each should print a version number. If not, install [Python](https://www.python.org/downloads/)
(on Windows, tick "Add Python to PATH") and [Git](https://git-scm.com/downloads), then
close and reopen VS Code. On Mac or Linux, use `python3` wherever this guide says `python`.

**3. Download Aaron Intelligence to a folder you keep** (not inside your app's project).

```
cd ~/Documents
git clone https://github.com/Aaeyron/Aaron-Intelligence
cd Aaron-Intelligence
```

**4. Pick one way to install it.**

| I use... | I want it in... | Run |
|---|---|---|
| Claude Code | all my projects | `python setup.py` |
| Claude Code | one project only | `python setup.py --project "PATH/TO/MY-PROJECT"` |
| Copilot, Cursor, Codex or another assistant | one project | `python setup.py --agents-md "PATH/TO/MY-PROJECT"` |

Not sure? Add `--dry-run` first to see what it would do without changing anything.
Put the path in quotes if it has spaces. Example on Windows:
`python setup.py --project "C:/Users/me/Documents/my-app"`.

**5. Restart.** Close and reopen VS Code, or start a new chat. Skills load when a session starts.

**6. Check that it worked.** Open your project and ask your assistant:

> Which Aaron Intelligence skills do you have?

It should name `aaeyron-start` and the other skills. With Claude Code you can also type
`/` in the chat to see them in the list.

**7. Use it.** Just say what you want in one prompt, for example
*"Continue building this app. Check what works first."* See [How to use it](#how-to-use-it).

**Later:**

| To... | Run, from the `Aaron-Intelligence` folder |
|---|---|
| Update to the newest version | `git pull`, then the same install command from step 4 |
| Remove it | `python setup.py --uninstall` (add `--project "PATH"` if you used it) |
| Use the research skills | connect scite too: see [Connect scite](plugins/aaeyron-research/skills/literature-review/references/rrl-guide.md#connect-scite) |

### The quick way: one command for everything

You need [Python](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads).

```
git clone https://github.com/Aaeyron/Aaron-Intelligence
cd Aaron-Intelligence
python setup.py
```

This installs **all 20 skills, the `capstone-researcher` agent, and the external skills**
for all your projects. Then restart your AI assistant.

| If you want to... | Run |
|---|---|
| Install everything for all projects | `python setup.py` |
| Install everything for one project only | `python setup.py --project PATH` |
| Use Copilot, Cursor, Codex or another assistant that reads `AGENTS.md` | `python setup.py --agents-md PATH` |
| Install only my skills and the agent, not the external skills | `python setup.py --skip-external` |
| Install only the external skills your project needs | `python setup.py --profile web security` |
| See what it would do first | `python setup.py --dry-run` |
| Update to the newest version | `git pull`, then run the same command again |
| Remove what it installed | `python setup.py --uninstall` (add `--project PATH` if you used it) |

Good to know:
- It only replaces or removes folders it created itself (each has a `.aaron-intelligence`
  marker file). If you already have a different skill with the same name, it skips it
  and tells you.
- `--agents-md PATH` copies the skills into `PATH/.aaron-intelligence/` and adds an
  Aaron Intelligence section to `PATH/AGENTS.md`, keeping anything already in that file.
  Running it again updates that section instead of adding a second one.
- Use **either** this script **or** the Claude Code plugins below, not both, so the
  skills are not loaded twice.
- The scite connection for the research skills is set up separately (see
  [Connect scite](#research-and-capstone-papers-with-scite)).

### The plugin way (Claude Code only)

#### 1. Install the brain (my skills)

In Claude Code, type:

```
/plugin marketplace add Aaeyron/Aaron-Intelligence
/plugin install aaeyron-core@aaron-intelligence
/plugin install aaeyron-llm@aaron-intelligence
/plugin install aaeyron-strategy@aaron-intelligence
/plugin install aaeyron-behavior@aaron-intelligence
/plugin install aaeyron-mobile@aaron-intelligence
/plugin install aaeyron-research@aaron-intelligence
```

Using a different AI coding assistant? Run `npx skills add Aaeyron/Aaron-Intelligence`.

#### 2. Install the hands (external skills)

You need [Python](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads).

```
git clone https://github.com/Aaeyron/Aaron-Intelligence
cd Aaron-Intelligence
python external-skills/install.py                 # install for all your projects
python external-skills/install.py --project PATH  # install for one project only
```

#### 3. Restart your AI coding assistant

It loads new skills when it starts.

> Don't also install whole skill bundles such as the full superpowers plugin. They have
> their own "starting point" skill that would compete with `aaeyron-start`. Install only
> the skills listed above.

### Install only what your project needs

Skills are grouped into **profiles**. `core` is always included.

| Profile | Install it when |
|---|---|
| `core` | always: planning, small steps, tests, debugging, security review, launch |
| `web` | you're building a web app |
| `mobile` | you're building a mobile app with Expo |
| `flutter` | you're building a mobile app with Flutter |
| `research` | you're writing an RRL, a capstone or a thesis |
| `ml` | your AI level is L5 or L6 (fine-tuning or training a model) |
| `security` | you handle sensitive data, or a team runs the app in production |
| `authoring` | you're writing skills yourself |

```
python external-skills/install.py --list-profiles                        # see all profiles
python external-skills/install.py --profile web security --project .     # web app with sensitive data
python external-skills/install.py --profile mobile ml --project .        # Expo app that trains a model
python external-skills/install.py --profile flutter research --project .  # Flutter capstone project
python external-skills/install.py --skip-optional                        # skip Expo, Flutter, research, extra security and model training
```

With no `--profile`, everything is installed.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## Use only the parts you want

You don't have to adopt the whole workflow. Each skill also works on its own: the
assistant loads it whenever your request matches what the skill is for.

**Pick by need:**

| If you only want... | Take this |
|---|---|
| The full guided workflow | `aaeyron-core` plus the external skills ([How to install](#how-to-install)) |
| A check that stops over-complicated designs | [`scope-guard`](plugins/aaeyron-core/skills/scope-guard/SKILL.md) |
| Help deciding how much AI to use | [`ai-ladder`](plugins/aaeyron-core/skills/ai-ladder/SKILL.md) |
| A launch checklist | [`ship-check`](plugins/aaeyron-core/skills/ship-check/SKILL.md) |
| Continue a half-built app safely | [`resume-build`](plugins/aaeyron-core/skills/resume-build/SKILL.md) |
| Safety and quality tests for an AI feature | the `aaeyron-llm` plugin ([`llm-feature-safety`](plugins/aaeyron-llm/skills/llm-feature-safety/SKILL.md), [`llm-eval`](plugins/aaeyron-llm/skills/llm-eval/SKILL.md)) |
| Quality and planning checks: worth building, deadline, budget, running cost, reliability, privacy | the `aaeyron-strategy` plugin |
| Clean, consistent UI/UX design and a design check | [`ui-ux-design`](plugins/aaeyron-behavior/skills/ui-ux-design/SKILL.md) (in the `aaeyron-behavior` plugin) |
| Research, an RRL or a capstone paper | the `aaeyron-research` plugin (plus scite) |
| User personas and analytics | the `aaeyron-behavior` plugin |
| Flutter guidance | the `aaeyron-mobile` plugin |

**Three ways to add them:**

1. **One plugin (Claude Code):** run `/plugin marketplace add Aaeyron/Aaron-Intelligence`,
   then only the `/plugin install ...` lines you want.
2. **One skill (any assistant that supports skills):** copy that skill's whole folder,
   for example `plugins/aaeyron-core/skills/scope-guard/`, into
   - `.claude/skills/` inside your project (this project only), or
   - `~/.claude/skills/` in your home folder (all your projects).

   Copy the whole folder, not just `SKILL.md`. Some skills keep extra files in
   `references/` or `assets/`.
3. **Assistants that can't load skills** (for example Cursor, Codex or GitHub Copilot):
   copy [AGENTS.md](AGENTS.md) and the `plugins/` folder into your project's main folder.
   `AGENTS.md` tells the assistant which `SKILL.md` to read for each kind of job.

**Only some external skills:** `python external-skills/install.py --only grill-me systematic-debugging`

**Good to know:**

- Without `aaeyron-start`, nothing runs the steps in order for you. Each skill still runs
  when your request matches it, or you can ask for it by name ("run scope-guard on this plan").
- If `aaeyron-start` needs an external skill you haven't installed, it follows a short
  built-in version of that step and tells you the one command that installs the full skill.
- If you already use another "starting point" skill (one that says it must run first on
  every request), keep only one. Two of them will fight over every request.
- Several skills read and write `DECISIONS.md` in your project. You can start one by
  copying the [template](plugins/aaeyron-core/skills/aaeyron-start/assets/DECISIONS.md),
  or let `aaeyron-start` create it.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## Prompt examples (PDF)

Not sure what to type after installing? Download the examples guide:

**[Download: Aaron Intelligence Prompt Examples (PDF)](docs/Aaron-Intelligence-Prompt-Examples.pdf)**

It lists ready-to-use prompts for every skill, with what you get back. For example:

| Type this | What you get |
|---|---|
| `/ui-ux-design build me the navbar part` | A navbar that uses your design tokens, with an active state, a mobile menu and keyboard focus, laid out for phone, tablet and desktop. |
| `/resume-build continue building this app, check what works first` | A `PROGRESS.md` file and one next step to approve. |
| `/ship-check are we ready to launch on Friday?` | GO or NO-GO, with what blocks it. |
| `/capstone-paper write Chapter 3 based on our system` | Methods that match the system you really built. |
| `/privacy-check make a consent form for our survey` | An informed consent form, with guardian consent for minors. |

Inside the PDF:

1. How to use a skill (plain words, `/skill-name`, or `/plugin:skill-name`)
2. Start, build and continue
3. Plan and quality checks (worth it, can we build it, cost, reliability, privacy)
4. Design and users
5. AI features
6. Mobile apps
7. Research and capstone papers
8. Open source helpers you can also call
9. Many jobs in one prompt
10. Tips for better results

The Contents page in the PDF is clickable. To change the examples, edit
[`docs/build_examples_pdf.py`](docs/build_examples_pdf.py) and run
`python docs/build_examples_pdf.py` (needs `pip install reportlab`).

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## How to use it

Just describe what you want in plain words. **No `/` command is needed.** `aaeyron-start`
starts on its own for any request it covers: building, continuing, designing, reviewing,
securing, speeding up, launching or research. It matches your everyday words ("make the
navbar look nicer", "my app is laggy", "where did we leave off?") to the skills each
job needs.

If a skill it needs isn't installed, it still does the job with every check and tells
you the one command to install it. If no skill covers your job yet, it does the job
carefully and tells you, so a skill for it can be added later. For example:

> Build a canteen pre-order app where students can order ahead and get AI menu suggestions.

You can also start it directly:

```
/aaeyron-core:aaeyron-start build a canteen pre-order app with AI menu suggestions
```

What you'll see:

1. A short **Classification**: product type, AI level, data type, users and job size.
2. A few questions, only if the answers would change the plan.
3. A plan to approve before any code is written.
4. A `DECISIONS.md` file in your project with every decision and a log of each check
   that has passed.
5. The building, one tested piece at a time.
6. A final GO or NO-GO from `ship-check`.

**One prompt can hold many jobs.** For example:

> Finish my booking app, make it load faster, check it's secure, then write Chapter 4 of our capstone about it.

`aaeyron-start` splits this into four jobs and runs the right skills for each, one at a
time: `resume-build`, then `performance-optimization`, then `security-and-hardening`
and `ship-check`, then `capstone-paper` with `statistical-analysis`. The full list of
which prompt goes to which skills is in
[One prompt, many jobs](plugins/aaeyron-core/skills/aaeyron-start/references/skill-map.md#one-prompt-many-jobs).

To continue a project that is already started, just say:

> Continue building this app. Check what works first.

You'll get a `PROGRESS.md` file, a short status with the results of each check, and one
next step to approve.

For research or a capstone paper, just ask:

> Make the RRL for our capstone about an AI study planner app for senior high school students.

or use the agent directly: *"Use the capstone-researcher agent to write our Chapter 3."*

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## Keeping it fast and cheap (token budget)

AI assistants are billed by **tokens**, roughly the amount of text they read and write.
Aaron Intelligence keeps that low **without ever skipping a check**:

- A skill is loaded only when its step comes up. A tiny fix loads nothing extra.
- Extra detail (in each skill's `references/` folder) is read only when needed.
- `DECISIONS.md` acts as the project's memory, so the assistant doesn't have to work out
  the same things again.
- Every check reports a short result. That result is the proof the check actually ran.
- A **Gate log** in `DECISIONS.md` lists every check that has passed. Before calling the
  work done, the assistant compares it with the plan and runs any check it missed.
- `scripts/validate.py` makes sure no skill grows too long.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## What's in this repo

```
Aaron-Intelligence/
├── .claude-plugin/marketplace.json   Plugin catalog: what /plugin marketplace add reads
├── plugins/                          The brain: my own skills
│   └── aaeyron-<area>/               One installable plugin per area (core, strategy, llm, behavior, mobile, research)
│       ├── .claude-plugin/plugin.json    Plugin name, version, description
│       ├── agents/                       Ready-made helper agents (research plugin)
│       └── skills/<skill-name>/          One skill
│           ├── SKILL.md                  The instructions the assistant reads
│           ├── evals/evals.json          Test requests and the expected behavior
│           ├── references/               Extra detail, read only when needed
│           └── assets/                   Files the skill copies into your project
├── external-skills/                  The hands: skills from other trusted authors
│   ├── skills.json                   Which skills, from which repo, exact version, profile
│   └── install.py                    Downloads and installs them
├── setup.py                          One command to install everything (see How to install)
├── docs/                             Prompt examples PDF and the script that builds it
├── scripts/validate.py               Checks every skill follows the rules (runs on every push)
├── .github/workflows/validate.yml    Runs the checks automatically on GitHub
├── AGENTS.md                         Guide for AI assistants that can't load skills on their own
├── CREDITS.md                        Authors and licenses of the external skills
└── LICENSE                           MIT license
```

Names inside `plugins/` follow the official Claude Code plugin and Agent Skills format,
so they can't be renamed freely: each skill's folder name must match its `name:`.

<sub>[Back to top](#aaron-intelligence-ai)</sub>

---

## License

MIT for everything in this repo. The external skills keep their own licenses. This repo
only installs them and does not copy them.
