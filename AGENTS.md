# AGENTS.md: guide for AI assistants that can't load skills

For AI assistants that do not load skills on their own. Read the matching SKILL.md before
doing the job.

For any request (build, continue, design, review, secure, speed up, launch or research),
start with `plugins/aaeyron-core/skills/aaeyron-start/SKILL.md` and follow its steps. One
prompt can hold several jobs: its Step 0 splits them and the skill map routes each one. Read each other skill only when its step comes up, and follow the "Token budget" section of
`aaeyron-start`. When two skills could do the same job, use
`plugins/aaeyron-core/skills/aaeyron-start/references/skill-map.md`.

| Skill | Path | Use when |
|---|---|---|
| aaeyron-start | plugins/aaeyron-core/skills/aaeyron-start/SKILL.md | any request (always first) |
| resume-build | plugins/aaeyron-core/skills/resume-build/SKILL.md | continuing, finishing or taking over a project that is already partly built |
| stack-decider | plugins/aaeyron-core/skills/stack-decider/SKILL.md | choosing frameworks, database, hosting, architecture |
| ai-ladder | plugins/aaeyron-core/skills/ai-ladder/SKILL.md | adding any AI, LLM or ML |
| scope-guard | plugins/aaeyron-core/skills/scope-guard/SKILL.md | before approving a plan; when adding infrastructure |
| output-auditor | plugins/aaeyron-core/skills/output-auditor/SKILL.md | after building, before claiming done |
| ship-check | plugins/aaeyron-core/skills/ship-check/SKILL.md | before deploy, launch or demo |
| viability-check | plugins/aaeyron-strategy/skills/viability-check/SKILL.md | is the idea worth building: demand, competitors |
| feasibility-check | plugins/aaeyron-strategy/skills/feasibility-check/SKILL.md | new product, deadline questions |
| sustainability-check | plugins/aaeyron-strategy/skills/sustainability-check/SKILL.md | running cost, maintainability, footprint |
| reliability-check | plugins/aaeyron-strategy/skills/reliability-check/SKILL.md | errors, backups, offline, growth, moving hosts |
| privacy-check | plugins/aaeyron-strategy/skills/privacy-check/SKILL.md | personal data, consent, Data Privacy Act (RA 10173) |
| llm-feature-safety | plugins/aaeyron-llm/skills/llm-feature-safety/SKILL.md | designing or reviewing an LLM feature |
| llm-eval | plugins/aaeyron-llm/skills/llm-eval/SKILL.md | measuring AI quality, before shipping AI |
| behavior-insights | plugins/aaeyron-behavior/skills/behavior-insights/SKILL.md | personas, analytics, user reactions |
| ui-ux-design | plugins/aaeyron-behavior/skills/ui-ux-design/SKILL.md | designing screens, colors, fonts, design system; reviewing UI/UX and consistency |
| flutter-app | plugins/aaeyron-mobile/skills/flutter-app/SKILL.md | Flutter apps |
| literature-review | plugins/aaeyron-research/skills/literature-review/SKILL.md | research papers, RRL, checked citations (based on scite) |
| capstone-paper | plugins/aaeyron-research/skills/capstone-paper/SKILL.md | BSIT capstone or thesis: title proposal, Chapters 1 to 5, defense |
| plain-writing | plugins/aaeyron-research/skills/plain-writing/SKILL.md | wording of any research text; run its checker script |

For capstone work you can also act as `plugins/aaeyron-research/agents/capstone-researcher.md`:
read it and follow its steps.

## Working on this repo itself

- Token budget: SKILL.md under 1000 words (hard max 1500), description under 400 chars,
  since descriptions load in every session. Put detail used only in some cases in
  `references/`. The validator enforces this.
- Save tokens by using fewer words, never by skipping checks: a skill's Output block is the
  required proof that it ran.
- `name` must match the folder name; descriptions say what the skill does and when to use it.
- Every skill needs `evals/evals.json` with at least 3 cases.
- Run `python scripts/validate.py` before committing.
- Never copy external skill text into this repo; add it to `external-skills/skills.json`
  with a `profile`, and add it to `aaeyron-start/references/skill-map.md` (the validator checks).
