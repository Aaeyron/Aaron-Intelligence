---
name: stack-decider
description: Chooses the safest, simplest tech stack for a new web app, mobile app, API or AI-powered product, or for a major addition to an existing one. Use when aaeyron-start routes here, or when the user asks which framework, database, hosting or architecture to use. Records the choice in DECISIONS.md.
---

# stack-decider

Pick boring, proven, and familiar. A stack the builder already knows beats a better stack
they must learn, unless a requirement forces otherwise.

## Order of preference

1. Whatever the existing repo already uses.
2. The defaults table below.
3. Something else, only with a written reason in `DECISIONS.md`.

## Defaults

| Need | Default | Switch only if |
|---|---|---|
| Web app (full stack) | Next.js (App Router) + TypeScript | heavy Python domain logic or Django admin is a real win → Django |
| Backend data + auth | Supabase: Postgres, Auth, Row Level Security, Storage | data must stay on-premise or in a specific region → self-hosted Postgres |
| Hosting | Vercel for Next.js; Supabase for data | long-running jobs or GPUs → a container host for that one service |
| Mobile | Flutter | team only knows React → Expo (React Native) |
| Mobile + web from one team | Next.js web + Flutter mobile sharing the same Supabase backend | — |
| API-only service | Next.js route handlers if a web app exists; otherwise FastAPI | — |
| Vector search | pgvector inside the same Postgres | millions of vectors with measured slow queries |
| LLM | managed LLM API behind a server-side route | legal or offline requirement → local model |
| Custom ML model | one small Python service (FastAPI) the app calls | — |
| Background jobs | Supabase cron / Vercel cron / a jobs table | measured volume needs a queue |
| Payments | a hosted checkout (Stripe, PayMongo for PH) | — |
| Styling | Tailwind + one component library | an existing design system |
| Testing | Vitest or Jest, Playwright for e2e; pytest; flutter_test | — |

## Architecture defaults

- **Monolith first.** One deployable app plus managed services. Split only on measured pain.
- **One database.** Use schemas or tables, not more databases.
- **Server owns secrets.** API keys and LLM calls never run in the browser or mobile app.
- **Row Level Security on** for every Supabase table that holds user data.
- **Migrations in the repo** from day one.

## Output

Write one `DECISIONS.md` entry per real choice (not per default that nobody questioned):
chosen, simpler option rejected, why, evidence, revisit when. Then show the user a compact
stack table and continue to `ai-ladder` or `scope-guard`.

## Red flags to push back on

- Choosing a stack to learn it, on a deadline. Say so plainly and offer it as a later
  rewrite of one small part.
- Two frameworks doing the same job (Express plus Next.js API routes, REST plus GraphQL).
- A separate backend service that only proxies the database.
