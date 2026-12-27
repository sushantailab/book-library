# Book PDF to Markdown framework

This framework produces one readable, searchable `.md` companion beside the supplied PDF. The Markdown is a structured synthesis. Raw extracted text and OCR are working material used to read the source, not the finished guide.

## 1. Source record and extraction plan

Before writing, record:

| Item | What to capture |
| --- | --- |
| Identity | Exact title, author, edition or publication year shown in the PDF, and source filename. |
| Integrity | Confirm the file opens as a PDF, page count, and whether text extraction works. Mark scanned, damaged, missing, or unreadable pages. |
| Page convention | Choose printed page numbers or PDF page numbers and explain any offset. Use that convention consistently. |
| Source map | Parts, chapters, significant sections, figures, tables, stories, appendices, and their page ranges. |
| Reader's purpose | The user's intended use: serious study, practical application, retrieval, teaching, literary analysis, or another stated purpose. |

Read the whole relevant PDF in batches using the source map. Verify extracted text against rendered pages wherever layout, OCR, names, numbers, equations, or diagrams matter.

## 2. What the Markdown includes

**Required for every guide**

1. **Source header:** title, author, edition context, page convention, link to the sibling PDF, and the guide's purpose.
2. **Source/interpretation key:** tell the reader which material reports the book and which is a derived application or new illustration.
3. **Navigable contents:** links to major parts or chapters, in source order unless a task-oriented playbook was requested.
4. **Orientation:** the book's central question or thesis, its major ideas, and how to use the guide.
5. **Coverage sections:** each substantive part or chapter gets its core argument or events, key concepts, supporting evidence or stories, important caveats, and source page range. Keep enough detail to answer a serious question without pretending the guide replaces the source.
6. **Source map:** a table connecting guide sections back to book chapters/pages, especially when the guide reorganizes the book by theme or task.
7. **Limits and verification note:** source gaps, uncertain OCR, dated claims, and any material that was deliberately omitted or could not be checked.

**Include when the book supports them**

| Component | Include |
| --- | --- |
| Frameworks or methods | Name, purpose, when to use, inputs, steps or relationships, expected output, limits or misuse, and page reference. Do not invent steps absent from the source. |
| Stories or case studies | Who/what, setting, problem, action, reported result, lesson, limits, and page reference. If the result is not reported, say so. |
| Tools, metrics, formulas, code | Definition, units or assumptions, how the source uses them, and a source locator. Preserve technical meaning when translating layout. |
| Visuals | Explain the information in a diagram or table in prose or a valid Markdown table. Note what the text version cannot preserve. |
| Practical applications | A clearly marked **Derived application**: example, exercise, checklist, decision template, or discussion question tied to a source idea. |
| Retrieval aids | Framework index, story/case index, glossary, and useful query prompts when the volume warrants them. |

Do not add empty framework, case, metric, or tool sections simply to fill a template. When a category matters to the user's purpose but is absent from the source, state that absence once.

## 3. Choose the guide shape

- **Chapter study guide:** Default for books with a clear chapter sequence. Keep chapters in order; include page linked ideas, examples, and caveats under each.
- **Thematic playbook:** Use when the user asks for operational guidance. Organize by task or decision, then include a chapter-to-theme source map. Distinguish the book's method from the guide's new workflow.
- **Short process document:** Use its actual modes or sections. Do not invent chapters.
- **Novel, biography, or memoir:** Focus on chronology, characters or people, relationships, events or plot, themes, narrative choices, and spoiler labels where appropriate. Treat a real-life account as the author's account, not independently verified fact.
- **Technical or research book:** Preserve definitions, equations, assumptions, data, methods, evidence, limitations, and important figure/table labels. Mark version-dependent claims.

## 4. Creator, marketing, and leadership layer

For this library, add a compact **Creator Idea Bank** when the source contains reusable ideas, stories, or methods. Keep each candidate traceable to the PDF so it can later be developed for different audiences without rereading the book. Skip it when the source offers no suitable material.

| Field | Capture for each idea |
| --- | --- |
| Source | Chapter and page; note whether this is the author's claim, a reported story, a verified short quote, or a derived angle. |
| Core insight | One accurate, standalone sentence in fresh wording. |
| Story or proof | A source example, tension, contrast, or reported result; say when the book provides no result. |
| Audience | Which readers might use it and why: creator, storyteller, marketer, leader, CEO/founder, motivational speaker, influencer, or another audience the user names. |
| Content angle | A question, tension, misconception, decision, or useful takeaway that could anchor a piece of content. |
| Fidelity note | Dated context, missing evidence, spoiler, nuance, or claim that needs checking before publication. |

Choose the angle for the intended audience:

| Audience | Useful extraction lens |
| --- | --- |
| Content creator | An explainable insight, vivid example, visual contrast, or actionable demonstration. |
| Storyteller | Character or actor, desire, obstacle, choice, turning point, and outcome if the book reports one. |
| Marketer | Audience problem, positioning idea, proof, objection, and ethical call to action. Do not turn a book anecdote into proof of a product claim. |
| Leader or CEO | A decision rule, tradeoff, operating principle, team behavior, failure mode, or question for discussion. |
| Motivation or influencer | A grounded lesson and practical action. Avoid promising that the same outcome will happen to every viewer. |

For **quotes**, capture only a short exact passage when the wording matters. Verify it against the PDF, include author and page, and preserve enough context to avoid changing its meaning. If the line is a paraphrase or new slogan, do not put it in quotation marks or attribute it as the author's words. Add a small **Verified Quote Bank** only when the book contains lines worth quoting; record each line's page and the point it supports.

When the user asks for ready-to-use assets, create a separate `Content_Pack.md` beside the study guide. Select only the best source-backed ideas rather than generating every format for every chapter. Possible entries include:

- **Instagram single post:** audience, point, opening line, body, caption, visual direction, source credit, and call to action.
- **Instagram carousel:** one idea per slide, a source-grounded example or contrast, closing takeaway, caption, and source credit.
- **Reel or YouTube Short:** opening beat, spoken script, visual beats or on-screen text, example, closing point, caption, and source credit.
- **Story or quote card:** the scene or verified short quotation, context, takeaway, attribution, and visual direction.
- **Leadership memo or marketing brief:** decision or audience problem, source insight, application, caveat, and next action.

Label these assets as **Derived content**. Their hooks, scripts, captions, and calls to action are new writing based on the book; they are not text from the book. Check each draft against the source and avoid unsupported numbers, outcomes, testimonials, or present-day claims. Ask for the user's audience, platform, tone, and goal when these choices materially affect a requested draft; otherwise use the available context and state assumptions.

## 5. Suggested Markdown skeleton

Use and adapt the following shape. Remove sections that the source does not support.

```md
# Book Title — Study Guide

**Author:** ...  
**Source edition:** ...  
**Source PDF:** name and relative link to the sibling PDF  
**Page references:** PDF pages / printed pages; explain any offset.  
**Purpose:** ...

> Source/interpretation key: Book claims are paraphrased and page linked.
> Derived applications and new illustrations are labeled.

## Contents
...

## How to use this guide
...

## Core thesis or orientation
...

## Part / Chapter / Theme 1 — Actual source heading

**Source:** pp. ...

### Overview
...

### Concepts and frameworks
...

### Stories, cases, or evidence
...

### Limits and warnings
...

### Derived application (if useful)
...

## Framework index (if useful)
...

## Story / case index (if useful)
...

## Glossary (if useful)
...

## Creator idea bank (when source supports it)
...

## Verified quote bank (if useful)
...

## Source map and verification notes
...
```

## 6. Final checks before GitHub

- Match every substantive source chapter to a guide section or an explicit omission note.
- Spot-check names, dates, numbers, examples, and page references against the PDF, including diagrams or scanned pages.
- Keep the book's own claims separate from derived advice and invented illustrations. Do not present a made-up case as a source story.
- For creator outputs, verify every quote and story, check attribution, and keep new hooks and scripts clearly labeled as derived content.
- Use concise quotations only when wording matters; paraphrase otherwise. Do not add unsupported current-day claims to an older book.
- Confirm the Markdown renders, headings are ordered, tables are valid, contents links work, and the PDF link resolves.
- Keep the original PDF unchanged. If publication was requested, put PDF and `.md` in the same numbered book folder, update the subject index and inventory, then verify both files and links in the destination repository.
