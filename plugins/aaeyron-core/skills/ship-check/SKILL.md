---
name: ship-check
description: Final release gate before an app, feature or AI capability goes to real users or a demo. Use when the user says deploy, ship, launch, release, go live, or demo day, or after output-auditor passes on user-facing work.
---

# ship-check

The last gate. Run every check, report honestly, and block on anything that could hurt
users or leak data. Cosmetic issues do not block.

## Blocking checks

1. **Tests:** the full suite passes locally and in CI. Run it now.
2. **Audit:** `output-auditor` verdict is PASS or PASS WITH GAPS with only non-critical gaps.
3. **Secrets:** no keys in the repo or client bundle; `.env` is gitignored; production
   keys differ from development keys.
4. **Data:** Row Level Security (or equivalent) on every user-data table; personal data
   is only collected if the spec needs it.
5. **Security review:** run `differential-review` (Trail of Bits) if installed, else review
   the diff for injection, broken access control, unsafe uploads and open redirects.
6. **AI features:** `llm-feature-safety` checklist complete and the `llm-eval` pass
   threshold met on the latest prompt or model.
7. **Rollback:** you know how to undo this release (previous deploy, migration down, flag).

## Non-blocking checks (report, do not block)

- `web-design-guidelines` or accessibility audit findings
- performance (Lighthouse or equivalent) for key pages
- `sustainability-check` cost estimate reviewed
- analytics events from `behavior-insights` firing
- README has run and deploy steps

If `shipping-and-launch` (addyosmani) is installed, use its launch checklist for the
rollout itself.

## Output

```
Ship verdict: GO / GO WITH NOTES / NO-GO
Blocking: <failed items with how to fix>
Notes: <non-blocking findings>
Rollback: <how>
```

Update `DECISIONS.md` with the release date and anything accepted as a known gap.
