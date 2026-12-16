# AGENTS.md: Aaron Intelligence fallback

For agents that do not load Agent Skills automatically. Read the matching SKILL.md before
acting.

For any request to build or change an app, API, AI feature or ML model, start with
`plugins/aaeyron-core/skills/aaeyron-start/SKILL.md` and follow its routing. Read each other skill only when its step comes up, and follow the "Token budget" section of
`aaeyron-start`. When two skills could do the same job, use
`plugins/aaeyron-core/skills/aaeyron-start/references/skill-map.md`.

| Skill | Path | Use when |
|---|---|---|
| aaeyron-start | plugins/aaeyron-core/skills/aaeyron-start/SKILL.md | any build or change request (always first) |
| stack-decider | plugins/aaeyron-core/skills/stack-decider/SKILL.md | choosing frameworks, database, hosting, architecture |
| ai-ladder | plugins/aaeyron-core/skills/ai-ladder/SKILL.md | adding any AI, LLM or ML |
| scope-guard | plugins/aaeyron-core/skills/scope-guard/SKILL.md | before approving a plan; when adding infrastructure |
| output-auditor | plugins/aaeyron-core/skills/output-auditor/SKILL.md | after building, before claiming done |
| ship-check | plugins/aaeyron-core/skills/ship-check/SKILL.md | before deploy, launch or demo |
| feasibility-check | plugins/aaeyron-strategy/skills/feasibility-check/SKILL.md | new product, deadline questions |
| sustainability-check | plugins/aaeyron-strategy/skills/sustainability-check/SKILL.md | running cost, maintenance, footprint |
| llm-feature-safety | plugins/aaeyron-llm/skills/llm-feature-safety/SKILL.md | designing or reviewing an LLM feature |
| llm-eval | plugins/aaeyron-llm/skills/llm-eval/SKILL.md | measuring AI quality, before shipping AI |
| behavior-insights | plugins/aaeyron-behavior/skills/behavior-insights/SKILL.md | personas, analytics, user reactions |
| flutter-app | plugins/aaeyron-mobile/skills/flutter-app/SKILL.md | Flutter apps |

## Working on this repo itself

- Token budget: SKILL.md under 1000 words (hard max 1500), description under 400 chars,
  since descriptions load in every session. Put detail used only in some cases in
  `references/`. The validator enforces this.
- Save tokens on wording, never on gates: a skill's Output block is required evidence.
- `name` must match the folder name; descriptions say what the skill does and when to use it.
- Every skill needs `evals/evals.json` with at least 3 cases.
- Run `python scripts/validate.py` before committing.
- Never copy upstream skill text into this repo; add it to `external-skills/skills.json`
  with a `profile`, and add it to `aaeyron-start/references/skill-map.md` (the validator checks).
