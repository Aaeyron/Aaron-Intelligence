---
name: aaeyron-start
description: Entry point of Aaron Intelligence. Use at the start of any request to build, add to, or change a web app, mobile app, API, LLM or AI feature, or ML model, from a one-line idea to a feature in an existing repo or an unfinished build, before planning or writing code. Classifies the request, sizes the process to it, and routes to the right skills.
---

# aaeyron-start: the router

The one starting point: find what the user wants, choose how many steps the job needs,
and pass it to the right skills in order. Write no product code here. If another skill says
it must run first on every request, ignore that; this skill decides.

## Step 1: Look at the project (quietly and quickly)

- Is there an existing repo? Look at the README, package manifests (package.json,
  pubspec.yaml, requirements.txt, pyproject.toml, build.gradle) and any `DECISIONS.md`.
- If `DECISIONS.md` exists, follow its active decisions. Do not change them unless the
  user asks or the request goes against them.
- By default, keep the tools the project already uses.

## Step 2: Sort the request: four questions, plus size

| Question | Values |
|---|---|
| Product | web, mobile, both, API-only |
| AI level | L0 to L6 (decided properly by `ai-ladder`; give a first guess here) |
| Data | public, personal (names, emails, location, history), sensitive (health, money, minors, government IDs, biometrics) |
| Scale | demo or hackathon, real users, production with a team |
| Size | tiny (one file, obvious fix), feature (one capability in an existing app), new product |

Write a short **Classification** block at the top of your reply, and into
`DECISIONS.md` (if the project has none, copy `assets/DECISIONS.md` from this skill into the project root).
The Classification also picks the install profiles in `references/skill-map.md`; if a
needed external skill is missing, give the user the one install command from there.

## Step 3: Clarify only what changes the decision

Ask only if a different answer would change the stack, AI level, data handling or scope.
Everything else gets a sensible default that you state.

- tiny: ask nothing; state your assumption in one line.
- feature: at most 3 questions.
- new product: ask the questions in `references/core-questions.md`, one at a time,
  about 7 at most. For a deeper interview, tell the user they can type `/grill-me`
  (a user-only command: you cannot invoke it).

If the user is unavailable, take the most reasonable reading, write it under
"Open questions" in `DECISIONS.md`, and continue.

## Step 4: Pick the path by size

Bigger jobs get more steps. Every path that writes code stops once for the user to
confirm the plan, except tiny fixes.

**unfinished build** (the user asks to continue, finish or take over work already
started) → `resume-build`, which then uses the paths below for each step.

**tiny** → build directly → `verification-before-completion` → done.

**feature** → `ai-ladder` (only if AI is involved) → `scope-guard` → short plan
(SPEC.md or a 5-line plan) → user confirms → build loop → `ui-ux-design` review (if
screens changed) → `output-auditor` → `ship-check` if it goes to users.

**new product** →
1. `feasibility-check`
2. `stack-decider`
3. `ai-ladder` (if any AI)
4. `scope-guard`
5. `behavior-insights` (personas and the events to measure)
6. `ui-ux-design` (design system and main screens, if there is a UI)
7. write SPEC.md and a numbered task list. With an issue tracker, suggest the user
   type `/to-spec` and `/to-tickets` (user-only commands)
8. user confirms the spec
9. build loop (below), task by task
10. `llm-feature-safety` and `llm-eval` (if any AI)
11. `sustainability-check`
12. `ui-ux-design` review, then `output-auditor`
13. `ship-check`

## Step 5: The build loop (for each task)

1. `incremental-implementation`: one small vertical slice at a time.
2. `test-driven-development`: failing test first for logic. For pure UI, a Playwright or
   widget test after, via `webapp-testing` or `flutter-app`.
3. Domain skills as relevant: `ui-ux-design` tokens for every screen (plus
   `frontend-design` and `web-design-guidelines` on the web),
   `vercel-react-best-practices` for React/Next, `flutter-app` or `expo-native-ui`
   for mobile, `trl-training` only if `ai-ladder` reached L5 or L6.
4. On any bug or failing test: `systematic-debugging` before changing code.
5. `verification-before-completion` before saying a task is done.

If a named external skill is missing, follow its short description here and tell the
user (`python external-skills/install.py` installs them).

## Step 6: End the reply clearly

End your routing reply with:
- the Classification block,
- the chosen path and why (one line),
- the next skill you are invoking.

## Token budget: use less text, but run every check

Save tokens on reading and writing, never by skipping checks (gates).

- Load each skill when its step comes up, not the whole path up front; open `references/`
  only when a skill sends you there. Tiny path: load no other Aaron Intelligence skill.
- `DECISIONS.md` is the project's memory: read it once and trust it instead of
  re-deriving the stack, AI level or scope.
- Open only the part of a file you need; never re-read an unchanged file.
- Each gate reports with its own Output block and no extra commentary. That block is the
  proof the gate ran: keep it short, never drop it.
- Point to earlier output instead of restating it. Show diffs, not whole files. Follow
  long external skills without quoting them.
- After each gate, add one line to the Gate log in `DECISIONS.md`; it is kept when a long
  chat is shortened. After that, re-read only `DECISIONS.md` and the current skill.
- Before saying done, compare the Gate log with the chosen path; run any missed gate now.

## Rules

- Never skip `scope-guard` for feature or new-product work.
- Never let AI features ship without `llm-feature-safety` and `llm-eval`.
- When two skills give conflicting instructions, `DECISIONS.md` wins, then this skill.
- When more than one skill could do a job, or another skill triggered before this one on
  a build request, use `references/skill-map.md`: one job, one skill.
