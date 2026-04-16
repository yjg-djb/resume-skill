# Source Merging Rules

Use these rules whenever the user provides multiple resume-related sources such as a main resume plus project notes, a PDF resume plus a DOCX variant, or multiple alternate versions.

## Source roles

Assign every source to one role:
- **Primary source**: most complete source for identity, contact info, education, company chronology, and headline summary.
- **Supplemental source**: source used to enrich an existing experience/project with more specific bullets, stack details, scope, or metrics.
- **Dropped variant**: overlapping source not selected after conflict resolution.

## Primary-source selection order

Use the first matching rule:
1. A file explicitly labeled as resume/cv/简历.
2. The source with the most complete profile + education + work history.
3. The most recently updated complete resume version, only if content confirms it is newer rather than just re-uploaded.

## What supplemental sources are good for

Use supplemental sources to enrich:
- project bullets
- technical stack details
- quantified results
- architecture or implementation details
- interview-note style clarifications already grounded in the source

Do not let supplemental sources silently overwrite core profile fields unless the primary source is clearly missing them.

## Conflict resolution

When sources disagree, use this precedence:
1. Primary source for profile, dates, titles, school names, and chronology
2. More specific supplemental source for project implementation details if it does not conflict with the primary source
3. If still ambiguous, keep the more conservative wording and note the ambiguity

Never do these silently:
- merge two contradictory date ranges into one invented range
- merge different job titles into a stronger combined title
- upgrade outcomes or metrics based on interview-prep phrasing

## Duplicate-handling rule

If the same experience/project appears in multiple files:
- keep the most complete factual version
- import missing bullets or stack items from the supplemental version only when consistent
- record the dropped variant in the change note

## Required trace note

Keep a short trace note for the final change log:
- primary source used
- supplemental sources used
- conflicting variants dropped
- unresolved ambiguities, if any
