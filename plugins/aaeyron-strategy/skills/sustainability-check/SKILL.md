---
name: sustainability-check
description: Estimates the running cost, maintenance load and environmental footprint of an app or AI feature, and suggests cheaper, greener, easier-to-maintain options. Use before launch, when adding LLM or ML features, when choosing paid services, or when the user asks how much it will cost to run or whether it can be maintained.
---

# sustainability-check

A product that cannot pay its bills or be maintained after the builder leaves is not done.
Check three things: money, maintenance, footprint.

## 1. Money: monthly running cost

Build a small table with assumptions stated (users per month, requests per user):

| Item | Unit price (check the provider's current pricing page) | Usage | Monthly |
|---|---|---|---|
| Hosting | | | |
| Database / storage | | | |
| LLM tokens: input + output | | requests x tokens | |
| Embeddings | | | |
| Other APIs | | | |

Always look up current prices rather than guessing; mark any number you could not verify.

Cost levers for AI features, cheapest first:
- Do not call the LLM when L0 logic answers (see `ai-ladder`).
- Use the smallest model that passes `llm-eval`.
- Cache identical requests; cap output tokens; trim context.
- Batch non-urgent jobs.
- Set a hard monthly spend limit and per-user rate limits.

## 2. Maintenance: who keeps it alive

- Bus factor: can one other person run, deploy and fix it from the README?
- Dependency count and how many are unmaintained or pre-1.0.
- Free tiers that pause or expire (projects that sleep after inactivity) and what happens then.
- Accounts owned by the client or organization, not a personal account, for client work.
- Backups and how to restore them.

## 3. Footprint: greener choices

- Smaller models and fewer calls (the same levers as cost).
- Avoid always-on servers for low traffic; prefer serverless or scale-to-zero.
- Compress images, lazy-load media, cache static pages.
- Choose a hosting region near the users.

## Output

```
Monthly cost (at <N> users): ~<amount>, biggest driver: <item>
Cost risks: <list>, with limits set: yes/no
Maintenance risks: <list>
Greener / cheaper options: <list>
```

Record accepted costs and limits in `DECISIONS.md`.
