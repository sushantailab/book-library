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

## 4. Suggested Markdown skeleton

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

## Source map and verification notes
...
```

## 5. Final checks before GitHub

- Match every substantive source chapter to a guide section or an explicit omission note.
- Spot-check names, dates, numbers, examples, and page references against the PDF, including diagrams or scanned pages.
- Keep the book's own claims separate from derived advice and invented illustrations. Do not present a made-up case as a source story.
- Use concise quotations only when wording matters; paraphrase otherwise. Do not add unsupported current-day claims to an older book.
- Confirm the Markdown renders, headings are ordered, tables are valid, contents links work, and the PDF link resolves.
- Keep the original PDF unchanged. If publication was requested, put PDF and `.md` in the same numbered book folder, update the subject index and inventory, then verify both files and links in the destination repository.
