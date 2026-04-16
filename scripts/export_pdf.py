#!/usr/bin/env python3
"""Export a resume HTML file to PDF.

Usage:
  python3 scripts/export_pdf.py --input resume.html --output resume.pdf
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import pathname2url

CHROMIUM_CANDIDATES = [
    "chromium",
    "chromium-browser",
    "google-chrome",
    "google-chrome-stable",
]


def find_browser() -> str | None:
    for name in CHROMIUM_CANDIDATES:
        path = shutil.which(name)
        if path:
            return path
    return None


def file_url(path: Path) -> str:
    return urljoin("file:", pathname2url(str(path.resolve())))


def try_weasyprint(input_path: Path, output_path: Path) -> str | None:
    try:
        from weasyprint import HTML
    except Exception as exc:
        return f"weasyprint unavailable: {exc}"
    try:
        HTML(filename=str(input_path)).write_pdf(str(output_path))
    except Exception as exc:
        return f"weasyprint export failed: {exc}"
    return None


def try_chromium(browser: str, input_path: Path, output_path: Path) -> str | None:
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=2500",
        "--no-pdf-header-footer",
        f"--print-to-pdf={output_path}",
        file_url(input_path),
    ]
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    except Exception as exc:
        return f"chromium export failed: {exc}"
    return None


def validate_output(output_path: Path) -> None:
    if not output_path.exists():
        raise RuntimeError(f"PDF export failed: {output_path} was not created")
    size = output_path.stat().st_size
    if size < 1024:
        raise RuntimeError(f"PDF export failed: output file is suspiciously small ({size} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Export resume HTML to PDF")
    parser.add_argument("--input", required=True, help="Input HTML file")
    parser.add_argument("--output", required=True, help="Output PDF file")
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    output_path = Path(args.output).resolve()

    if not input_path.exists():
        raise SystemExit(f"Input HTML not found: {input_path}")
    if input_path.suffix.lower() != ".html":
        raise SystemExit("Input must be an .html file")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    errors: list[str] = []

    err = try_weasyprint(input_path, output_path)
    if not err:
        validate_output(output_path)
        print(f"Exported PDF to {output_path} using WeasyPrint")
        return 0
    errors.append(err)

    browser = find_browser()
    if browser:
        err = try_chromium(browser, input_path, output_path)
        if not err:
            validate_output(output_path)
            print(f"Exported PDF to {output_path} using Chromium")
            return 0
        errors.append(err)

    raise SystemExit("; ".join(errors))


if __name__ == "__main__":
    sys.exit(main())
