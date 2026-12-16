---
name: feasibility-check
description: Checks whether a product idea or big feature can realistically be built with the time, people, skills, budget and data available, and cuts it down to a buildable MVP. Use at the start of a new product, hackathon, capstone or client project, or when the user asks if something is possible, realistic or doable by a deadline.
---

# feasibility-check

Answer "can this be built, by these people, by this date, for this money?" honestly, then
shape the idea into something that can.

## Gather (ask only what is missing)

- Deadline and hours per week available
- Who builds it and what they already know
- Budget per month (hosting, APIs, devices)
- Data: does the needed data exist, is it accessible, is it legal to use?
- Hard dependencies: third-party APIs, hardware, approvals, app-store review

## Assess five risks

| Risk | Question | Rate |
|---|---|---|
| Technical | Has anyone built this kind of thing with this stack? Any unknown piece? | low / med / high |
| Data | Do we have the data, in the right shape and amount, with permission? | |
| Time | Does the task list fit the hours, with 30% buffer? | |
| Skill | Does the team know the stack, or is learning on the critical path? | |
| External | API limits, pricing, approvals, app-store review times | |

For every high risk, propose a **spike**: the smallest experiment (an hour to a day) that
proves or kills it. Spikes run first.

## Cut to an MVP

1. List every feature the user mentioned.
2. Mark each: **must** (the product fails without it), **should**, **later**.
3. The MVP is the musts only, plus the smallest version of each must.
4. Estimate the musts in half-days. If they do not fit with buffer, cut again or say plainly
   that the deadline is not realistic and what would make it realistic.

## Output

```
Feasibility: GO / GO WITH CUTS / NOT AS SCOPED
Risks: <table>
Spikes first: <list>
MVP: <musts>
Later: <list>
Estimate: <half-days> vs available <half-days>
```

Record the MVP boundary in `DECISIONS.md`. Hand to `stack-decider`.
