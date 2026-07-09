#!/usr/bin/env python3
"""
convert_to_md.py

Converts an existing resume (.pdf or .docx) into a markdown working file,
so it can be reviewed/edited against the structure in ../references/TEMPLATE.md.

  - .docx input: converted via pandoc, which generally preserves headings,
    bold/italic, and bullet lists reasonably well — though quality depends on
    whether the source document uses real paragraph styles (Heading 1/2/3)
    or just manually bolded/larger text, which is common in resumes built
    outside a template. Either way, check the result against TEMPLATE.md.
  - .pdf input: converted via pdftotext (layout-preserving text extraction).
    PDFs don't carry semantic structure (headings, bullets, bold are just
    visual), so the output is plain text wrapped as markdown, not a
    structured document. Always treat PDF-sourced output as a first draft —
    manually restructure it to match TEMPLATE.md before treating it as the
    working file (section headers, bullet lists, bold date/location lines,
    etc. will need to be added by hand or by an agent reading the raw text).

Requirements:
  - pandoc (for .docx input)
  - poppler-utils / pdftotext (for .pdf input)

Usage:
  python3 convert_to_md.py input.docx output.md
  python3 convert_to_md.py input.pdf output.md
"""

import os
import re
import subprocess
import sys


def docx_to_md(input_path: str, output_path: str) -> None:
    subprocess.run(
        ["pandoc", input_path, "-f", "docx", "-t", "markdown", "--wrap=none", "-o", output_path],
        check=True,
        capture_output=True,
        text=True,
    )


def pdf_to_md(input_path: str, output_path: str) -> None:
    result = subprocess.run(
        ["pdftotext", "-layout", input_path, "-"],
        check=True,
        capture_output=True,
        text=True,
    )
    text = result.stdout

    # Basic cleanup: collapse 3+ blank lines to 2, strip trailing whitespace per line.
    text = "\n".join(line.rstrip() for line in text.splitlines())
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"

    header = (
        "<!-- \n"
        "  Extracted from PDF via pdftotext — structure (headers, bullets, bold)\n"
        "  was NOT preserved, only raw text and layout spacing. Restructure this\n"
        "  against ../references/TEMPLATE.md before treating it as the working\n"
        "  file: add '#'/'##'/'###' headers, '- ' bullets, and '**bold**' date/\n"
        "  location lines as needed.\n"
        "-->\n\n"
    )

    with open(output_path, "w") as f:
        f.write(header + text)


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python3 convert_to_md.py <input.pdf|input.docx> <output.md>")
        sys.exit(1)

    input_path, output_path = sys.argv[1], sys.argv[2]

    if not os.path.isfile(input_path):
        print(f"Input file not found: {input_path}")
        sys.exit(1)

    ext = os.path.splitext(input_path)[1].lower()

    try:
        if ext == ".docx":
            docx_to_md(input_path, output_path)
            print(f"Wrote {output_path} (converted from .docx via pandoc)")
            print("NOTE: check headings/bullets against TEMPLATE.md — quality depends on the source doc's styling.")
        elif ext == ".pdf":
            pdf_to_md(input_path, output_path)
            print(f"Wrote {output_path} (extracted from .pdf via pdftotext)")
            print("NOTE: PDF extraction is plain text only — restructure against TEMPLATE.md before use.")
        else:
            print(f"Unsupported input type: {ext} (expected .pdf or .docx)")
            sys.exit(1)
    except subprocess.CalledProcessError as e:
        print("Conversion failed:")
        print(e.stderr or e.stdout)
        sys.exit(1)


if __name__ == "__main__":
    main()
