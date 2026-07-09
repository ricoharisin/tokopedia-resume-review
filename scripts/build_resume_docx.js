#!/usr/bin/env node
/**
 * build_resume_docx.js
 *
 * Converts a resume markdown file (in the specific format used by
 * Resume_Rico_Harisin_*.md) into a polished, ATS-friendly .docx file.
 *
 * Layout: 0.6" margins, Calibri 10.5pt body, US Letter.
 *
 * Usage:
 *   node build_resume_docx.js input.md output.docx
 */

const fs = require("fs");
const path = require("path");
const {
  Document,
  Packer,
  Paragraph,
  TextRun,
  HeadingLevel,
  AlignmentType,
  LevelFormat,
  BorderStyle,
} = require("docx");

const [, , inputPath, outputPath] = process.argv;

if (!inputPath || !outputPath) {
  console.error("Usage: node build_resume_docx.js input.md output.docx");
  process.exit(1);
}

const MARGIN_DXA = 864; // 0.6 inch
const FONT = "Calibri";
const BODY_SIZE = 21; // 10.5pt in half-points
const NAME_SIZE = 32; // 16pt
const H2_SIZE = 24; // 12pt
const H3_SIZE = 22; // 11pt

const raw = fs.readFileSync(inputPath, "utf8");
const lines = raw.split("\n");

// ---- Minimal parser tailored to this resume format ----

function boldItalicRuns(text, baseOpts = {}) {
  // Splits on **bold** and *italic* segments (non-nested) and returns TextRun[]
  const runs = [];
  const regex = /(\*\*(.+?)\*\*|\*(.+?)\*)/g;
  let lastIndex = 0;
  let match;
  while ((match = regex.exec(text)) !== null) {
    if (match.index > lastIndex) {
      runs.push(new TextRun({ text: text.slice(lastIndex, match.index), ...baseOpts }));
    }
    if (match[2] !== undefined) {
      runs.push(new TextRun({ text: match[2], bold: true, ...baseOpts }));
    } else if (match[3] !== undefined) {
      runs.push(new TextRun({ text: match[3], italics: true, ...baseOpts }));
    }
    lastIndex = regex.lastIndex;
  }
  if (lastIndex < text.length) {
    runs.push(new TextRun({ text: text.slice(lastIndex), ...baseOpts }));
  }
  if (runs.length === 0) runs.push(new TextRun({ text: "", ...baseOpts }));
  return runs;
}

const children = [];
let i = 0;

function isBlank(l) {
  return l.trim() === "";
}

// Line 0: "# Name"
const name = lines[0].replace(/^#\s*/, "").trim();
children.push(
  new Paragraph({
    children: [new TextRun({ text: name, bold: true, size: NAME_SIZE, font: FONT })],
    spacing: { after: 60 },
  })
);
i = 1;
while (isBlank(lines[i])) i++;

// Contact line
children.push(
  new Paragraph({
    children: [new TextRun({ text: lines[i].trim(), size: BODY_SIZE, font: FONT })],
    spacing: { after: 120 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "444444", space: 4 } },
  })
);
i++;

while (i < lines.length) {
  const line = lines[i];

  if (isBlank(line) || line.trim() === "---") {
    i++;
    continue;
  }

  // H2 section header: "## Title"
  if (line.startsWith("## ")) {
    const text = line.replace(/^##\s*/, "").trim();
    children.push(
      new Paragraph({
        children: [new TextRun({ text: text.toUpperCase(), bold: true, size: H2_SIZE, font: FONT, color: "1F3864" })],
        spacing: { before: 200, after: 100 },
        border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "1F3864", space: 2 } },
      })
    );
    i++;
    continue;
  }

  // H3 role header: "### Role — Company"
  if (line.startsWith("### ")) {
    const text = line.replace(/^###\s*/, "").trim();
    children.push(
      new Paragraph({
        children: [new TextRun({ text, bold: true, size: H3_SIZE, font: FONT })],
        spacing: { before: 160, after: 20 },
      })
    );
    i++;
    continue;
  }

  // Bold-only line, e.g. "**Dates · Location**" or "**Responsibilities:** ..."
  if (line.startsWith("**") && line.trim().endsWith("**") && !line.includes(":")) {
    const text = line.replace(/^\*\*/, "").replace(/\*\*$/, "").trim();
    children.push(
      new Paragraph({
        children: [new TextRun({ text, italics: true, size: BODY_SIZE, font: FONT })],
        spacing: { after: 60 },
      })
    );
    i++;
    continue;
  }

  // Italic company blurb: "*text*"
  if (line.trim().startsWith("*") && line.trim().endsWith("*") && !line.trim().startsWith("**")) {
    const text = line.trim().replace(/^\*/, "").replace(/\*$/, "");
    children.push(
      new Paragraph({
        children: [new TextRun({ text, italics: true, size: BODY_SIZE - 1, font: FONT, color: "555555" })],
        spacing: { after: 80 },
      })
    );
    i++;
    continue;
  }

  // Bullet: "- text"
  if (line.trim().startsWith("- ")) {
    const text = line.trim().slice(2);
    children.push(
      new Paragraph({
        children: boldItalicRuns(text, { size: BODY_SIZE, font: FONT }),
        bullet: { level: 0 },
        spacing: { after: 60 },
      })
    );
    i++;
    continue;
  }

  // Skills line: "**Category:** description"
  if (line.startsWith("**")) {
    children.push(
      new Paragraph({
        children: boldItalicRuns(line.trim(), { size: BODY_SIZE, font: FONT }),
        spacing: { after: 80 },
      })
    );
    i++;
    continue;
  }

  // Default: plain paragraph (e.g. Executive Summary body, Education institution line)
  children.push(
    new Paragraph({
      children: boldItalicRuns(line.trim(), { size: BODY_SIZE, font: FONT }),
      spacing: { after: 80 },
    })
  );
  i++;
}

const doc = new Document({
  styles: {
    default: {
      document: { run: { font: FONT, size: BODY_SIZE } },
    },
  },
  numbering: {
    config: [
      {
        reference: "default-bullets",
        levels: [
          {
            level: 0,
            format: LevelFormat.BULLET,
            text: "•",
            alignment: AlignmentType.LEFT,
            style: { paragraph: { indent: { left: 320, hanging: 200 } } },
          },
        ],
      },
    ],
  },
  sections: [
    {
      properties: {
        page: {
          size: { width: 12240, height: 15840 },
          margin: { top: MARGIN_DXA, bottom: MARGIN_DXA, left: MARGIN_DXA, right: MARGIN_DXA },
        },
      },
      children,
    },
  ],
});

Packer.toBuffer(doc).then((buffer) => {
  fs.writeFileSync(outputPath, buffer);
  console.log(`Wrote ${outputPath}`);
});
