# Artemis Skills

Skills are local instructions for recurring work in this vault. Read the relevant skill before changing a note.

## Installed Skills

### Job Hunter

Path: `Skills/job-hunter/SKILL.md`

Scheduled Monday morning. Searches the configured job sources, matches roles against the CV evidence and search criteria, deduplicates results, and updates the opportunity log and dashboard.

### Vault Learner/Cleaner/Reminder

Path: `Skills/vault-learner-cleaner-reminder/SKILL.md`

Scheduled Sunday evening. Safely cleans stale notes, records stable workflow improvements, and refreshes the weekly dashboard with follow-ups and reminders.

### Markdown Formatter

Path: `Skills/markdown-formatter/SKILL.md`

Use it when Markdown files need a structural and formatting check, or automatically as part of Sunday vault maintenance. It makes only safe mechanical corrections and preserves content, frontmatter, links, and template tokens.

### Job Organiser

Path: `Skills/job-organiser/SKILL.md`

Use it when a job-advert URL is provided. It reads the advert, extracts the role and working arrangement, records the full description and source details, and creates an opportunity note in `Opportunities`.

### Humanizer

Path: `.agents/skills/humanizer/SKILL.md`

Use it when job-search prose sounds generic, inflated, repetitive, or AI-written. It covers CVs, cover letters, application answers, recruiter messages, interview preparation, and portfolio copy.

The humanizer is an editing pass, not a content generator. It must keep the source's facts and meaning. It should remove clear patterns such as:

- staged openings and chatbot residue
- empty contrasts and repeated closers
- forced triads and repetitive sentence openings
- unnecessary dashes and stacked qualifiers
- inflated claims, sales language, and vague authority
- decorative headings and formatting

For a file, change prose only. Keep YAML, template fields, Obsidian links, URLs, code, commands, and paths unchanged.

## Skill Selection

| Task | Skill or reference |
| --- | --- |
| Search configured job sources | [[Skills/job-hunter/SKILL\|Job Hunter]] |
| Maintain the vault and weekly reminders | [[Skills/vault-learner-cleaner-reminder/SKILL\|Vault Learner/Cleaner/Reminder]] |
| Format and validate Markdown files | [[Skills/markdown-formatter/SKILL\|Markdown Formatter]] |
| Organise a job advert from a URL | [[Skills/job-organiser/SKILL\|Job Organiser]] |
| Rewrite job-search prose | [[.agents/skills/humanizer/SKILL\|Humanizer]] |
| Create an opportunity | [[Templates/Opportunity]] |
| Record an application | [[Templates/Application]] |
| Prepare for an interview | [[Templates/Interview]] |
| Record a reusable achievement | [[Templates/Achievement]] |
| Record a company | [[Templates/Company]] |
| Record a contact | [[Templates/Contact]] |
| Record a skill and evidence | [[Templates/Skill]] |

## Default Sequence

1. Choose the relevant template or existing note.
2. Gather the facts and links before drafting.
3. Draft in the note's own voice.
4. Run the humanizer on prose that will be reused or sent.
5. Check that facts, links, placeholders, and next actions remain intact.
