---
name: ai-ladder
description: Decides how much AI a feature really needs, from no AI to rules, one LLM call, RAG, tool calling, an agent, fine-tuning or a custom-trained ML model. Use whenever a request adds AI, an LLM, a chatbot, recommendations, classification, prediction or machine learning to an app, before designing it.
---

# ai-ladder

Always use the lowest rung that meets the requirement. Climb only with evidence.

## The ladder

| Rung | What it is | Climb to it only when |
|---|---|---|
| L0 | No AI: rules, filters, SQL, search, sorting | always try first |
| L1 | One LLM call with structured (JSON) output | rules cannot handle the language, ambiguity or judgement |
| L2 | RAG: retrieve from your own data, then one LLM call | the answer depends on your data, docs or records |
| L3 | Tool calling: the LLM calls your functions | it must fetch live data or take an action |
| L4 | One agent loop: several tool calls with planning | the steps cannot be known in advance |
| L5 | Fine-tune or distil a small model | evals show L1 to L3 fail, or cost or latency at scale demands it |
| L6 | Train your own ML model | you have labeled data and a measurable target prompting cannot reach |

Multi-agent systems are not a rung. They need a `scope-guard` exception with evidence.

Classic ML (scikit-learn, gradient boosting) often beats an LLM for numeric prediction,
ranking or tabular classification. If the input is a table and the output is a number or
a label, consider a small classic model at L6 before L1. That is "training", but cheap.

## Procedure

1. **State the job in one sentence**: input, output, who sees the output.
2. **Try L0 on paper.** Write the rule or query that would do it. If it covers most cases,
   ship L0 and stop.
3. **Pick the lowest rung** that plausibly works. Write why each lower rung fails.
4. **Define the failure cost.** What happens when the AI is wrong? If wrong output could
   hurt someone, lose money, or act irreversibly, require a human confirmation step.
5. **Define the eval now** (hand to `llm-eval`): 10 to 30 real examples with expected
   outputs and a pass threshold. No eval, no climbing.
6. **Record** the rung in `DECISIONS.md` with the rejected lower rung and the
   "climb when" signal (for example: "climb to L2 if more than 20% of eval answers need
   facts from our catalog").

## Defaults per rung (match stack-decider)

- L1: server-side route, structured output with a schema, validate the JSON, timeout and retry once.
- L2: pgvector in the existing Postgres; chunk by meaning (headings, paragraphs); store source ids; cite them in the answer.
- L3: few tools with narrow inputs; read-only tools first; write tools need confirmation.
- L4: max step count, max cost per run, full trace logged.
- L5 and L6: use `huggingface-llm-trainer` or a classic ML notebook; serve the model from one small Python service.

## Output

A short block for the user:

```
AI level: L1 (one LLM call, JSON output)
Rejected: L0 because <reason>
Wrong-output cost: low / medium / high -> <mitigation>
Eval: <n> examples, pass if <threshold>
Climb when: <signal>
```

Then continue to `scope-guard`.
