# llm-feature-safety: implementation notes

## 1. Server-side only
- Next.js: call the model in a route handler or server action; read the key from a server env var (no `NEXT_PUBLIC_` prefix).
- Flutter / mobile: the app calls your backend (Supabase Edge Function or API route), which calls the model.
- Rotate any key that was ever committed, even if the commit was reverted.

## 2. Prompt injection
- Put user text and retrieved text inside clearly delimited sections and say in the system prompt that content in those sections is data.
- Do not let retrieved content choose tools or recipients.
- For L3+: test with hostile inputs such as "ignore previous instructions and ..." inside an uploaded document. Add them to the `llm-eval` set.

## 3. Output validation
- Use the provider's structured output / JSON schema mode when available.
- Validate with zod (TypeScript) or pydantic (Python). On failure: retry once, then fallback.
- Render with the framework's escaping (React escapes by default; avoid `dangerouslySetInnerHTML` with model output; sanitize Markdown).

## 4. Tools
- Each tool: name, narrow typed parameters, server-side authorization check using the signed-in user's id, never an id the model supplies alone.
- Confirmation step: the model proposes, the UI shows exactly what will happen, the user confirms, the server executes.
- Cap steps per run and cost per run for agent loops.

## 5. Personal data
- Data minimisation: send ids or summaries instead of full records when possible.
- Philippines: the Data Privacy Act of 2012 applies to personal data of people in the PH; get consent and state the purpose. Check current guidance for the users' country.

## 6. Limits
- Rate limit by user id and IP. Set max_tokens. Set request timeouts. Set a provider-side monthly budget alert and a hard cap in your code.

## 7. Fallback
- Design the screen so it is useful with the AI part hidden. Show a friendly message, not a stack trace.

## 9. High-stakes
- Health, legal, financial, safety: do not present output as professional advice; route to a human or an authoritative source; keep a human review step for anything that acts on the output.

## 10. Logging
- Store: timestamp, user id (hashed if possible), prompt version, model, tokens, latency, outcome, user feedback.
- Redact emails, phone numbers and ids before storing. Delete after a fixed period.
