---
name: capstone-paper
description: Plans and writes a capstone or thesis paper (Chapters 1 to 5) that matches the app actually built, with methodology, evaluation instruments, statistics and defense preparation. Use when the user works on a capstone, thesis or research paper, a title proposal, a statement of the problem, methodology, results, conclusions, or a defense.
---

# capstone-paper

A capstone paper must describe the real system, honestly. Write it from the project's own
records, back every claim with a source or with data, and keep it in the student's voice.

## Start from what exists

1. **The school's template wins.** Ask for the adviser's or department's format, citation
   style and page rules. Use `references/chapters.md` only when there is none.
2. **Read the project:** `DECISIONS.md`, `SPEC.md`, the README and the code. The paper's
   objectives, scope, features and methodology must match what was really built.
   If the paper and the app disagree, tell the user; never describe features that do
   not exist.
3. **Related literature** comes from `literature-review` (scite-checked). Do not write
   Chapter 2 without it.

## Chapter by chapter

Follow `references/chapters.md` for the parts of each chapter. The key rules:

- **Chapter 1 (the problem):** the background is backed by cited facts; the statement of
  the problem has one general problem and specific questions that Chapter 4 will answer
  one by one; objectives are specific and measurable; scope and limitations match
  `DECISIONS.md` (including its "Later" list).
- **Chapter 2 (RRL):** from `literature-review`: synthesis by theme, research gap,
  theoretical and conceptual framework.
- **Chapter 3 (methodology):** research design, the software development method actually
  used (for example Agile/Scrum or prototyping), respondents and sampling, instruments,
  data gathering, and statistical treatment. Every instrument must have a source.
- **Chapter 4 (results and discussion):** answer each specific question in order, with
  tables and their interpretation, compared against the RRL.
- **Chapter 5:** summary of findings, conclusions (one per specific question), and
  recommendations that follow from the findings.

## Evaluation and statistics

Use standard, citable instruments (details in `references/chapters.md`):
- software quality: ISO/IEC 25010 (check which edition the school uses: 2011 or 2023),
- usability: the System Usability Scale (SUS),
- acceptance: the Technology Acceptance Model (TAM) questions,
- AI features: the `llm-eval` results (accuracy against a test set) as real evidence.

Results must come from real respondents or real test runs. **Never make up survey
answers, scores, respondents or test results.** If there is no data yet, leave clear
placeholders like `[mean from survey]` and list the data still needed.

## Defense preparation

From the finished paper, list 15 to 25 likely panel questions (scope, why this method,
sample size, limitations, AI accuracy, data privacy, cost, future work), each with a short
answer that points to the page, table or source that supports it.

## Honesty rules

- Citations only through `literature-review`'s rules: real, seen, and verified.
- The student must understand and be able to defend every sentence. Offer drafts and
  explanations, and remind the user once to follow the school's rules on AI use.
- Respondent data follows the Data Privacy Act of 2012: consent forms, no names in the
  paper, and stored safely.

## Output

```
Template: <school template / default>
Matches the app: yes / gaps: <list>
Chapters drafted: <list>
Instruments: <list with sources>
Data still needed: <list>
Panel questions prepared: <n>
Saved: <file names>
```

Save chapters as `paper/chapter-1.md` to `paper/chapter-5.md` unless the user uses
another format.
