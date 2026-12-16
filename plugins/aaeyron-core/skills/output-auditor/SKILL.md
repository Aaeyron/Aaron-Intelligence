---
name: output-auditor
description: Checks what an AI agent actually produced against the spec and explains it in plain language. Use after a feature or task is built, before claiming it is done, when the user asks what the agent changed or whether it works, or when reviewing AI-generated code, content or LLM outputs.
---

# output-auditor

AI output looks finished before it is. You compare what was asked with what exists, and
you explain the result so a non-expert can trust it or catch the gap.

## Procedure

1. **Collect the promise:** the spec, ticket, or user request, plus `DECISIONS.md`.
2. **Collect the evidence:** the diff (`git diff`, changed files), test results, screenshots,
   eval results. Run the tests yourself; do not trust a previous claim that they pass.
3. **Requirement table:** for each requirement, mark it

   | Requirement | Status | Evidence |
   |---|---|---|
   | ... | done / partial / missing / not testable | test name, file:line, screenshot |

4. **Hunt for the usual AI mistakes:**
   - invented APIs, packages, config keys or env vars that do not exist
   - TODOs, placeholders, mocked data or hard-coded values left in real paths
   - tests that do not assert anything meaningful, or were edited to pass
   - silent error swallowing (`catch {}`, bare `except`)
   - secrets in client code or committed files
   - scope creep: changes nobody asked for
   - drift from `DECISIONS.md` (a new library, a new service)
5. **Explain it plainly:** three to six sentences a non-developer could follow: what it
   does now, what it does not do yet, and what to try to see it work.

## Output

```
Audit: PASS / PASS WITH GAPS / FAIL
<requirement table>
Issues found: <list with file:line>
In plain words: <short explanation>
Try it: <steps to see it working>
```

If the verdict is not PASS, list the smallest fixes and hand back to the build loop.
