# AGENTS.md: AaeyronSkills fallback

For agents that do not load Agent Skills automatically. Read the matching SKILL.md before
acting.

For any request to build or change an app, API, AI feature or ML model, start with
`plugins/aaeyron-core/skills/aaeyron-start/SKILL.md` and follow its routing.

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

- Keep each SKILL.md under 500 lines; put detail in `references/`.
- `name` must match the folder name; descriptions say what the skill does and when to use it.
- Every skill needs `evals/evals.json` with at least 3 cases.
- Run `python scripts/validate.py` before committing.
- Never copy upstream skill text into this repo; add it to `upstream/upstream.json`.
