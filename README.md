# Aaron Intelligence AI

**Aaeyron's Skills: take a one-line idea to a ship-ready web, mobile or AI app.** Give it a basic prompt ("build a booking
app", "add an AI chatbot to my portal") and it takes the work end to end: it understands the
request, picks the safest stack, decides how much AI is really needed, blocks
over-engineering, routes to the best existing skills to build it, and checks the result
before it ships.

By [Aaron Seth Nagtalon (Aaeyron)](https://github.com/Aaeyron). Works in Claude Code, and in
any agent that supports the open [Agent Skills](https://agentskills.io) format.

## How it works: Brain + Hands

```
            your prompt
                 │
  ┌──────────────▼───────────────────────────────────────────┐
  │  BRAIN (this repo)                                       │
  │  aaeyron-start → stack-decider → ai-ladder → scope-guard │
  │  writes DECISIONS.md in your project                     │
  └──────────────┬───────────────────────────────────────────┘
                 │ routes each job to one best-in-class skill
  ┌──────────────▼───────────────────────────────────────────┐
  │  HANDS (installed from upstream, pinned, credited)       │
  │  spec · TDD · debugging · UI · React · e2e · security    │
  └──────────────┬───────────────────────────────────────────┘
                 │
  ┌──────────────▼───────────────────────────────────────────┐
  │  BRAIN AGAIN                                             │
  │  llm-feature-safety · llm-eval · output-auditor · ship-check │
  └──────────────────────────────────────────────────────────┘
```

**Three rules run through everything:**
1. **Lowest AI rung that works.** No AI → one LLM call → RAG → tools → agent → fine-tune → train.
   You climb only when an eval proves the lower rung fails.
2. **Monolith first, one database, boring stack.** Anything bigger needs written evidence.
3. **Every decision is recorded** in `DECISIONS.md` with the simpler option rejected and when to revisit.

## Skills

| Plugin | Skill | What it does |
|---|---|---|
| aaeyron-core | `aaeyron-start` | Router: classifies product, AI level, data, scale and size; picks the path |
| | `stack-decider` | Safe default stack (Next.js + Supabase + Vercel, Flutter, pgvector) |
| | `ai-ladder` | Decides how much AI a feature needs, L0 to L6 |
| | `scope-guard` | Anti-over-engineering gate |
| | `output-auditor` | Checks agent output against the spec, explains it plainly |
| | `ship-check` | Final release gate: GO / NO-GO |
| aaeyron-strategy | `feasibility-check` | Can it be built by these people by this date? Cuts to an MVP |
| | `sustainability-check` | Monthly cost, maintenance load, greener options |
| aaeyron-llm | `llm-feature-safety` | Security and privacy baseline for LLM features |
| | `llm-eval` | Small eval set and pass threshold before any AI ships |
| aaeyron-behavior | `behavior-insights` | Personas, predicted behavior, analytics events |
| aaeyron-mobile | `flutter-app` | Flutter structure, AI-in-app, tests, store release |

The curated upstream skills it routes to are listed in [`upstream/upstream.json`](upstream/upstream.json)
and credited in [CREDITS.md](CREDITS.md).

## Install

**1. The brain (this repo), in Claude Code:**
```
/plugin marketplace add Aaeyron/Aaron-Intelligence-AI
/plugin install aaeyron-core@aaron-intelligence-ai
/plugin install aaeyron-llm@aaron-intelligence-ai
/plugin install aaeyron-strategy@aaron-intelligence-ai
/plugin install aaeyron-behavior@aaron-intelligence-ai
/plugin install aaeyron-mobile@aaron-intelligence-ai
```

Other agents: `npx skills add Aaeyron/Aaron-Intelligence-AI`

**2. The hands (curated upstream skills):**
```
git clone https://github.com/Aaeyron/Aaron-Intelligence-AI
cd Aaron-Intelligence-AI
python upstream/install.py                 # all projects (~/.claude/skills)
python upstream/install.py --project PATH  # one project only
python upstream/install.py --skip-optional # leave out Expo, extra security, ML training
```

Then restart your agent session.

> Do not also install whole upstream bundles such as the full superpowers plugin. Their
> own router skill would compete with `aaeyron-start`. Install only the listed skills.

## One skill per job

`aaeyron-start/references/skill-map.md` lists one skill for each job, the overlapping
skills to ignore, and when each applies. The router opens it only when two skills could
fit a job, or when another skill triggered first. The validator fails if any skill is
missing from the map.

Install only what a project needs. `core` is always included:

```
python upstream/install.py --list-profiles
python upstream/install.py --profile web security --project .   # web app with sensitive data
python upstream/install.py --profile mobile ml --project .       # Expo app that fine-tunes a model
```

Profiles: `web`, `mobile` (Expo), `ml` (AI level L5-L6), `security` (sensitive data or a
team in production), `authoring` (writing skills). With no `--profile`, everything is installed.

## Use

Just describe what you want. `aaeyron-start` triggers on build requests. You can also call
it directly: `/aaeyron-core:aaeyron-start build a canteen pre-order app with AI menu suggestions`.

## Token budget

Aaron Intelligence AI saves tokens on reading and writing, never on checks:

- Skills load only when their step comes up, and `references/` only when needed.
  A tiny fix loads nothing beyond the router.
- `DECISIONS.md` is the project's memory, so the stack and scope are not re-derived.
- Each gate answers with a short Output block, which is the proof that it ran.
- A **Gate log** in `DECISIONS.md` survives context compaction. Before anything is
  called done, the router checks the log against the chosen path and runs any missing gate.
- `scripts/validate.py` enforces size budgets for each SKILL.md and description.

## Develop

```
python scripts/validate.py          # format and repo rules (also runs in CI)
python upstream/install.py --pin    # pin upstream skills to the commits you tested
```

Each skill has `evals/evals.json` with test prompts and expected behavior. Use the
`skill-creator` skill to run them and compare with and without the skill.

## License

MIT for everything in this repo. Upstream skills keep their own licenses; this repo
installs them and does not copy them.
