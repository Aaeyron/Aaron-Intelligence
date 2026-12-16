# Skill map: one skill per job

Open this when more than one skill could fit a job, or when another skill triggered before
`aaeyron-start` on a build or change request. One job, one skill. Anything in the "Not"
column overlaps: do not load it for that job unless the user names it.

## Order of authority

1. `DECISIONS.md`
2. `aaeyron-start` (the only router)
3. the Aaron Intelligence gate for the current step
4. the upstream skill chosen below for that step

If an upstream skill triggered first on a build or change request (for example
`test-driven-development`, which claims "any feature"), go through `aaeyron-start` first,
then use that skill at its step. A tiny request may go straight to the skill it needs.

## Brain: Aaron Intelligence (decide and check)

| Job | Skill | When |
|---|---|---|
| Route, size the process | `aaeyron-start` | every build or change request |
| Can it be built, by when | `feasibility-check` | new product, deadline questions |
| Stack and architecture | `stack-decider` | new product, new infrastructure |
| How much AI | `ai-ladder` | any AI, LLM or ML |
| Block over-engineering | `scope-guard` | every plan for a feature or product |
| Users and what to measure | `behavior-insights` | new product, analytics, user reactions |
| LLM feature safety | `llm-feature-safety` | any LLM feature, before it ships |
| AI quality | `llm-eval` | any AI feature; before climbing the ladder |
| Running cost, upkeep | `sustainability-check` | before launch, paid services, AI costs |
| Did we build what was asked | `output-auditor` | end of a feature or product |
| Go / no-go | `ship-check` | before deploy, launch or demo |
| Flutter app | `flutter-app` | the project uses Flutter |

## Hands: upstream skills (do the work)

| Job | Use | Not | Profile |
|---|---|---|---|
| Clarify a new product | core questions in this skill; the user may type `/grill-me` | other brainstorm or interview skills | core |
| Spec and tasks | SPEC.md and a task list; the user may type `/to-spec`, `/to-tickets` for an issue tracker | other spec or PRD skills | core |
| Small slices | `incremental-implementation` | other planning or chunking skills | core |
| Test first | `test-driven-development` (logic) | other TDD skills | core |
| Bugs, failing tests | `systematic-debugging` | guess-and-fix | core |
| Task is done | `verification-before-completion` | | core |
| Security of a change | `differential-review` | Claude Code `/security-review`, unless the user asks | core |
| Launch details | `shipping-and-launch`, under `ship-check` | other launch checklists | core |
| UI direction | `frontend-design` | other design-taste skills | web |
| UI and accessibility audit | `web-design-guidelines` | other UX or a11y audit skills | web |
| React / Next.js | `vercel-react-best-practices` | other React style guides | web |
| Browser tests | `webapp-testing` | other Playwright or browser skills | web |
| Expo / React Native UI | `expo-native-ui`, only in an existing Expo app | `flutter-app` (never both) | mobile |
| Unfamiliar code before review | `audit-context-building`, then `differential-review` | | security |
| Fine-tune or train | `trl-training`, only at L5-L6 after `ai-ladder` | any training before an eval says so | ml |
| Write or test a skill | `skill-creator` (two installed copies are the same skill: use one) | | authoring |

## Overlaps that are not conflicts

- `incremental-implementation` and `test-driven-development` both say "any feature":
  cut the slice first, then write the test first inside it.
- `verification-before-completion`, `output-auditor` and `ship-check` check at different
  sizes: one task, one feature, one release.
- `ship-check` decides GO / NO-GO; `shipping-and-launch` supplies detail for its
  rollout, monitoring and rollback items.
- `feasibility-check` asks whether it can be built in time; `sustainability-check` asks
  whether it can be paid for and kept running.

## Install only what the project needs

Pick profiles from the Classification. `core` is always included.

| Classification | Profile |
|---|---|
| product is web or both | web |
| product is mobile with Expo | mobile (Flutter needs none) |
| AI level L5 or L6 | ml |
| data is sensitive, or scale is production with a team | security |
| working on skills | authoring |

AI levels L1 to L4 need no extra upstream skill: `ai-ladder`, `llm-feature-safety` and
`llm-eval` cover them. If a needed skill is missing, suggest:

```
python external-skills/install.py --profile web security --project .
```
