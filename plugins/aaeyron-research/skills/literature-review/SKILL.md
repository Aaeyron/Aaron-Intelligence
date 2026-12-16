---
name: literature-review
description: Deep research on academic papers and a Review of Related Literature (RRL) with real, checked citations, using scite (Smart Citations) when connected. Use when the user asks for related literature or studies, an RRL, sources or citations for a paper, thesis or capstone, a research gap, or whether studies support or contradict a claim.
---

# literature-review

A literature review is only as good as its sources. Find real papers, check what other
studies say about them, group them by theme, and never cite anything you have not seen.

## Tools: scite first

**scite** (scite.ai) shows how each paper has been cited by later studies: **supporting**,
**contrasting** or just **mentioning** (its "Smart Citations"). It also checks references
for retractions, wrong DOIs and predatory journals. Check which tools you have:

- **scite connected** (its MCP tools are available): use `search_literature` to find
  papers, `get_citation_statements` to see what later studies say about a paper,
  `read_fulltext` or `get_pdf_link` to read it, `check_claim` to test a claim against
  the literature, `verify_papers` to check every reference, and `bibliography` to export
  APA, BibTeX or RIS.
- **scite not connected:** tell the user once how to add it (see
  `references/rrl-guide.md`; it needs a scite paid plan or free trial). Meanwhile use
  web search on Google Scholar, Semantic Scholar, OpenAlex, Crossref and PubMed, and
  mark every source "not checked with scite".

## Steps

1. **Set the questions.** Write 2 to 4 research questions from the user's topic (or the
   capstone's statement of the problem). List keywords, synonyms and related terms.
2. **Plan the search** and write it down: databases, search strings, years (usually the
   last 5 to 10 years, older only for classic theories), language, and what is in or out.
   For Philippine capstones, include local (Philippine) and foreign sources.
3. **Search and screen.** Read titles and abstracts; keep what answers a research
   question. Log the counts: found, removed as duplicates, screened, kept.
4. **Check each kept source** with scite: Smart Citation counts (supporting, contrasting,
   mentioning), retractions or editorial notices, and the journal. Drop retracted or
   predatory sources. Note when a finding is contrasted by later studies.
5. **Extract into a synthesis matrix** (template in `references/rrl-guide.md`): author
   and year, purpose, method, sample, key findings, relevance, and the scite result.
6. **Synthesize by theme**, not paper by paper. For each theme: what studies agree on,
   where they disagree, and what is missing. The gaps lead to the research gap the
   study fills.
7. **Write** the RRL in the user's required structure (default: the Philippine format in
   `references/rrl-guide.md`), in APA 7th edition unless the school says otherwise.
   Paraphrase and cite; quote only with a page or paragraph number.
8. **Verify before handing over.** Run `verify_papers` on the reference list and
   `check_claim` on the main claims. Fix or remove anything that fails.

## Honesty rules (never break these)

- Never invent a paper, author, year, DOI, quote, page number or finding. If you cannot
  find a source for a claim, say so and remove the claim.
- Cite only what you have seen: at least the abstract and citation statements, and the
  full text for any quote or specific number.
- Every in-text citation matches one reference entry, and the other way around.
- Report contrasting evidence; do not hide studies that disagree.
- Remind the user once to follow their school's rules on AI use and to read the key
  papers themselves. The writing must be in their own words and understanding.

## Output

```
Questions: <list>
Search: <databases>, <years>, found <n> -> kept <n>
Sources checked with scite: <n of n> (retracted removed: <n>, contrasted: <n>)
Themes: <list>
Research gap: <one or two sentences>
References verified: <n of n>; problems fixed: <list or none>
Saved: <file names>
```

Save the matrix as `research/synthesis-matrix.md`, the search log as
`research/search-log.md`, and the review as `research/rrl.md` (or the user's chapter file).
