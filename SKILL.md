---
name: tokopedia-resume-review
description: Reviews, edits, and drafts external resumes/CVs for Tokopedia (ByteDance) employees at any level — junior IC through senior leadership, individual-contributor or management track. Make sure to use this skill whenever the user is working on a resume, CV, or LinkedIn profile and mentions Tokopedia, ByteDance, TikTok Shop, or working at either company — even if they don't explicitly ask for "resume help." Also use it when the user shares internal Tokopedia/ByteDance material (performance review docs, project summaries, internal metrics) and wants to turn it into external-facing resume content, when they ask what's safe to disclose externally about their work there, or when they want to check resume page count or convert a resume to Word/PDF. Covers disclosure/compliance rules for what can and can't be shared externally, resume structure conventions, and tooling for page-count verification and document generation.
---

# Tokopedia Resume Review

Helps any Tokopedia (ByteDance) employee turn their work into an external-facing resume/CV — reviewing existing drafts, editing them, or building one from scratch, including from raw internal source material. Applies at any seniority level and either career track (IC or management).

## Why this skill exists

Writing an external resume while working at Tokopedia/ByteDance has a few traps that are easy to get wrong without company-specific context: internal codenames slipping into external documents, exact business metrics that shouldn't be disclosed verbatim, and a tendency to under-sell company-wide initiatives (like the AI adoption push or the ByteDance infrastructure migration) that are actually strong signals to highlight. This skill encodes those judgment calls so they don't need to be re-derived from scratch each time.

## Before you start: read the reference files

- **`references/GUIDELINE.md`** — the full rulebook: disclosure/compliance defaults, the internal-codename translation table, structural conventions (career entry consolidation, company one-liner, titles, bullet-writing technique), the AI-content and ByteDance-migration checks, and process conventions. Read this fully before making any edits — it's short enough to load in full, and skipping it is the most common way to reintroduce a mistake (e.g. leaving a codename in, or using an exact metric where a rounded one belongs).
- **`references/TEMPLATE.md`** — a fill-in-the-blank resume skeleton plus a pre-finalization checklist. Use this as the target structure when drafting from scratch or checking an existing resume for structural drift.

## Workflow

1. **Understand where the person is.** Do they have an existing resume to review/edit, raw source material to draft from (e.g. an internal performance review export), or are they starting from nothing? Ask if unclear.

   If their existing resume is a `.pdf` or `.docx` rather than markdown, convert it to a markdown working file first:
   ```bash
   python3 scripts/convert_to_md.py path/to/resume.docx path/to/resume.md
   python3 scripts/convert_to_md.py path/to/resume.pdf path/to/resume.md
   ```
   `.docx` conversion (via pandoc) usually preserves structure reasonably well. `.pdf` conversion (via `pdftotext`) only extracts plain text — PDFs don't carry semantic structure, so treat the output as a first draft and manually restructure it against `TEMPLATE.md` (headers, bullets, bold date/location lines) before editing further. Requires `pandoc` and `poppler-utils` (`pdftotext`).

2. **If starting from raw internal material**, sanitize it first per `GUIDELINE.md` §2 before drafting anything — strip colleague names/emails, internal doc links, codenames, and round every number. Propose what's usable before writing prose from it.

3. **Draft or edit against the structure in `TEMPLATE.md`**, applying the conventions in `GUIDELINE.md` §3 proportionally to the person's actual seniority and track. A junior IC's resume doesn't need multi-role consolidation logic; a senior leader's probably does.

4. **Before treating a draft as finished, run through the checklist in `TEMPLATE.md`** — in particular, don't skip the AI-content check (§3.6) or the ByteDance migration check (§3.7) silently. If either is missing from the draft, ask the person directly whether it applies to them rather than assuming it doesn't.

5. **Verify page count with the bundled script, not by eye**, and re-run it after any meaningful edit:
   ```bash
   python3 scripts/measure_resume_pages.py path/to/resume.md
   ```
   This converts the markdown to a formatted document (0.6" margins, 10.5pt body font by default — edit the constants at the top of the script if the person's target template differs) and reports the resulting page count. Requires `pandoc`, `libreoffice`/`soffice`, `poppler-utils` (`pdfinfo`), and the `python-docx` package.

6. **If the person wants a polished document output**, generate a `.docx` from the finalized markdown:
   ```bash
   node scripts/build_resume_docx.js path/to/resume.md path/to/output.docx
   ```
   This script parses the specific markdown structure defined in `TEMPLATE.md` (name/contact header, `##` section headers, `###` role headers, bold date/location line, italic company blurb, bullet lists) into a formatted Word document. Requires Node with the `docx` npm package installed (`npm install docx` in the script's working directory).

   For a PDF instead (or in addition), use the dedicated converter — it accepts either a `.md` or an already-built `.docx`:
   ```bash
   python3 scripts/convert_to_pdf.py path/to/resume.md path/to/output.pdf
   python3 scripts/convert_to_pdf.py path/to/resume.docx path/to/output.pdf
   ```
   Requires LibreOffice (`soffice`); if converting directly from `.md`, also requires Node + the `docx` package as above.

7. **Once the resume itself is in good shape, proactively offer the adjacent deliverables** listed in `GUIDELINE.md` §5 — LinkedIn profile alignment, an introduction/elevator-pitch message, and PDF conversion. Offer in one line; don't over-elaborate.

## Quick-reference: the two rules most likely to get missed

- **Round every metric, never use exact figures.** Business metrics are allowed on external resumes (company policy), but "+11%" not "+11.2%," "~6 months" not "5 months and 3 weeks."
- **Translate internal codenames before they reach anything external-facing.** See the mapping table in `GUIDELINE.md` §2 — extend it if you encounter a codename not yet listed.
