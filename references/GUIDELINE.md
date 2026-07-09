# Tokopedia Resume Review — Guideline

> Reusable guideline for an agent skill ("tokopedia-resume-review"). For reviewing, editing, or drafting external resumes/CVs for any current or former Tokopedia (ByteDance) employee, from junior IC to senior leadership. Encodes company-specific disclosure rules plus general resume-writing judgment calls developed through iterative review sessions.

---

## 1. Who this is for

Any Tokopedia (ByteDance) employee preparing an external resume/CV — engineering, product, or otherwise — at any seniority level. Applies whether the person is on an individual-contributor track or a management track, and whether they're maintaining one resume or several variants (e.g. for different target roles or regions).

---

## 2. Disclosure & compliance rules

### Default position: metrics are allowed, but must be rounded

**Business and product impact metrics are permitted on external resumes** — this includes GMV, revenue impact, AOV, conversion rates, retention, crash-free rates, adoption/migration rates, team headcount, and project timelines. This was cleared at the CTO level; treat it as standing guidance for this skill, not a one-off exception.

**The one hard rule: always round, never use exact figures.** "+11%" not "+11.2%"; "~6 months" not "5 months, 3 weeks"; "70+ engineers" not "73 engineers." Precision reads as either fabricated or as an unintentional data leak — rounding avoids both.

### Still confidential regardless of clearance

- **Internal codenames** for tools, projects, or platforms — always translate to the functional/industry-standard term (table below).
- **Colleague names, emails, and internal doc links** — strip entirely from anything external-facing.
- **Unpublished/unannounced internal detail** — features not yet launched, internal-only org structure, formal performance ratings or promotion/comp decisions, security incident specifics.
- If genuinely unsure whether something is safe to disclose, default to omission and suggest the person confirm with their manager or HRBP rather than guessing.

### Internal codenames — always translate before external use

| Internal | External |
|---|---|
| ReactLynx / Lynx | Hybrid framework (React-based cross-platform rendering framework) |
| Nova | Server-Driven UI (SDUI) platform |
| Bits | CI/CD platform |
| Gecko | OTA (over-the-air) delivery |
| Magpipe | JavaScript Bridge (JSB) |
| ByteIO / Libra | Internal analytics / feature-flagging platform (describe functionally, don't name) |

Extend this table as new codenames come up in source material.

### Sanity-check numbers before using them

If given raw source material (internal performance reviews, project docs, chat exports), sanitize before drafting from it: strip colleague names/emails, internal doc links, and codenames, and round every number. Also double-check what a number actually represents before treating it as a resume-worthy stat — a numeric-looking label can be something else entirely (e.g. an App Store *review guideline number*, not a customer rating). Flag ambiguity instead of assuming.

---

## 3. Structural conventions

These apply proportionally to seniority — a junior IC's resume won't need most of the "multi-role consolidation" guidance below, since they likely have one role and a shorter bullet list. Apply what's relevant to the person's actual career shape.

### 3.1 Career entry consolidation (for people with multiple promotions at the company)
- Group consecutive promotions **within the same functional title** into a single entry spanning the full tenure at that title, rather than one entry per internal reorg or title change.
- Still show genuinely distinct titles as separate entries (e.g. Software Engineer → Technical Lead → Engineering Manager → Head of Engineering), unless the person explicitly wants the entire tenure consolidated into one block.
- The title bar for a merged entry should reflect the *current* functional title without the parent-company name in the title itself (e.g. "Head of Engineering — Tokopedia," not "Head of Engineering — ByteDance (Tokopedia)"). Mention the parent company in the one-liner or body text instead.

### 3.2 Company one-liner — always include, use the canonical text

Every resume must include a one- or two-sentence Tokopedia description with scale, placed directly under the role header (italicized). Use this canonical text by default unless the person provides a different official version:

> *Tokopedia is a leading technology company in Indonesia with the largest marketplace, serving more than 100 million monthly active users and over 10 million merchants. Since its founding in 2009, Tokopedia has been consistent with its vision to democratize commerce through technology and has been a force that pioneers digital transformation in Indonesia.*

This can be trimmed for length but should retain the scale figures (100M+ MAU, 10M+ merchants) and the "largest marketplace in Indonesia" framing. Don't add competitor comparisons (e.g. naming other marketplaces) unless explicitly requested.

### 3.3 Responsibilities vs. achievements
- Prefer folding scope/ownership statements ("owns X end-to-end," "responsible for Y") into the lead achievement bullet rather than a separate "Responsibilities:" line — keeps the section tighter. Only use a standalone line if the person explicitly wants that structure.
- Recurring/ongoing governance-type work (e.g. platform policy compliance) reads better folded into a scope statement than as a one-off achievement bullet, since it's not a discrete win.

### 3.4 Titles
- For management-track resumes, consider dropping platform-specific qualifiers (e.g. "Android," "Backend") from titles where the underlying scope has broadened. For individual-contributor / specialist-track resumes, keep the specificity.
- A written resume can use a functional title that differs from the literal internal HR job title (common at flat-leveled orgs) as long as it reflects real scope — this is not misrepresentation. The person should be ready to explain this verbally if asked, but it doesn't need a caveat on the resume itself.

### 3.5 Bullet-writing technique
- **One flagship metric per bullet, not several.** When a bullet tries to cover multiple related initiatives, lead with the single strongest point, and close with one shared qualitative outcome that ties the rest together.
- **Back up broad/vague claims with a concrete artifact.** A bullet like "set technical direction" reads as filler unless paired with the specific decision or system that proves it.
- Cut bullets that are redundant with the role title/summary, purely tactical/dated work irrelevant to the target role, or not differentiated from a stronger bullet already covering similar ground.

### 3.6 AI content — mandatory check

Every resume should reflect AI-related work if the person has any — this is expected content, not optional flavor. Look for or ask about: AI-assisted coding adoption (tooling, standards, rollout), AI-powered product features shipped, AI-driven experimentation or personalization, evaluation/adoption of AI in engineering workflows, or AI-related strategic decisions (build vs. buy, tooling selection).

**If a draft resume doesn't include any AI-related content, don't silently skip it — ask the person directly** whether they have AI-adjacent work that should be included before finalizing. Position AI content prominently (near the top of the bullet list, not buried last) since it's a differentiator in the current market.

### 3.7 ByteDance global infrastructure migration — check for this specifically

Tokopedia's migration onto ByteDance's global infrastructure (completed within roughly a year, with zero/minimal downtime) is a company-wide, high-visibility initiative and a strong signal achievement for anyone who touched it — infra, platform, data, or product-adjacent. If the person was involved in any part of this migration:
- Ensure it's included and given a prominent bullet, not buried.
- Frame it around the two headline facts: completed in under a year, with no user-facing downtime — this is the differentiator, more than any specific technical detail.

**If the draft doesn't mention this migration, ask the person as a direct feedback point** — confirm whether they were involved before assuming it doesn't apply to them.

### 3.8 Length target
- Target **2 pages** for most resumes. Most recent/current role: 5–6 bullets max. Prior roles: taper down in bullet count and density as they get older/more junior.

---

## 4. Process conventions

1. **Propose before applying**, especially for structural changes. Show the exact before/after text and wait for confirmation.
2. **If the person maintains multiple variants**, apply a change to one canonical version first, get approval, then roll it out to the others so they stay in sync.
3. **Back up before large structural rewrites.** Copy the current version aside before overwriting anything beyond a small wording tweak.
4. **If the person has been editing the file directly in parallel**, always re-read before your next edit — don't assume your last known state is still current.
5. **Route removed content to the right place instead of just deleting it** — cut numbers may belong in a private interview-prep note; cut narrative detail may belong in a STAR-story bank, if the person maintains one.
6. **Always verify page count after every change using the page-count tool — not just at the end of a session, and not by eye.** This is mandatory, not optional. Re-run it after any edit that adds, removes, or meaningfully rewords bullets.
7. **Keep working files tidy**: generated output files (docx/PDF) should go in clearly separated folders, and superseded draft files should be removed once merged into the canonical version (with the person's confirmation).

---

## 5. Adjacent tasks — proactively offer these once the resume itself is done

Once a resume is finalized (or a significant revision is complete), proactively offer these follow-on deliverables rather than waiting to be asked:

- **LinkedIn profile alignment** — update or draft the LinkedIn summary/experience sections to match the finalized resume narrative.
- **Introduction / elevator pitch message** — a short self-introduction (for networking, cold outreach, or "tell me about yourself" prep) derived from the resume's positioning.
- **PDF conversion** — convert the finalized resume to a polished PDF/Word output, formatted and page-count-verified, ready to send.

Mention these as options in one line at the end of the resume work — don't over-elaborate, just offer.

---

## 6. Open questions to always ask rather than assume

- Whether a new variant should mirror an existing one exactly or needs distinct framing for its target audience.
- Whether newly-provided source material should be mined for resume content, interview talking points, or both.
- What seniority/track the person is on, since structural conventions (§3) apply differently at junior vs. senior levels and IC vs. management tracks.
- Whether the person has AI-related work not yet reflected in the draft (§3.6).
- Whether the person was involved in the ByteDance global infrastructure migration (§3.7).
