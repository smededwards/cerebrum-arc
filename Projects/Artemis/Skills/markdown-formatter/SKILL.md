---
name: markdown-formatter
description: Check and safely format Markdown files in the Artemis vault when explicitly requested or during weekly vault maintenance, preserving facts, frontmatter, links, code, and user content.
metadata:
  display_name: Markdown Formatter
  version: "1.0"
---

# Markdown Formatter

Keep Artemis Markdown files consistent, readable, and structurally valid without changing their meaning.

## When to run

- Run when Michael explicitly asks to format, tidy, validate, or check Markdown files.
- Run as part of `Skills/vault-learner-cleaner-reminder/SKILL.md` during the Sunday maintenance workflow.
- Limit the run to the requested files or vault areas. If no scope is given, check the vault's Markdown files and report the scope before making broad changes.

## Before editing

1. Read `AGENTS.md` and the relevant note or template.
2. Preserve YAML frontmatter, Obsidian link targets, URLs, template tokens, code blocks, tables, callouts, and quoted source material.
3. Treat malformed or ambiguous content as a reportable issue, not permission to guess.
4. Do not run the Humanizer or rewrite prose as part of formatting.

## Safe formatting

Correct only mechanical issues that are unambiguous:

- missing blank lines around headings, lists, tables, and fenced code blocks
- inconsistent heading spacing or list indentation
- trailing whitespace and accidental repeated blank lines
- unclosed fenced code blocks when the matching boundary is clear
- malformed table alignment when the cell content and column structure are clear
- frontmatter delimiter placement when the existing frontmatter is otherwise intact
- inconsistent Markdown extension where the vault convention is already established

Keep filenames and folder locations unchanged. Do not alter frontmatter values, dates, statuses, facts, wording, links, or task state merely to make them look cleaner.

## Accuracy checks

After formatting, check:

- frontmatter starts and ends with `---` where present
- headings are ordered and have readable spacing
- list and checkbox markers are consistent
- code fences are balanced
- Obsidian links and external URLs remain unchanged
- templates retain all tokens such as `{{date}}` and `{{title}}`
- no content was added, deleted, or silently reinterpreted

If a check cannot be resolved safely, leave the content unchanged and record the file and issue for review.

## Run output

Report files checked, files changed, mechanical fixes made, and unresolved issues. Append a short entry to `Research/Vault Maintenance Log.md` when the formatter runs as part of weekly maintenance. Never claim that a file is valid if an unresolved structural issue remains.
