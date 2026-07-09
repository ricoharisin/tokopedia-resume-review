#!/usr/bin/env python3
"""
convert_to_pdf.py

Converts a resume to PDF. Accepts either:
  - a .md file in the format defined in ../references/TEMPLATE.md (routed
    through build_resume_docx.js first), or
  - an already-generated .docx file (converted directly).

Requirements:
  - libreoffice (soffice) on PATH
  - node + the 'docx' npm package installed, only if input is .md
    (npm install docx, run from anywhere — set NODE_PATH or install
    alongside build_resume_docx.js)

Usage:
  python3 convert_to_pdf.py input.md output.pdf
  python3 convert_to_pdf.py input.docx output.pdf
"""

import os
import shutil
import subprocess
import sys
import tempfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BUILD_DOCX_JS = os.path.join(SCRIPT_DIR, "build_resume_docx.js")


def md_to_docx(md_path: str, docx_path: str) -> None:
    subprocess.run(
        ["node", BUILD_DOCX_JS, md_path, docx_path],
        check=True,
        capture_output=True,
        text=True,
    )


def docx_to_pdf(docx_path: str, out_dir: str) -> str:
    subprocess.run(
        ["soffice", "--headless", "--convert-to", "pdf", docx_path, "--outdir", out_dir],
        check=True,
        capture_output=True,
        text=True,
    )
    base = os.path.splitext(os.path.basename(docx_path))[0]
    return os.path.join(out_dir, base + ".pdf")


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python3 convert_to_pdf.py <input.md|input.docx> <output.pdf>")
        sys.exit(1)

    input_path, output_path = sys.argv[1], sys.argv[2]

    if not os.path.isfile(input_path):
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    ext = os.path.splitext(input_path)[1].lower()

    with tempfile.TemporaryDirectory() as work_dir:
        if ext == ".md":
            docx_path = os.path.join(work_dir, "resume.docx")
            try:
                md_to_docx(input_path, docx_path)
            except subprocess.CalledProcessError as e:
                print("Failed to convert markdown to docx:")
                print(e.stderr or e.stdout)
                sys.exit(1)
        elif ext == ".docx":
            docx_path = os.path.join(work_dir, "resume.docx")
            shutil.copy(input_path, docx_path)
        else:
            print(f"Unsupported input type: {ext} (expected .md or .docx)")
            sys.exit(1)

        try:
            pdf_path = docx_to_pdf(docx_path, work_dir)
        except subprocess.CalledProcessError as e:
            print("Failed to convert docx to PDF:")
            print(e.stderr or e.stdout)
            sys.exit(1)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)) or ".", exist_ok=True)
        shutil.copy(pdf_path, output_path)

    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
