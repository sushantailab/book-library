# Adding books

Use one top-level folder per subject or collection. The existing `product-management/` folder is an example; add folders such as `history/`, `fiction/`, or `science/` as the collection grows.

Within a subject, use a numbered folder per book to make the intended order clear:

```text
subject/
├── README.md
├── 01-first-book/
│   ├── First Book.pdf
│   └── First Book Notes.md
└── 02-second-book/
    └── Second Book.pdf
```

Keep the PDF and any matching Markdown guide in the same book folder. A guide is optional. Preserve meaningful source filenames and avoid duplicates of the same edition. List each book in the subject `README.md` in reading order, with links to its PDF and guide. Add the subject to the root `README.md`.

To create a guide from a new PDF, use the [`book-to-study-guide` skill](skills/book-to-study-guide/SKILL.md). It reads the source, builds a chapter or theme map, writes a source-grounded Markdown companion, and checks its PDF references before publication.

The skill's [PDF-to-Markdown framework](skills/book-to-study-guide/references/markdown-framework.md) lists what to include in the guide and how to verify it.

If you also want Instagram posts, short videos, quote cards, or leadership and marketing ideas, ask for a creator pack. The guide will hold a source-linked idea bank; ready-to-use drafts can go in a separate `Content_Pack.md` beside the PDF and guide.

For curriculum and policy documents, follow the existing `education/` pattern: policy, framework, curriculum, then board, class, and subject. Add a new year under the appropriate section when documents change.

Only publish files you have the right to share. The repository does not grant a license for third-party content.
