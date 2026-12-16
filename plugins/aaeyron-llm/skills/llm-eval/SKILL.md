---
name: llm-eval
description: Builds and runs a small evaluation set for an LLM or ML feature so quality is measured, not guessed. Use before shipping any AI feature, when changing a prompt, model or retrieval setup, when deciding whether to climb the AI ladder, or when the user asks if the AI is good enough or accurate.
---

# llm-eval

An AI feature without an eval is a demo. The eval is also the evidence `ai-ladder` and
`scope-guard` need before anything gets more complex.

## Build the eval set

1. Collect **10 to 30 real or realistic inputs**. Mix:
   - typical cases (most of them),
   - edge cases (empty, very long, other language, Taglish, typos),
   - adversarial cases (prompt injection, off-topic, requests the feature must refuse),
   - cases where the right answer is "I don't know" or "not in our data".
2. For each, write the **expected output** or the **criteria** a good answer meets.
3. Save as `evals/<feature>.jsonl` in the project, one case per line:
   `{"id": "...", "input": ..., "expected": ..., "criteria": ["..."], "tags": ["edge"]}`

## Choose how to score

| Output type | Scoring |
|---|---|
| Label, number, JSON fields | exact or tolerance match in code |
| Free text with known facts | code checks for required facts plus a rubric |
| Open-ended text | rubric graded by a person, or by a model with a written rubric, spot-checked by a person |
| Retrieval (RAG) | did the right source appear in the top results? Is the answer supported by it? |

Set the **pass threshold** before running (for example 90% of typical cases and 100% of
adversarial refusals).

## Run it

Write a small script (`evals/run_eval.py` or `.ts`) that runs every case through the real
feature code path, scores it, and prints a table plus the overall pass rate. Store each
run's results with the prompt version and model name so runs can be compared.

## Use the result

- Pass → record the score in `DECISIONS.md`; `ship-check` can proceed.
- Fail → look at the failing cases. Fix in this order: prompt and examples, then input
  data, then retrieval, then a bigger model. Only after these fail, propose climbing the
  ladder, with the failing cases as evidence.
- Every bug report from real users becomes a new eval case.

## Output

```
Eval: <feature>, <n> cases, pass rate <x>% (threshold <y>%) -> PASS/FAIL
Failures by tag: <counts>
Worst cases: <ids with one-line reason>
Next fix: <the smallest change to try>
```
