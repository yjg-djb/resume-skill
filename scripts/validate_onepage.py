#!/usr/bin/env python3
"""Validate that a resume export is single-page and structurally sane.

Usage:
  python3 scripts/validate_onepage.py --html resume.html --pdf resume.pdf
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader

REQUIRED_SECTION_PATTERNS = [
    r"工作经历|实习/工作经历|experience",
    r"项目经历|projects?",
    r"教育背景|教育经历|education",
]

CONTACT_PATTERNS = {
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "phone": r"(?:\+?\d[\d\- ]{6,}\d)",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def strip_tags(html_text: str) -> str:
    text = re.sub(r"<style.*?</style>", " ", html_text, flags=re.S | re.I)
    text = re.sub(r"<script.*?</script>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def pdf_page_count(pdf_path: Path) -> int:
    reader = PdfReader(str(pdf_path))
    return len(reader.pages)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate one-page resume output")
    parser.add_argument("--html", required=True, help="Rendered resume HTML")
    parser.add_argument("--pdf", required=True, help="Exported resume PDF")
    args = parser.parse_args()

    html_path = Path(args.html).resolve()
    pdf_path = Path(args.pdf).resolve()

    if not html_path.exists():
        raise SystemExit(f"HTML not found: {html_path}")
    if not pdf_path.exists():
        raise SystemExit(f"PDF not found: {pdf_path}")

    html_text = read_text(html_path)
    text = strip_tags(html_text)

    problems: list[str] = []
    notes: list[str] = []

    pages = pdf_page_count(pdf_path)
    if pages != 1:
        problems.append(f"PDF page count is {pages}, expected 1")
    else:
        notes.append("PDF page count is 1")

    for key, pattern in CONTACT_PATTERNS.items():
        if re.search(pattern, text):
            notes.append(f"Found {key}")
        else:
            problems.append(f"Missing detectable {key} in HTML text")

    for pattern in REQUIRED_SECTION_PATTERNS:
        if not re.search(pattern, text, flags=re.I):
            problems.append(f"Missing expected major section matching: {pattern}")

    if re.search(r"<section[^>]*>\s*</section>", html_text, flags=re.I | re.S):
        problems.append("Found an empty section element")

    result = {
        "ok": not problems,
        "notes": notes,
        "problems": problems,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
