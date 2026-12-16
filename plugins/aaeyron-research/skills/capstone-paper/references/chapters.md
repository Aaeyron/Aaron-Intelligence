# Capstone chapters: the common default

Many Philippine IT and computer science capstones use this five-chapter format. Always
follow the school's or adviser's template first; this is only the fallback.

## Front matter
Title page, approval sheet, abstract (150 to 250 words: problem, method, main results,
conclusion), acknowledgment, table of contents, lists of tables and figures.

## Chapter 1: The Problem and Its Background
1. **Introduction:** the situation and why it matters, with cited facts.
2. **Background of the study:** the organization or users, and the current process.
3. **Statement of the problem:** one general problem, then 3 to 5 specific questions.
   Each one is answered in Chapter 4 and concluded in Chapter 5.
4. **Objectives:** general and specific; specific means measurable
   (for example "to evaluate the app using ISO/IEC 25010").
5. **Scope and limitations:** what the system does and does not do, the users, the place
   and the time. Take it from `DECISIONS.md` and the spec.
6. **Significance of the study:** who benefits and how (users, the organization, future
   researchers).
7. **Definition of terms:** conceptual (from sources) and operational (how this study
   uses the term).

## Chapter 2: Review of Related Literature and Studies
Made with `literature-review`: foreign and local literature, foreign and local studies,
synthesis and research gap, theoretical framework, conceptual framework (an
Input-Process-Output diagram is common).

## Chapter 3: Research Methodology
1. **Research design:** for example descriptive-developmental (building a system and
   describing its evaluation), or quasi-experimental if comparing before and after.
2. **Software development method:** the one really used (Agile/Scrum sprints,
   prototyping, or waterfall), with what happened in each phase. Include the system
   architecture, data flow or use case diagrams, and the database design.
3. **Respondents and sampling:** who, how many, how they were chosen (purposive,
   random, stratified). If Slovin's formula is used, n = N / (1 + N·e²); note that some
   panels question it, so justify the sample size.
4. **Research instruments:** the questionnaires and tests below, with their sources.
5. **Data gathering procedure:** step by step, including consent forms and permission
   letters.
6. **Statistical treatment:** the formulas used (below).
7. **Ethical considerations:** consent, privacy (Data Privacy Act of 2012), and how data
   is stored and deleted.

## Chapter 4: Results and Discussion
One section per specific question, in order: the table, the interpretation in words,
and how it compares with the related studies.

## Chapter 5: Summary, Conclusions and Recommendations
Summary of findings (one per question), conclusions (answers, not repeated numbers),
recommendations (from the findings and the "Later" list).

## Instruments

**ISO/IEC 25010 (software product quality).**
- 2011 edition, 8 characteristics: functional suitability, performance efficiency,
  compatibility, usability, reliability, security, maintainability, portability.
- 2023 edition, 9 characteristics: functional suitability, performance efficiency,
  compatibility, interaction capability (was usability), reliability, security,
  maintainability, flexibility (was portability), safety.
- Use the edition the school asks for. Usually rated on a 5-point Likert scale by IT
  experts and end users.

**System Usability Scale (SUS).** 10 statements, 1 to 5 scale. Score: for odd items
subtract 1; for even items subtract the answer from 5; add them and multiply by 2.5
(0 to 100). About 68 is average; above that is better than average.

**Technology Acceptance Model (TAM).** Perceived usefulness, perceived ease of use,
attitude and intention to use, on a Likert scale.

**AI features.** Report the `llm-eval` test set: number of cases, pass rate, and the
threshold set before testing.

## Statistics

- **Weighted mean:** x̄ = Σ(f·w) / N, where f is how many chose an answer, w its weight,
  N the number of respondents.
- **Common 5-point interpretation:**

  | Range | Interpretation |
  |---|---|
  | 4.21 to 5.00 | Strongly agree / Excellent |
  | 3.41 to 4.20 | Agree / Very good |
  | 2.61 to 3.40 | Neutral / Good |
  | 1.81 to 2.60 | Disagree / Fair |
  | 1.00 to 1.80 | Strongly disagree / Poor |

- **Standard deviation** next to each mean, to show how much answers varied.
- **Percentage:** P = (f / N) × 100 for profile questions.
- Comparing two groups or before and after: a t-test (or Mann-Whitney / Wilcoxon if the
  data is not normal). Ask the adviser or statistician which test the school expects.
