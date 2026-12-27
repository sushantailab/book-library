#!/usr/bin/env python3
"""Build the book library from the two existing source folders."""

from pathlib import Path
from urllib.parse import quote
import argparse
import hashlib
import shutil


PM_BOOKS = [
    ("01-design-thinking", "An Introduction to Design Thinking", "design_thinking.pdf", "An_Introduction_to_Design_Thinking_Product_Management_Study_Guide.md"),
    ("02-the-mom-test", "The Mom Test", "The-Mom-Test.pdf", "The_Mom_Test_Customer_Discovery_Playbook.md"),
    ("03-the-lean-product-playbook", "The Lean Product Playbook", "The_Lean_Product_Playbook_by_Dan_Olsen.pdf", "The_Lean_Product_Playbook_Product_Management_Study_Guide.md"),
    ("04-design-for-how-people-learn", "Design for How People Learn", "Design For How People Learn (Voices That Matter).pdf", "Design_for_How_People_Learn_Product_Management_Study_Guide.md"),
    ("05-never-lose-a-customer-again", "Never Lose a Customer Again", None, None),
    ("06-life-at-the-speed-of-play", "Life at the Speed of Play", "Life_at_the_Speed_of_Play_-_Mark_Pincus.pdf", "Life_at_the_Speed_of_Play_Product_Management_Study_Guide.md"),
    ("07-cracking-the-pm-interview", "Cracking the PM Interview", "Cracking the PM Interview.pdf", "Cracking_the_PM_Interview_Product_Management_Study_Guide.md"),
]


def link(label, path):
    return f"[{label}]({quote(path.as_posix(), safe='/')})"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ncf", type=Path, required=True)
    parser.add_argument("--pm", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    copied = []

    def copy(source, target):
        if not source.is_file():
            raise FileNotFoundError(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        copied.append(target)

    policy = out / "education/01-policy/01-nep-2020"
    for name in ("NEP_2020_Final_English.pdf", "NEP_2020_Reference.md"):
        copy(args.ncf / name, policy / name)

    framework = out / "education/02-frameworks/01-ncf-se-2023"
    for name in ("NCF_School_Education_2023.pdf", "NCF_SE_2023_Reference.md"):
        copy(args.ncf / name, framework / name)
    copy(args.ncf / "OCF-SE-2025-Final-252-A_11zon.pdf", out / "education/02-frameworks/02-ocf-se-2025/OCF-SE-2025-Final-252-A_11zon.pdf")

    copy(args.ncf / "Curriculum_SecP1_2026-27.pdf", out / "education/03-curriculum/2026-27/Curriculum_SecP1_2026-27.pdf")
    for source in sorted((args.ncf / "Class-9-LOs").iterdir()):
        if source.is_file() and source.suffix.lower() == ".pdf":
            copy(source, out / "education/03-curriculum/2026-27/class-09-learning-outcomes" / source.name)

    board_root = args.ncf / "BSE & CBSE -2026-27"
    boards = []
    for source in sorted(board_root.rglob("*")):
        if not source.is_file() or source.name == ".DS_Store":
            continue
        parts = source.relative_to(board_root).parts
        if len(parts) != 4:
            raise ValueError(f"Unexpected board file location: {source}")
        board, grade, subject, filename = parts
        subject = {"Math": "MATH"}.get(subject, subject)
        target = out / "education/04-board-curricula/2026-27" / board / f"class-{int(grade):02d}" / subject / filename
        copy(source, target)
        boards.append((board, int(grade), subject, target))

    pm_lines = ["# Product management books", "", "Suggested reading order. Each available book folder holds the original PDF and its related Markdown study guide, when available. The PDF for entry 05 must be supplied again because the file in the source collection was an HTML server error.", "", "| Order | Book | PDF | Study guide |", "| --- | --- | --- | --- |"]
    for slug, title, pdf, guide in PM_BOOKS:
        folder = out / "product-management" / slug
        if pdf:
            copy(args.pm / pdf, folder / pdf)
        if guide:
            copy(args.pm / guide, folder / guide)
        pdf_link = link("PDF", Path(slug) / pdf) if pdf else "Awaiting valid PDF"
        guide_link = link("Markdown", Path(slug) / guide) if guide else "—"
        pm_lines.append(f"| {slug[:2]} | {title} | {pdf_link} | {guide_link} |")
    (out / "product-management/README.md").write_text("\n".join(pm_lines) + "\n", encoding="utf-8")

    education_lines = [
        "# Education references", "", "Read from policy to frameworks, then curriculum and board documents.", "",
        "1. **Policy:** " + link("NEP 2020 PDF", Path("01-policy/01-nep-2020/NEP_2020_Final_English.pdf")) + " · " + link("Markdown reference", Path("01-policy/01-nep-2020/NEP_2020_Reference.md")),
        "2. **National framework:** " + link("NCF-SE 2023 PDF", Path("02-frameworks/01-ncf-se-2023/NCF_School_Education_2023.pdf")) + " · " + link("Markdown reference", Path("02-frameworks/01-ncf-se-2023/NCF_SE_2023_Reference.md")),
        "3. **State framework:** " + link("OCF-SE 2025 PDF", Path("02-frameworks/02-ocf-se-2025/OCF-SE-2025-Final-252-A_11zon.pdf")),
        "4. **Curriculum:** " + link("2026–27 curriculum PDF", Path("03-curriculum/2026-27/Curriculum_SecP1_2026-27.pdf")) + " · " + link("Class 9 learning outcomes", Path("03-curriculum/2026-27/class-09-learning-outcomes")),
        "5. **Board documents:** " + link("BSE and CBSE by class and subject", Path("04-board-curricula/2026-27/README.md")),
        "", "The board documents include PDFs and PNG images. They are organized by board, class, and subject; a file should not be assumed to be a full textbook based on its name.",
    ]
    (out / "education/README.md").write_text("\n".join(education_lines) + "\n", encoding="utf-8")

    board_lines = ["# Board documents, 2026–27", "", "Browse by board, class, then subject. The source filenames are preserved.", "", "| Board | Class | Subject | File |", "| --- | ---: | --- | --- |"]
    board_base = out / "education/04-board-curricula/2026-27"
    for board, grade, subject, target in sorted(boards, key=lambda x: (x[0], x[1], x[2], x[3].name)):
        board_lines.append(f"| {board} | {grade} | {subject} | {link(target.name, target.relative_to(board_base))} |")
    (board_base / "README.md").write_text("\n".join(board_lines) + "\n", encoding="utf-8")

    root_lines = [
        "# Book library", "", "A browsable collection of the supplied PDFs, Markdown guides, and curriculum images.", "",
        "## Browse", "", "1. " + link("Education references", Path("education/README.md")) + " — policy → frameworks → curriculum → board documents.",
        "2. " + link("Product management books", Path("product-management/README.md")) + " — numbered suggested reading order, with guides beside their PDFs.",
        "", "## Add more books", "", "Create a subject folder such as `history/` or `fiction/`. Within it, use numbered book folders to show reading order, and place each PDF beside its related Markdown notes. Add a subject `README.md` listing the books and linking to both files. See " + link("Adding books", Path("ADDING_BOOKS.md")) + " for the folder pattern.",
        "", "The included source files are copied without changing their contents. Numbered folders express browsing order; they do not alter the documents themselves.",
        "", "No license is granted for third-party books or documents by this repository.",
    ]
    (out / "README.md").write_text("\n".join(root_lines) + "\n", encoding="utf-8")
    (out / ".gitignore").write_text(".DS_Store\nThumbs.db\n", encoding="utf-8")

    manifest = ["# File inventory", "", "SHA-256 hashes and sizes for the copied source files.", "", "| Path | Bytes | SHA-256 |", "| --- | ---: | --- |"]
    for target in sorted(copied):
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        manifest.append(f"| {link(target.relative_to(out).as_posix(), target.relative_to(out))} | {target.stat().st_size} | `{digest}` |")
    (out / "INVENTORY.md").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    print(f"Copied {len(copied)} source files to {out}")


if __name__ == "__main__":
    main()
