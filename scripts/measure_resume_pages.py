#!/usr/bin/env python3
"""
measure_resume_pages.py

Converts resume markdown files to DOCX -> PDF using a standard resume
layout (0.6" margins, 10.5pt Calibri body text) and reports the resulting
page count for each file.

Requirements (must be installed and on PATH):
  - pandoc
  - libreoffice (soffice)
  - poppler-utils (pdfinfo)
  - python-docx (pip install python-docx)

Usage:
  python3 measure_resume_pages.py file1.md file2.md ...
  python3 measure_resume_pages.py *.md
  python3 measure_resume_pages.py            # defaults to all Resume_*.md in this directory

Adjust MARGIN_INCHES / FONT_SIZE_PT / FONT_NAME below to match your target
template if your real resume uses different formatting.
"""

import glob
import os
import subprocess
import sys
import tempfile

from docx import Document
from docx.shared import Inches, Pt

MARGIN_INCHES = 0.6
FONT_SIZE_PT = 10.5
FONT_NAME = "Calibri"


def convert_md_to_docx(md_path: str, docx_path: str) -> None:
    subprocess.run(
        ["pandoc", md_path, "-o", docx_path, "--standalone"],
        check=True,
        capture_output=True,
    )


def apply_resume_formatting(docx_path: str) -> None:
    doc = Document(docx_path)

    for section in doc.sections:
        section.top_margin = Inches(MARGIN_INCHES)
        section.bottom_margin = Inches(MARGIN_INCHES)
        section.left_margin = Inches(MARGIN_INCHES)
        section.right_margin = Inches(MARGIN_INCHES)

    style = doc.styles["Normal"]
    style.font.name = FONT_NAME
    style.font.size = Pt(FONT_SIZE_PT)

    doc.save(docx_path)


def convert_docx_to_pdf(docx_path: str, out_dir: str) -> str:
    subprocess.run(
        ["soffice", "--headless", "--convert-to", "pdf", docx_path, "--outdir", out_dir],
        check=True,
        capture_output=True,
    )
    base = os.path.splitext(os.path.basename(docx_path))[0]
    return os.path.join(out_dir, base + ".pdf")


def get_pdf_page_count(pdf_path: str) -> int:
    result = subprocess.run(
        ["pdfinfo", pdf_path], check=True, capture_output=True, text=True
    )
    for line in result.stdout.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":")[1].strip())
    raise RuntimeError(f"Could not determine page count for {pdf_path}")


def measure_file(md_path: str, work_dir: str) -> int:
    base = os.path.splitext(os.path.basename(md_path))[0]
    docx_path = os.path.join(work_dir, base + ".docx")
    convert_md_to_docx(md_path, docx_path)
    apply_resume_formatting(docx_path)
    pdf_path = convert_docx_to_pdf(docx_path, work_dir)
    return get_pdf_page_count(pdf_path)


def main() -> None:
    files = sys.argv[1:]
    if not files:
        files = sorted(glob.glob("Resume_*.md"))

    if not files:
        print("No markdown files specified or found (Resume_*.md).")
        sys.exit(1)

    print(f"Formatting: {MARGIN_INCHES}\" margins, {FONT_NAME} {FONT_SIZE_PT}pt\n")
    print(f"{'File':<45} {'Pages':>6}")
    print("-" * 53)

    total = 0
    with tempfile.TemporaryDirectory() as work_dir:
        for md_path in files:
            if not os.path.isfile(md_path):
                print(f"{md_path:<45} {'MISSING':>6}")
                continue
            try:
                pages = measure_file(md_path, work_dir)
            except subprocess.CalledProcessError as e:
                print(f"{os.path.basename(md_path):<45} {'ERROR':>6}")
                print(f"  -> {e}")
                continue
            print(f"{os.path.basename(md_path):<45} {pages:>6}")
            total += pages

    print("-" * 53)
    print(f"{'TOTAL':<45} {total:>6}")


if __name__ == "__main__":
    main()
