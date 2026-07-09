# Tokopedia Resume Review

An agent skill for reviewing, editing, and drafting external resumes/CVs for Tokopedia (ByteDance) employees — any level, junior IC through senior leadership, either career track.

## What it does

- Reviews or drafts resume content against a consistent structure (career entry consolidation, company one-liner, bullet-writing conventions).
- Applies general feedback for resume based on Herman recommendation
- Verifies page count and generates polished Word/PDF output using the bundled scripts, instead of eyeballing length.

## Folder structure

```
tokopedia-resume-review/
├── SKILL.md              — entry point: triggering description + workflow instructions
├── README.md              — this file
├── references/
│   ├── GUIDELINE.md        — full rulebook (disclosure rules, structural conventions, process)
│   └── TEMPLATE.md         — fill-in-the-blank resume skeleton + pre-finalization checklist
└── scripts/
    ├── convert_to_md.py         — converts an existing resume (.pdf or .docx) into a markdown working file
    ├── measure_resume_pages.py  — reports page count for a resume (md → docx → pdf, via pandoc/LibreOffice)
    ├── build_resume_docx.js     — converts resume markdown into a formatted .docx
    └── convert_to_pdf.py        — converts resume markdown or .docx into a PDF
```

## Using it

If you're working with an agent that supports the [Agent Skills](https://agentskills.io) open format (Claude Code, Cowork, and others), point it at this folder — the agent reads `SKILL.md` and knows when to use it based on the description in its frontmatter (mentions of Tokopedia, ByteDance, TikTok Shop, resume/CV work, etc.).

To install into Claude Code / Cowork directly, use the packaged `tokopedia-resume-review.skill` file one level up — it's a zip of this folder and can be uploaded/installed via the "Save skill" flow.

## Script dependencies

The bundled scripts shell out to external tools — install these separately:

| Script | Requires |
|---|---|
| `convert_to_md.py` | `pandoc` (for `.docx` input), `poppler-utils` (`pdftotext`, for `.pdf` input) |
| `measure_resume_pages.py` | `pandoc`, `libreoffice`/`soffice`, `poppler-utils` (`pdfinfo`), Python package `python-docx` |
| `build_resume_docx.js` | Node.js, npm package `docx` (`npm install docx`) |
| `convert_to_pdf.py` | `libreoffice`/`soffice`; also Node + `docx` if converting directly from `.md` |

## Notes

- This skill was developed iteratively from real resume-editing sessions rather than built from a cold spec — if something feels off for your specific case, treat `GUIDELINE.md` as a strong default, not an unbreakable rule.
