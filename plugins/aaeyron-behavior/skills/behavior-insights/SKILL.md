---
name: behavior-insights
description: Works out who will use the product and how they will really behave, including with AI features, then defines what to measure. Use when planning a new product or feature, designing onboarding or AI interactions, adding analytics, reading user feedback, or when the user asks how users will react, use, or misuse something.
---

# behavior-insights

Products fail when they are built for an imagined user. Ground the plan in real people,
predict the behavior that matters, and decide how you will find out if you were right.

## 1. Personas (2 or 3, short)

For each: who they are, the one job they hire the product for, their device and
connection, their skill level with apps and with AI, and what would make them quit.
Base them on what the user told you or on real interviews; mark guesses as guesses.

## 2. Predict behavior

For the main flow, write what each persona will most likely do, including:
- where they hesitate or drop off (sign-up walls, long forms, slow loads),
- how they treat AI output: over-trust it, ignore it, or try to break it,
- what they type into an AI box (short, vague, in Taglish or another mix, with typos),
- misuse and abuse paths (spam, scraping, jailbreaks, fake accounts).

Feed AI-specific predictions to `llm-eval` as test cases and to `llm-feature-safety`.

## 3. Design responses

For each risky behavior, one small design response: a default, a hint, an example
prompt, a confirmation step, an undo, a "was this helpful?" control.

## 4. Measure

Define 5 to 10 analytics events, no more:

| Event | When it fires | Properties | Question it answers |
|---|---|---|---|
| signup_completed | account created | method | Does onboarding work? |
| ai_suggestion_shown | AI output rendered | feature, latency_ms | Is AI used? |
| ai_suggestion_accepted | user keeps or applies it | feature | Is AI useful? |

Never put personal data in event properties. Pick one **north-star metric** (the number
that rises only when users get real value) and one **guardrail metric** (for example
error or complaint rate).

## 5. Learn

After launch: compare real events with the predictions, read feedback and failed AI
interactions weekly, turn the findings into tasks and new eval cases.

## Output

Personas, behavior predictions with design responses, the event table, the north-star and
guardrail metrics. Save as `docs/behavior.md` in the project.
