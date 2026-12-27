---
name: book-to-study-guide
description: Turn a user-provided book PDF into a source-grounded Markdown study guide or practical playbook, preserving its ideas, frameworks, stories, and page references. When requested, organize and publish the PDF/guide pair in the book library.
---

# Book to study guide

Create a useful reading companion from the supplied PDF, not a raw text dump. Choose the guide's shape from the book and the user's purpose. The [observed guide patterns](references/guide-patterns.md) summarize the six existing product-management companions; read them when deciding between a chapter guide and a thematic playbook.

## Read the source

1. Check that the file is actually a readable PDF (use `scripts/check_source.py` when available), count pages, identify title, author, edition/date, and inspect its contents page and structure. A `.pdf` extension is not proof. If the file is invalid, ask for a valid copy; do not invent its missing contents or fetch a protected replacement.
2. Read the complete relevant source in page or chapter batches. Record a coverage map of its chapters, sections, figures, tables, stories, and appendices. For image-only pages or uncertain extraction, inspect the rendered pages or use OCR, then verify important names, numbers, and framework labels against the page image.
3. Establish one page-reference convention: PDF page numbers or printed book pages. State it near the top of the guide. When they differ, record the offset or use PDF pages to avoid ambiguity.

## Write the Markdown

- Put the guide beside the PDF in the book's folder. Start with title, author/source edition, purpose, page-reference convention, a short source-versus-interpretation note, and a linked contents list.
- Default to the source's chapter or section order. For each substantial section, explain the main argument, important evidence or story, named methods or frameworks, caveats, and what a reader can do with it. Give a source page or page range for substantive claims and examples.
- When the user asks for an operating playbook, organize by practical task instead. Include a chapter-to-playbook source map so readers can trace each theme back to the book.
- Explain a framework in terms useful for application: purpose, when it fits, inputs, steps or relationships, output, limits, and source location. Include only fields the source supports.
- Capture a real story or case with its setting, action, result if known, and lesson. Distinguish an example in the book from an illustration newly created for the guide. Never supply a plausible outcome as though the book reported it.
- Label original synthesis, exercises, templates, current-day applications, and AI prompts as **Derived application** or **Illustrative example**. Date historical company/product claims to the source edition.
- Use indexes of frameworks, cases, terms, and practical tools when the book has enough material to make them useful. Convert important diagrams into clear prose or valid Markdown tables; note what a visual cannot be captured in text.
- Adapt to the genre. A novel or memoir may need characters, chronology, plot or story beats, themes, and spoiler labels. Do not force a business-framework template onto it. A short process guide may use its modes as sections rather than pretend it has book chapters.

## Verify

Check the guide against the coverage map so no substantive chapter disappears. Spot-check page references, names, numbers, claims, and cases in the PDF. Confirm derived material is visibly separated from source claims, all local links work, tables render as Markdown, and there are no unfinished placeholders or invented citations. State any unreadable pages or limits in the guide rather than silently filling them in.

## Book library publication, when requested

In this workspace, use `/Users/finance_hr/Books/book-library`; otherwise locate the user's clone. Follow `ADDING_BOOKS.md`: one subject folder, numbered book folder for reading order, PDF and Markdown together, and a subject README linking both. Update the root index and `INVENTORY.md` as needed. Keep the source PDF unchanged.

Publish only when the user requests it and has authorized publishing that PDF to the destination's visibility. Use the GitHub owner/account the user selects; the connected GitHub account may differ from Chrome's signed-in account. After commit and push, verify the public repository shows both files and working index links. If the user asks only for conversion, deliver the local Markdown and stop before upload.
