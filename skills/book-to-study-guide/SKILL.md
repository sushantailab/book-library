---
name: book-to-study-guide
description: Turn a user-provided book PDF into a source-grounded Markdown study guide, practical playbook, or creator idea bank with page-linked ideas, stories, and frameworks. When requested, publish the PDF and Markdown in the book library.
---

# Book to study guide

Create a useful reading companion from the supplied PDF, not a raw text dump. Follow the [Book PDF to Markdown framework](references/markdown-framework.md) for the content and verification standard. Choose the guide's shape from the book and the user's purpose. The [observed guide patterns](references/guide-patterns.md) summarize the six existing product-management companions; read them when deciding between a chapter guide and a thematic playbook.

## Read the source

1. Check that the file is actually a readable PDF (use `scripts/check_source.py` when available), count pages, identify title, author, edition/date, and inspect its contents page and structure. A `.pdf` extension is not proof. If the file is invalid, ask for a valid copy; do not invent its missing contents or fetch a protected replacement.
2. Read the complete relevant source in page or chapter batches. Record a coverage map of its chapters, sections, figures, tables, stories, and appendices. For image-only pages or uncertain extraction, inspect the rendered pages or use OCR, then verify important names, numbers, and framework labels against the page image.
3. Establish one page-reference convention: PDF page numbers or printed book pages. State it near the top of the guide. When they differ, record the offset or use PDF pages to avoid ambiguity.

## Write the Markdown

- Use the linked framework for required sections, optional components, guide shapes, and the Markdown skeleton. Put the guide beside the PDF.
- Default to source order. Use a thematic playbook when requested, with a chapter-to-theme source map. Adapt the fields to the genre and actual content; do not fill unsupported categories.
- Page-link substantive claims and examples. Clearly label derived applications and new illustrations. Never present an invented case, outcome, or modern claim as something reported by the book.
- For this library, add the framework's compact creator idea bank when the source supports it. Keep platform-ready drafts in a separate file when requested.

## Verify

Apply the framework's final checks. State any unreadable pages or limits in the guide rather than silently filling them in.

## Book library publication, when requested

In this workspace, use `/Users/finance_hr/Books/book-library`; otherwise locate the user's clone. Follow `ADDING_BOOKS.md`: one subject folder, numbered book folder for reading order, PDF and Markdown together, and a subject README linking both. Update the root index and `INVENTORY.md` as needed. Keep the source PDF unchanged.

Publish only when the user requests it and has authorized publishing that PDF to the destination's visibility. Use the GitHub owner/account the user selects; the connected GitHub account may differ from Chrome's signed-in account. After commit and push, verify the public repository shows both files and working index links. If the user asks only for conversion, deliver the local Markdown and stop before upload.
