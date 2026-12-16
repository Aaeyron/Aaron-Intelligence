---
name: llm-feature-safety
description: Safety baseline for any LLM, chatbot, RAG, agent or AI feature inside a web or mobile app. Use when designing or reviewing such a feature, before it ships, or when the user asks about prompt injection, AI security, data privacy with LLMs, or AI guardrails.
---

# llm-feature-safety

Treat the model as an untrusted component: its input can be hostile and its output can be
wrong. Apply every item that fits the feature's rung (from `ai-ladder`). Details for each
item are in `references/checklist.md`; read it when implementing or reviewing.

## The baseline

1. **Server-side only.** API keys and model calls live on the server. Never in the browser,
   the mobile app, or a public repo.
2. **Input handling.** Limit input length. Keep system instructions separate from user and
   retrieved content. Treat retrieved documents, web pages and file contents as data, never
   as instructions (prompt injection).
3. **Output handling.** Validate structured output against a schema. Escape output before
   rendering as HTML. Never execute model output as code, SQL or shell.
4. **Least privilege tools (L3 and up).** Few tools, narrow parameters, read-only by default.
   Any write, payment, message or delete needs explicit user confirmation in the UI.
   Tools enforce the same authorization as the user; the model never gets admin rights.
5. **Data protection.** Send the model only the fields it needs. Strip or mask personal
   data where possible. Check the provider's data retention and training settings.
   Tell users in plain words that AI processes their input.
6. **Cost and abuse limits.** Per-user rate limits, max tokens, timeouts, and a monthly
   spend cap.
7. **Failure behavior.** A clear fallback when the model errors, times out or returns
   invalid output. The app still works without the AI part.
8. **Honest UI.** Label AI-generated content. Show sources for RAG answers. Make it easy to
   correct or report a bad answer.
9. **High-stakes content.** For health, legal, money, safety or minors: narrower scope,
   stronger refusals, and human review where errors cause harm.
10. **Logging.** Log prompts, outputs, tool calls and costs for debugging, with personal
    data redacted and a retention limit.

## Output

A checklist with each item marked done, not applicable (with reason), or missing (with the
fix). Any missing item from 1 to 4 blocks `ship-check`.
