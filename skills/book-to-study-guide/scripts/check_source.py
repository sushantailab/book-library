#!/usr/bin/env python3
"""Fail fast if a purported book PDF is not a readable PDF."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    path = args.pdf
    if not path.is_file():
        print(f"Missing file: {path}", file=sys.stderr)
        return 1
    with path.open("rb") as source:
        header = source.read(1024)
    if b"%PDF-" not in header:
        print(f"Not a PDF: {path} (the file lacks a PDF header)", file=sys.stderr)
        return 1
    if not shutil.which("pdfinfo"):
        print(f"PDF header found: {path}; install pdfinfo or open the file to verify pages")
        return 0
    result = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True)
    match = re.search(r"^Pages:\s*(\d+)$", result.stdout, flags=re.MULTILINE)
    if result.returncode or not match or int(match.group(1)) == 0:
        print(f"Unreadable PDF: {path}", file=sys.stderr)
        return 1
    print(f"Valid PDF: {path} ({match.group(1)} pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
