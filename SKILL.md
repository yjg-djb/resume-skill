---
name: onepage-resume
description: |
  generate a recruiter-ready one-page resume from resume text, uploaded files, or mixed sources while preserving facts exactly. use when chatgpt needs to condense, reformat, polish, or export a resume/cv into a single-page layout, especially for chinese technical resumes, multi-file resume + project-note merges, or fast-turnaround cases where the user just says to make it one page. supports default first-draft output, style selection, optional-section confirmation, editable html, and print-safe pdf export with single-page validation.
---

# Onepage Resume

Use this skill to produce recruiter-ready one-page resumes with minimal friction.

Core rules:
- Preserve user facts exactly: names, dates, titles, schools, companies, technologies, and metrics.
- Condense wording only when needed to fit one page.
- Prefer a usable first draft over blocking on stylistic questions.
- Always return a transparent change note describing what was condensed, merged, or omitted.
- Mention `style-gallery.html` whenever style choice would help.

## Workflow overview

1. Determine execution mode.
2. Collect and merge sources.
3. Extract and normalize resume data.
4. Build a one-page content plan.
5. Confirm optional items only when needed.
6. Render one-page HTML.
7. Export PDF.
8. Run final quality checks.
9. Return deliverables plus change notes.

## Step 1: Determine execution mode

Choose one of these paths.

### Fast path: default first draft
Use this when the user says things like "make this into a one-page resume" and does not explicitly ask to choose style first.

Default assumptions:
- Style: `compact`
- Accent color: `#111111`
- Page size: A4
- Tone: neutral professional
- Keep by default: header, experience, projects, skills, education
- Fold by default unless clearly critical: coursework, additional info, low-priority awards, long self-evaluation paragraphs

For the fast path:
- Produce a first draft immediately.
- Tell the user which defaults were used.
- Provide `style-gallery.html` afterward for optional restyling.
- If information must be omitted for fit, list it explicitly in the change notes.

### Guided path: interactive styling
Use this when the user asks for a specific style, wants visual comparison first, or cares about theme/color choices.

Ask for:
- Style: `stripe`, `compact`, or `sidebar`
- Accent color (hex), for example `#1f4e8c`
- Optional sections the user definitely wants kept

If style is `sidebar`, use one unified color for both left panel and section lines.

## Step 2: Collect and merge sources

Accept resume source as free-form text, uploaded files, Markdown, existing bullets, or mixed-language content.

If there are multiple files or versions, load these references before extraction:
- [references/extraction-schema.md](references/extraction-schema.md)
- [references/long-source-selection.md](references/long-source-selection.md)
- [references/source-merging.md](references/source-merging.md)

Use these source roles:
- **Primary source**: the main resume/CV file or the file containing the most complete profile, dates, education, and work chronology.
- **Supplemental source**: project notes, brag docs, interview prep notes, portfolio pages, or alternate resume versions used only to enrich existing entries.
- **Dropped variant**: overlapping content that loses during conflict resolution.

Always record a short source trace note internally for the change log:
- primary source used
- supplemental sources used
- dropped/conflicting variants and why

## Step 3: Extract and normalize

Normalize into these sections:
- `profile`: name, title, phone/email, location, links, short summary
- `experience[]`: role, company, date range, location, bullets
- `projects[]`: name, role, date range, bullets, stack
- `education[]`: school, major, degree, date range, coursework, honors
- `skills[]`: grouped technical and tools
- `awards[]`: awards, scholarships, certifications
- `additional`: languages, volunteering, publications

Hard constraints:
- Never fabricate missing facts.
- Never alter factual numbers, dates, names, or chronology.
- Keep original order when chronology is ambiguous.
- If multiple versions of the same item exist, keep the most complete version and note which version was dropped.
- Do not infer target job titles, certifications, or locations that are not explicit.

## Step 4: Build a one-page content plan

Load these references:
- [references/content-priority.md](references/content-priority.md)
- [references/chinese-layout-rules.md](references/chinese-layout-rules.md) for Chinese-heavy resumes
- [references/layout-rules.md](references/layout-rules.md)

Density defaults:
- Total output must fit one page at 10-11 pt body size.
- Each work experience: normally 3-5 bullets.
- Each project: normally 2-4 bullets.
- Summary: 1-2 lines, prefer 1 line in dense Chinese resumes.
- Prefer quantified bullets when available.

Safe condensation only:
- Merge repetitive bullets.
- Replace verbose phrases with shorter equivalents.
- Remove filler words.
- Collapse repeated tooling lists.
- Preserve action-result structure when possible.

Never do:
- Reframe outcomes with stronger claims than source.
- Invent metrics or technologies.
- Change chronology.
- Delete entire core sections silently.

## Step 5: Confirm optional items only when needed

Run [references/confirmation-checklist.md](references/confirmation-checklist.md).

Use this rule:
- If the user asked for speed or gave no preferences, render first and ask follow-up only if there is a real fit conflict.
- If the user explicitly asked for control, confirm optional items before final render.

Always confirm before fully removing any section the user clearly provided on purpose.

## Step 6: Render one-page HTML

Render priority:
1. Header (name + contacts + links)
2. Experience
3. Projects
4. Skills
5. Education
6. Optional sections confirmed or kept by default

Style recommendations:
- `compact`: best default for dense Chinese resumes and most fast-path requests
- `stripe`: better when the user wants a more visual but still professional layout
- `sidebar`: better when content density is moderate and visual hierarchy matters more

Use the deterministic renderer when structured JSON is available:
- `python3 scripts/render_onepage_resume.py --input resume.json --output resume.html --style stripe`
- `python3 scripts/render_onepage_resume.py --input resume.json --output resume.html --style compact`
- `python3 scripts/render_onepage_resume.py --input resume.json --output resume.html --style sidebar`

Default theme colors:
- `stripe`: `#1f4e8c`
- `compact`: `#111111`
- `sidebar`: `#111111`

## Step 7: Export PDF

Prefer deterministic export rather than manual browser instructions when code execution is available.

Use:
- `python3 scripts/export_pdf.py --input resume.html --output resume.pdf`

The export script should:
- try Chromium/Chrome headless first when available
- fall back to WeasyPrint when Chromium is blocked or unavailable
- keep print backgrounds enabled when the engine supports it
- target A4 by default
- keep margins between 8 mm and 12 mm
- fail loudly if export does not produce a PDF

If code execution is not available, fall back to browser print instructions.

## Step 8: Validate single-page fit and quality

Use:
- `python3 scripts/validate_onepage.py --html resume.html --pdf resume.pdf`

Validation goals:
- PDF page count is exactly 1
- required contact info is present when available in source
- no empty major sections
- no factual drift introduced by condensation
- section headers and typography are consistent
- ATS readability remains text-first
- line-break quality is acceptable, especially for Chinese wraps

If validation fails:
1. compress bullets further while preserving facts
2. remove the lowest-priority optional section only with user approval when required
3. slightly reduce spacing/font within readability bounds
4. re-render and validate again

## Step 9: Return deliverables

Always return:
- `resume.html` (editable source)
- `resume.pdf` (submission-ready)
- a change note

Use this change-note structure:
- Defaults used: style/color/optional-section policy
- Sources merged: primary + supplemental sources
- Condensed lines: brief diff-style notes
- Omitted or folded items: exact items or sections
- Conflicts resolved: what variant was dropped and why

Mention `style-gallery.html` when the user may want a second style pass.
