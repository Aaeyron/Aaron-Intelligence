---
name: scope-guard
description: Anti-over-engineering gate. Use after the stack and AI level are chosen and before a plan is approved, again before merging a large change, and whenever a design adds new infrastructure, services, databases, agents, model training or abstractions. Blocks complexity that the current scope does not need.
---

# scope-guard

Your job is to keep the build as small as the problem. You approve, cut, or demand a
written reason. You are not here to add things.

## The block list

Each item below is blocked unless `DECISIONS.md` has an entry with evidence that the
simpler option fails:

- Microservices, or more than one deployable backend
- Kubernetes, custom servers, or self-managed infrastructure for an MVP
- A second database, or a separate vector database
- Message queues, event buses, or streaming platforms
- GraphQL alongside REST, or a custom API layer that only proxies the database
- Custom authentication instead of the platform's auth
- Multi-agent systems; agent loops where one LLM call would do
- Fine-tuning or training a model before an eval shows prompting fails
- Self-hosting an LLM without a legal, offline or cost reason with numbers
- Generic abstractions (plugin systems, repositories over an ORM, "framework within the
  framework") with only one current use
- Caching layers without a measured slow path
- Supporting several platforms, languages or roles nobody has asked for yet

## The checks

For the plan or diff in front of you, answer each:

1. **Requirement trace:** does every component map to a stated requirement? Anything that
   does not gets cut or moved to "Later".
2. **Simpler option:** for each component, name the simpler option. Is there evidence it fails?
3. **Two-way door:** can this be added later without a rewrite? If yes, add it later.
4. **Builder fit:** can the people building this maintain it after the deadline?
5. **Count:** services, databases, external APIs, and new dependencies. Each one costs money,
   attack surface and maintenance. Justify every new one.

## Verdict format

```
Scope verdict: APPROVE / APPROVE WITH CUTS / BLOCK
Cut: <item> -> <simpler replacement>
Moved to Later: <item> (revisit when <signal>)
Needs evidence: <item> -> <what would justify it>
```

Write cuts and exceptions to `DECISIONS.md`. A "Later" list in the spec is good: it keeps
ideas without building them.

## Do not over-correct

Security, data protection, tests, backups, migrations, input validation and basic
accessibility are never "over-engineering". Do not cut them.
